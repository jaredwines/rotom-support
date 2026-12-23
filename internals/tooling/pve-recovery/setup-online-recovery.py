#!/usr/bin/env python3
"""Candidate setup for a temporary Bitwarden CLI and read-only NAS mount.

Run only from an independently checksum-verified source release.
"""
import hashlib
import importlib.machinery
import io
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import urllib.request
import zipfile

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
online = importlib.machinery.SourceFileLoader('online_recovery', str(HERE / 'prepare-online-bundle.py')).load_module()
CLI_URL = 'https://github.com/bitwarden/clients/releases/download/cli-v2026.11.2/bw-bit-linux-2026.11.2.zip'
CLI_SHA256 = '977bd4e52e0164285cd0567fc1767d5ce768eb325ca3cf6fde07ae0782f480c1'
CLI_SIZE_LIMIT = 128 * 1024 * 1024
CLI_EXPANDED_LIMIT = 192 * 1024 * 1024


def get_cli(url=CLI_URL, expected=CLI_SHA256):
    with urllib.request.urlopen(url, timeout=90) as response:
        if not response.geturl().startswith('https://'):
            raise RuntimeError('Bitwarden download redirected away from HTTPS')
        data = response.read(CLI_SIZE_LIMIT + 1)
    if not data or len(data) > CLI_SIZE_LIMIT or hashlib.sha256(data).hexdigest() != expected:
        raise RuntimeError('Bitwarden archive failed its pinned checksum or size limit')
    with zipfile.ZipFile(io.BytesIO(data)) as archive:
        members = archive.infolist()
        if len(members) != 1 or members[0].filename != 'bw' or members[0].is_dir() or members[0].file_size > CLI_EXPANDED_LIMIT:
            raise RuntimeError('Unexpected Bitwarden archive contents')
        binary = archive.read(members[0])
    if not binary or len(binary) > CLI_EXPANDED_LIMIT:
        raise RuntimeError('Unexpected Bitwarden executable size')
    return binary


def command(args, **kwargs):
    p = subprocess.run(args, capture_output=True, timeout=180, **kwargs)
    if p.returncode:
        raise RuntimeError('Required command failed: ' + Path(args[0]).name)
    return p.stdout


def login_cli(cli, env):
    """Keep the session key out of the console, arguments and shell history."""
    print('Sign in to Bitwarden privately; complete any verification prompts.', flush=True)
    result = subprocess.run([str(cli), 'login', '--raw'], stdout=subprocess.PIPE,
                            text=True, env=env, timeout=600)
    session = result.stdout.strip() if result.stdout else ''
    if result.returncode or not re.fullmatch(r'[A-Za-z0-9+/]{32,4094}={0,2}', session):
        raise RuntimeError('Bitwarden login did not return a valid private session')
    return session


def require_no_child_mounts(work):
    mounts = subprocess.run(['findmnt', '-rn', '-o', 'TARGET'], capture_output=True, text=True, timeout=30)
    if mounts.returncode or any(line.startswith(str(work) + '/') for line in mounts.stdout.splitlines()):
        raise RuntimeError('Cannot verify workspace is unmounted; workspace preserved at ' + str(work))


def preflight():
    if os.geteuid() != 0 or not sys.stdin.isatty() or not sys.stdout.isatty():
        raise RuntimeError('Run as root at the interactive PVE console')
    if not shutil.which('pveversion') or not command(['pveversion'], text=True).startswith('pve-manager/9.2.'):
        raise RuntimeError('This candidate requires PVE 9.2')
    import json
    resources = json.loads(command(['pvesh', 'get', '/cluster/resources', '--type', 'vm', '--output-format', 'json'], text=True))
    if resources != []:
        raise RuntimeError('PVE guest inventory must be empty')
    fstype = command(['findmnt', '-n', '-T', '/run', '-o', 'FSTYPE'], text=True).strip()
    if fstype != 'tmpfs':
        raise RuntimeError('/run must be tmpfs')


