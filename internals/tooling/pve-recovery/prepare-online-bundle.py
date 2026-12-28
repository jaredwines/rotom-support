#!/usr/bin/env python3
"""Candidate online bundle preparation and explicitly confirmed bootstrap handoff."""
import importlib.machinery
import json
import os
from pathlib import Path
import shutil
import stat
import subprocess
import sys
import tarfile
import tempfile
import urllib.request

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent

def load(name):
    return importlib.machinery.SourceFileLoader(name.replace('-', '_'), str(HERE / (name + '.py'))).load_module()

verify = load('verify-source-release')
inputs = load('prepare-bitwarden-inputs')
host_archive = load('assemble-host-archive')
bundle = load('assemble-recovery-bundle')
recovery_assets = load('recovery-assets')
host = bundle.host
PACKAGES = {
    'sudo_1.9.16p2-3+deb13u5_amd64.deb': 'https://deb.debian.org/debian/pool/main/s/sudo/sudo_1.9.16p2-3+deb13u5_amd64.deb',
    host.RESTIC_DEB: 'https://deb.debian.org/debian/pool/main/r/restic/restic_0.18.0-1+b4_amd64.deb',
}
SNAPSHOT = 'c5476883'
RESTORE_PREFIX = '/var/backups/pve-restic-recovery/files/'


def run_checked(command, **kwargs):
    timeout = kwargs.pop('timeout', 180)
    result = subprocess.run(command, capture_output=True, timeout=timeout, **kwargs)
    if result.returncode:
        raise RuntimeError('Required command failed: ' + Path(command[0]).name)
    return result.stdout


def bw_json(*args):
    return json.loads(run_checked(['bw', *args], text=True))


def download(url, output):
    with urllib.request.urlopen(url, timeout=60) as response:
        if not response.geturl().startswith('https://'):
            raise RuntimeError('Package download redirected away from HTTPS')
        data = response.read(16 * 1024 * 1024 + 1)
    if not data or len(data) > 16 * 1024 * 1024:
        raise RuntimeError('Invalid package download size')
    output.write_bytes(data)


def check_mount(path):
    result = json.loads(run_checked(['findmnt', '-J', '-T', str(path), '-o', 'TARGET,SOURCE,FSTYPE,OPTIONS'], text=True))
    mounts = result.get('filesystems') or []
    if len(mounts) != 1:
        raise RuntimeError('Cannot identify NAS mount')
    mount = mounts[0]
    if (Path(mount.get('target', '')) != path or mount.get('source') != host.RESTIC_SOURCE
            or mount.get('fstype') not in ('nfs', 'nfs4')
            or 'ro' not in mount.get('options', '').split(',')
            or 'vers=4.1' not in mount.get('options', '').split(',')):
        raise RuntimeError('NAS must be the expected NFSv4.1 export mounted read-only at the specified path')


def check_environment(parent):
    if os.geteuid() != 0:
        raise RuntimeError('Run as root in an isolated recovery environment')
    if not os.environ.get('BW_SESSION'):
        raise RuntimeError('An unlocked private Bitwarden session is required')
    if parent.is_symlink() or not parent.is_dir() or parent.stat().st_uid != 0 or stat.S_IMODE(parent.stat().st_mode) != 0o700:
        raise RuntimeError('Parent must be a root-owned mode 0700 directory')
    fstype = run_checked(['findmnt', '-n', '-T', str(parent), '-o', 'FSTYPE'], text=True).strip()
    if fstype != 'tmpfs':
        raise RuntimeError('Use a private tmpfs directory for temporary credentials')
    options = run_checked(['findmnt', '-n', '-T', str(parent), '-o', 'OPTIONS'], text=True).strip().split(',')
    if 'noexec' in options:
        raise RuntimeError('Private tmpfs must permit execution of the verified temporary tools')
def check_local_host_archive(path):
    path = Path(path)
    if not path.is_absolute() or path.is_symlink() or not path.is_file() or path.name != host.ARCHIVE:
        raise RuntimeError('Select the exact regular PVE host snapshot archive')
    if path.resolve(strict=True) != path:
        raise RuntimeError('Local host snapshot path must not traverse symlinks or aliases')
    result = json.loads(run_checked(['findmnt', '-J', '-T', str(path), '-o', 'TARGET,SOURCE,FSTYPE,OPTIONS'], text=True))
    mounts = result.get('filesystems') or []
    if len(mounts) != 1:
        raise RuntimeError('Cannot identify local snapshot drive')
    mount = mounts[0]
    device = str(mount.get('source', ''))
    if (not device.startswith('/dev/') or device.startswith(('/dev/mapper/', '/dev/dm-'))
            or not path.is_relative_to(Path(mount.get('target', '/')))
            or 'ro' not in mount.get('options', '').split(',')
            or mount.get('fstype') not in ('ext2', 'ext3', 'ext4', 'xfs', 'btrfs')):
        raise RuntimeError('Local snapshot must be on a read-only local Linux filesystem')
    host.read_archive(path, host.HOST_FILES_SHA256)
    return path


def prepare(parent, source_archive, expected_sha, nas_mount=None, local_host_archive=None):
    parent = Path(parent)
    check_environment(parent)
    if (nas_mount is None) == (local_host_archive is None):
        raise RuntimeError('Choose exactly one host snapshot source')
    if nas_mount is not None:
        nas_mount = Path(nas_mount)
        if nas_mount.is_symlink() or not nas_mount.is_dir():
            raise RuntimeError('NAS mount path is missing or unsafe')
        check_mount(nas_mount)
    else:
        local_host_archive = check_local_host_archive(local_host_archive)
    if (parent / 'pve-recovery').exists() or (parent / 'pve-recovery').is_symlink():
        raise RuntimeError('Existing recovery bundle will not be overwritten')
    with tempfile.TemporaryDirectory(prefix='pve-online-', dir=parent) as temp:
        work = Path(temp)
        source = verify.stage(source_archive, expected_sha, work)
        source_tools = source / 'internals/tooling/pve-recovery'
        # The executing candidate and its dependencies must be from that verified release.
        for name in ('prepare-online-bundle.py', 'verify-source-release.py', 'prepare-bitwarden-inputs.py',
                     'assemble-host-archive.py', 'assemble-recovery-bundle.py', 'recovery-assets.py',
                     'setup-zsh.py', 'restore-host.py', 'restore-ssh.py', 'bootstrap.sh'):
            if (source_tools / name).read_bytes() != (HERE / name).read_bytes():
                raise RuntimeError('Executing tools do not match verified source: ' + name)
        assets = work / 'assets'; assets.mkdir(mode=0o700)
        for output, source_name in (('pve-bootstrap', 'bootstrap.sh'), ('pve-ssh-recovery', 'restore-ssh.py'),
                                    ('pve-host-recovery', 'restore-host.py'), ('pve-zsh-setup', 'setup-zsh.py')):
            shutil.copyfile(source_tools / source_name, assets / output)
        shutil.copyfile(source_tools / 'recovery-assets.py', assets / 'recovery-assets.py')
        shutil.copyfile(source / 'guide/PVE-Recovery-Online-and-USB-Methods.md', assets / 'README.md')
        with tarfile.open(assets / 'rotom-support.tar', 'w') as archive:
            for path in sorted(source.rglob('*')):
                if path.is_symlink():
                    raise RuntimeError('Verified source unexpectedly contains a symlink')
                archive.add(path, arcname=str(path.relative_to(source)), recursive=False)
        packages = assets / 'packages'; packages.mkdir(mode=0o700)
        for name, url in PACKAGES.items():
            download(url, packages / name)
        import hashlib
        for name, expected in ((next(iter(PACKAGES)), bundle.SUDO_SHA256), (host.RESTIC_DEB, host.RESTIC_SHA256)):
            if hashlib.sha256((packages / name).read_bytes()).hexdigest() != expected:
                raise RuntimeError('Downloaded package checksum differs: ' + name)
        for name in recovery_assets.PUBLIC_ASSETS:
            recovery_assets.download_asset(name, packages / name)
        staged = inputs.stage_inputs(work, inputs.select_inputs(bw_json('list', 'items'), lambda item_id: bw_json('get', 'item', item_id)))
        snapshots = assets / 'pve-host-snapshot'; snapshots.mkdir(mode=0o700)
        if local_host_archive is not None:
            shutil.copyfile(local_host_archive, snapshots / host.ARCHIVE)
            host.read_archive(snapshots / host.ARCHIVE, host.HOST_FILES_SHA256)
        else:
            extracted = work / 'restic-bin'; extracted.mkdir(mode=0o700)
            run_checked(['dpkg-deb', '-x', str(packages / host.RESTIC_DEB), str(extracted)])
            restic = extracted / 'usr/bin/restic'
            repo = nas_mount / 'pve-restic-backup'
            if repo.is_symlink() or not repo.is_dir():
                raise RuntimeError('Expected Restic repository is unavailable')
            env = {key: value for key, value in os.environ.items()
                   if not key.startswith(('RESTIC_', 'BW_'))}
            env['RESTIC_PASSWORD_FILE'] = str(staged / bundle.PASSWORD)
            common = [str(restic), '--no-lock', '--no-cache', '-r', str(repo)]
            if run_checked(common + ['list', 'locks'], env=env).strip():
                raise RuntimeError('Restic locks exist; retry after confirming backup activity has stopped')
            restore = work / 'restore'; restore.mkdir(mode=0o700)
            prefix = RESTORE_PREFIX
            command = common + ['restore', SNAPSHOT, '--verify', '--target', str(restore)]
            for name in host.FILES:
                command += ['--include', prefix + name]
            run_checked(command, env=env, timeout=1800)
            host_archive.assemble(restore / prefix.lstrip('/'), snapshots / host.ARCHIVE, host.HOST_FILES_SHA256)
        return bundle.assemble(parent, staged, assets)