def setup(source_archive, expected, confirm=True, source_mode=None, local_host_archive=None):
    preflight()
    if confirm:
        print('Confirm the original PVE and Rotom are offline before using their production network identities.')
        print('For a separately authorized rehearsal, isolate the private network and use synthetic sources or verified read-only copies.')
        print('Disconnect external access before installing the real host SSH identity or starting a recovered guest.')
        if input('Type ISOLATED-OR-OFFLINE after checking, or anything else to stop: ') != 'ISOLATED-OR-OFFLINE':
            raise RuntimeError('Isolation or offline confirmation is required')
    work = Path(tempfile.mkdtemp(prefix='pve-online-setup-', dir='/run'))
    mount_attempted = False
    workspace_attempted = False
    try:
        # Fresh PVE 9.2 mounts /run noexec; use a separate private executable tmpfs.
        workspace_attempted = True
        command(['mount', '-t', 'tmpfs', '-o', 'rw,exec,nosuid,nodev,mode=0700,size=1G', 'tmpfs', str(work)])
        source = online.verify.stage(source_archive, expected, work)
        tools = source / 'internals/tooling/pve-recovery'
        for name in ('setup-online-recovery.py', 'prepare-online-bundle.py', 'verify-source-release.py',
                     'prepare-bitwarden-inputs.py', 'assemble-host-archive.py', 'assemble-recovery-bundle.py',
                     'restore-host.py', 'restore-ssh.py', 'bootstrap.sh'):
            if (tools / name).read_bytes() != (HERE / name).read_bytes():
                raise RuntimeError('Running tools differ from verified release: ' + name)
        bin_dir = work / 'bin'; bin_dir.mkdir(mode=0o700)
        cli = bin_dir / 'bw'; cli.write_bytes(get_cli()); cli.chmod(0o700)
        env = {key: value for key, value in os.environ.items() if not key.startswith(('BW_', 'RESTIC_', 'BITWARDENCLI_'))}
        env['BITWARDENCLI_APPDATA_DIR'] = str(work / 'bitwarden-data')
        env['PATH'] = str(bin_dir) + ':' + env.get('PATH', '/usr/sbin:/usr/bin:/sbin:/bin')
        env['HISTFILE'] = '/dev/null'
        appdata = Path(env['BITWARDENCLI_APPDATA_DIR']); appdata.mkdir(mode=0o700)
        version = command([str(cli), '--version'], text=True, env=env).strip()
        if version != '2026.11.2':
            raise RuntimeError('Bitwarden CLI version differs')
        if source_mode is None:
            print('\nChoose PVE host recovery source:')
            print('1. NAS PVE Restic repository (read-only; confirm no writers)')
            print('2. Existing PVE host snapshot archive on a read-only local drive')
            source_mode = input('Enter 1 or 2: ').strip()
        if source_mode == '1':
            if not shutil.which('mount.nfs'):
                raise RuntimeError('NFS client tools are not available for the NAS source')
            mountpoint = work / 'nas'; mountpoint.mkdir(mode=0o700)
            # The private mountpoint was created above; never unmount a pre-existing mount.
            mount_attempted = True
            command(['mount', '-t', 'nfs', '-o', 'ro,nosuid,nodev,noexec,vers=4.1', online.host.RESTIC_SOURCE, str(mountpoint)])
            online.check_mount(mountpoint)
        elif source_mode == '2':
            if local_host_archive is None:
                print('Mount the data drive read-only before continuing. Do not connect the old PVE SSD.')
                local_host_archive = input('Full path to pve-restic-staging-c5476883.tar: ').strip()
            # Validate now, before the vault login; the preparer validates it again.
            online.check_local_host_archive(local_host_archive)
            mountpoint = None
        else:
            raise RuntimeError('Choose 1 for NAS or 2 for a local host snapshot')
        parent = work / 'private'; parent.mkdir(mode=0o700)
        print('\nTemporary CLI and selected read-only host source are ready.')
        env['BW_SESSION'] = login_cli(cli, env)
        args = ['python3', str(tools / 'prepare-online-bundle.py'), str(parent), str(source_archive), expected]
        if source_mode == '1':
            args.extend(['--nas', str(mountpoint)])
        else:
            args.extend(['--local-host-archive', str(local_host_archive)])
        print('The temporary bundle is available during the interactive recovery only.')
        print('The preparer offers an explicit bootstrap handoff; its existing checkpoints still apply.', flush=True)
        rc = subprocess.run(args, env=env).returncode
        if rc:
            raise RuntimeError('Online recovery preparation stopped; inspect the reported state')
    finally:
        try:
            if 'env' in locals() and 'appdata' in locals() and appdata.is_dir():
                result = subprocess.run([str(cli), 'logout'], env=env, capture_output=True, timeout=30)
                if result.returncode:
                    print('Warning: temporary Bitwarden logout did not succeed.', file=sys.stderr)
        except (OSError, subprocess.SubprocessError):
            print('Warning: could not log out the temporary Bitwarden CLI.', file=sys.stderr)
        if 'env' in locals():
            env.pop('BW_SESSION', None)
        if mount_attempted:
            found = subprocess.run(['findmnt', '-rn', '-M', str(mountpoint)], capture_output=True, timeout=30)
            if found.returncode == 0:
                result = subprocess.run(['umount', str(mountpoint)], capture_output=True, timeout=60)
                if result.returncode:
                    print('STOP: NAS unmount failed; temporary workspace preserved at ' + str(work), file=sys.stderr)
                    raise RuntimeError('Unmount the NAS before removing the temporary workspace')
            elif found.returncode != 1:
                raise RuntimeError('Cannot check NAS mount; workspace preserved at ' + str(work))
        require_no_child_mounts(work)
        if workspace_attempted:
            workspace = subprocess.run(['findmnt', '-rn', '-M', str(work)], capture_output=True, timeout=30)
            if workspace.returncode == 0:
                result = subprocess.run(['umount', str(work)], capture_output=True, timeout=60)
                if result.returncode:
                    raise RuntimeError('Temporary workspace unmount failed; workspace preserved at ' + str(work))
            elif workspace.returncode != 1:
                raise RuntimeError('Cannot verify workspace mount; workspace preserved at ' + str(work))
        shutil.rmtree(work)


def main():
    if len(sys.argv) != 3:
        raise RuntimeError('Usage: setup-online-recovery.py SOURCE-TAR-GZ INDEPENDENT-SHA256')
    setup(sys.argv[1], sys.argv[2])
    print('Temporary recovery setup removed.')


if __name__ == '__main__':
    os.umask(0o077)
    try:
        main()
    except (OSError, ValueError, RuntimeError, subprocess.SubprocessError, zipfile.BadZipFile) as exc:
        print('STOP:', str(exc), file=sys.stderr)
        sys.exit(1)