def offer_bootstrap(target, read_input=input):
    target = Path(target)
    script = target / 'pve-bootstrap'
    if target.is_symlink() or not target.is_dir() or script.is_symlink() or not script.is_file():
        raise RuntimeError('Prepared bootstrap path is missing or unsafe')
    if script.read_bytes() != (HERE / 'bootstrap.sh').read_bytes():
        raise RuntimeError('Prepared bootstrap differs from the verified candidate')
    print('The bootstrap changes PVE users, SSH, storage and guest configuration.')
    print('For production, the original PVE and Rotom must be offline; review the recovery gates first.')
    if read_input('Type RUN-BOOTSTRAP to continue, or anything else to defer: ') != 'RUN-BOOTSTRAP':
        print('Bootstrap deferred. The bundle remains available while this recovery shell is open.')
        return
    env = {key: value for key, value in os.environ.items()
           if not key.startswith(('BW_', 'BITWARDENCLI_', 'RESTIC_'))}
    env['PATH'] = '/usr/sbin:/usr/bin:/sbin:/bin'
    print('Starting the interactive bootstrap; its existing checkpoints still apply.', flush=True)
    os.execve(str(script), [str(script), str(target)], env)


def main():
    if len(sys.argv) != 6 or sys.argv[4] not in ('--nas', '--local-host-archive'):
        raise RuntimeError('Usage: prepare-online-bundle.py PRIVATE-TMPFS SOURCE-TAR-GZ INDEPENDENT-SHA256 --nas READONLY-NAS-MOUNT | --local-host-archive READONLY-LOCAL-HOST-ARCHIVE')
    if not sys.stdin.isatty() or not sys.stdout.isatty():
        raise RuntimeError('An interactive console is required')
    local_source = sys.argv[4] == '--local-host-archive'
    if local_source:
        print('The selected local host snapshot must be on a read-only local drive.')
    else:
        print('This reads the NAS repository without creating a Restic lock.')
        print('Confirm no backup, retention, prune or other repository writer can run during preparation.')
    print('For production recovery, the original PVE and Rotom must be offline before reusing their network identities.')
    if local_source:
        pass
    elif input('Type NO-BACKUP-WRITERS after checking, or anything else to stop: ') != 'NO-BACKUP-WRITERS':
        raise RuntimeError('Repository writer confirmation is required')
    if sys.argv[4] == '--local-host-archive':
        target = prepare(*sys.argv[1:4], local_host_archive=sys.argv[5])
    else:
        target = prepare(*sys.argv[1:4], nas_mount=sys.argv[5])
    print('Candidate bundle prepared:', target)
    print('Candidate only: complete the isolated rehearsal before using this for recovery.')
    offer_bootstrap(target)


if __name__ == '__main__':
    os.umask(0o077)
    try:
        main()
    except (OSError, ValueError, RuntimeError, subprocess.SubprocessError, tarfile.TarError) as exc:
        print('STOP:', str(exc), file=sys.stderr)
        sys.exit(1)
