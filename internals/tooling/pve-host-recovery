#!/usr/bin/env python3
"""Candidate staging of explicitly selected PVE host files from a recovery archive."""
import hashlib
import json
import os
from pathlib import Path
import re
import stat
import subprocess
import sys
import tarfile
import tempfile

ARCHIVE = 'pve-restic-staging-c5476883.tar'
HOST_FILES_SHA256 = '5245044bedf67f48b700aaf15cd13adeaefe82261f82e89d5e2756c6c8d75033'
RESTIC_DEB = 'restic_0.18.0-1+b4_amd64.deb'
RESTIC_SHA256 = '4888fb20b272a28b84ac39171b7d7f0d9a58c2aeae51ec28e54684648d66e12c'
RESTIC_VERSION = '0.18.0-1+b4'
RESTIC_MOUNT = '/mnt/nas-pve-restic-backup'
RESTIC_SOURCE = '192.168.1.70:/PVE_Restic_Backup'
FSTAB_ENTRY = ('192.168.1.70:/PVE_Restic_Backup /mnt/nas-pve-restic-backup nfs '
               'vers=4.1,defaults,_netdev,nofail,x-systemd.automount,x-systemd.mount-timeout=30s 0 0')
PREFIX = 'pve-restic-recovery/files/'
FILES = {
    'usr/local/sbin/pve-cpu-temp-api': 0o755,
    'usr/local/sbin/pve-backup-status-api': 0o755,
    'usr/local/sbin/weekly-host-maintenance': 0o750,
    'usr/local/sbin/pve-restic-backup': 0o700,
    'usr/local/sbin/rotom-vm-vzdump-manual': 0o700,
    'usr/local/bin/backup-restic-to-nas': 0o755,
    'usr/local/bin/backup-rotom-vm-to-nas': 0o755,
    'etc/systemd/system/pve-cpu-temp-api.service': 0o644,
    'etc/systemd/system/pve-backup-status-api.service': 0o644,
    'etc/systemd/system/pve-weekly-maintenance.service': 0o644,
    'etc/systemd/system/pve-weekly-maintenance.timer': 0o644,
    'etc/systemd/system/rotom-cpu-governor.service': 0o644,
    'etc/systemd/system/pve-restic-backup.service': 0o644,
    'etc/systemd/system/pve-restic-backup.timer': 0o644,
    'etc/systemd/system/rotom-vm-vzdump-manual.service': 0o644,
}


def fail(message):
    raise RuntimeError(message)


def host_files_digest(contents):
    digest = hashlib.sha256()
    for name in sorted(contents):
        data = contents[name]
        digest.update(name.encode() + b'\0' + str(FILES[name]).encode() + b'\0' + len(data).to_bytes(8, 'big') + data)
    return digest.hexdigest()


def read_archive(path, expected_digest=HOST_FILES_SHA256):
    if path.is_symlink() or not path.is_file():
        fail('Missing or unsafe PVE host archive')
    if path.stat().st_size > 64 * 1024 * 1024:
        fail('PVE host archive is unexpectedly large')
    contents = {}
    with path.open('rb') as stream:
        with tarfile.open(fileobj=stream, mode='r:') as archive:
            for member in archive:
                if not member.name.startswith(PREFIX):
                    continue
                name = member.name[len(PREFIX):]
                if name not in FILES:
                    continue
                if name in contents or not member.isfile() or member.size <= 0 or member.size > 4 * 1024 * 1024:
                    fail('Unexpected or duplicate archived host file: ' + name)
                if stat.S_IMODE(member.mode) != FILES[name]:
                    fail('Archived host file mode differs: ' + name)
                member_stream = archive.extractfile(member)
                if member_stream is None:
                    fail('Cannot read archived host file: ' + name)
                contents[name] = member_stream.read()
    if set(contents) != set(FILES):
        fail('PVE host archive lacks required selected files')
    if host_files_digest(contents) != expected_digest:
        fail('Selected PVE host files do not match the reviewed recovery snapshot')
    return contents


def stage_files(root, contents, uid=0, gid=0):
    """Install only known files; reject conflicts and undo newly created files on error."""
    if set(contents) != set(FILES):
        fail('Incomplete selected host file set')
    create = []
    for name, mode in FILES.items():
        path = root / name
        parent = path.parent
        while parent != root:
            if parent.is_symlink() or not parent.is_dir():
                fail('Host file parent is missing or unsafe: ' + str(parent))
            parent = parent.parent
        if path.is_symlink():
            fail('Host file is a symbolic link: ' + str(path))
        if path.exists():
            if not path.is_file() or path.read_bytes() != contents[name]:
                fail('Existing host file differs: ' + str(path))
            s = path.stat()
            if stat.S_IMODE(s.st_mode) != mode or s.st_uid != uid or s.st_gid != gid:
                fail('Existing host file metadata differs: ' + str(path))
        else:
            create.append((path, contents[name], mode))
    made = []
    try:
        for path, data, mode in create:
            fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW, mode)
            made.append(path)
            with os.fdopen(fd, 'wb') as stream:
                os.fchmod(stream.fileno(), mode)
                os.fchown(stream.fileno(), uid, gid)
                stream.write(data)
                stream.flush()
                os.fsync(stream.fileno())
            if path.read_bytes() != data:
                fail('Cannot verify installed host file: ' + str(path))
    except Exception:
        for path in reversed(made):
            try:
                path.unlink()
            except OSError:
                print('Could not remove partial file:', path, file=sys.stderr)
        raise
    return len(create)


def checked(args, *, env=None):
    try:
        result = subprocess.run(args, capture_output=True, text=True, env=env, timeout=120)
    except subprocess.TimeoutExpired:
        fail('Command timed out: ' + args[0] + '; inspect partial state before retrying')
    if result.returncode:
        fail('Command failed: ' + args[0] + '; inspect the console and system logs')
    return result.stdout


def fstab_update(data):
    """Append the one reviewed NFS contract, or preserve an identical entry."""
    expected = FSTAB_ENTRY.split()
    entries = [line.split() for line in data.splitlines()
               if line.strip() and not line.lstrip().startswith('#')]
    found = [entry for entry in entries if len(entry) > 1 and entry[1] == RESTIC_MOUNT]
    if found:
        if len(found) != 1 or found[0] != expected:
            fail('Existing PVE Restic mount configuration differs')
        return data
    return data + ('' if not data or data.endswith('\n') else '\n') + FSTAB_ENTRY + '\n'


def check_restic_package(bundle):
    directory = bundle / 'packages'
    if directory.is_symlink() or not directory.is_dir():
        fail('Missing or unsafe offline package directory')
    package = directory / RESTIC_DEB
    if package.is_symlink() or not package.is_file():
        fail('Missing verified offline Restic package')
    with package.open('rb') as stream:
        if hashlib.file_digest(stream, 'sha256').hexdigest() != RESTIC_SHA256:
            fail('Offline Restic package checksum differs')
    return package


def ensure_restic(bundle):
    package = check_restic_package(bundle)
    result = subprocess.run(['dpkg-query', '-W', '-f=${Status} ${Version}', 'restic'],
                            capture_output=True, text=True)
    if result.returncode == 0 and result.stdout.startswith('install ok installed '):
        if result.stdout.strip() != 'install ok installed ' + RESTIC_VERSION:
            fail('Existing Restic package version differs')
        return
    if result.returncode == 0:
        fail('Existing Restic package state needs review')
    checked(['dpkg', '-i', str(package)])
    installed = checked(['dpkg-query', '-W', '-f=${Status} ${Version}', 'restic']).strip()
    if installed != 'install ok installed ' + RESTIC_VERSION:
        fail('Cannot verify the installed Restic package')


def read_password(bundle):
    snapshot = bundle / 'pve-host-snapshot'
    if snapshot.is_symlink() or not snapshot.is_dir():
        fail('Missing or unsafe PVE host snapshot directory')
    source_dir = snapshot / 'credentials'
    source = source_dir / 'pve-restic-repository-password'
    if source_dir.is_symlink() or not source_dir.is_dir() or source.is_symlink() or not source.is_file():
        fail('Missing protected PVE Restic password source')
    data = source.read_bytes()
    if not data or len(data) > 65536:
        fail('Invalid PVE Restic password source')
    return data


def restore_password(bundle):
    data = read_password(bundle)
    directory = Path('/etc/restic')
    if directory.is_symlink() or (directory.exists() and not directory.is_dir()):
        fail('PVE Restic credential directory differs')
    directory.mkdir(mode=0o700, exist_ok=True)
    info = directory.stat()
    if info.st_uid != 0 or info.st_gid != 0 or stat.S_IMODE(info.st_mode) != 0o700:
        fail('PVE Restic credential directory ownership or mode differs')
    target = directory / 'restic-repository-password'
    if target.is_symlink():
        fail('PVE Restic password path is a symbolic link')
    if target.exists():
        info = target.stat()
        if (not target.is_file() or info.st_uid != 0 or info.st_gid != 0 or
                stat.S_IMODE(info.st_mode) != 0o600 or target.read_bytes() != data):
            fail('Existing PVE Restic password differs')
        return
    fd = os.open(target, os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW, 0o600)
    with os.fdopen(fd, 'wb') as stream:
        stream.write(data)
        stream.flush()
        os.fsync(stream.fileno())
    if target.read_bytes() != data:
        fail('Cannot verify the restored PVE Restic password')


def setup_restic_mount(backup):
    fstab = Path('/etc/fstab')
    if fstab.is_symlink() or not fstab.is_file():
        fail('Unexpected fstab path')
    old = fstab.read_text()
    new = fstab_update(old)
    mountpoint = Path(RESTIC_MOUNT)
    if mountpoint.is_symlink() or (mountpoint.exists() and not mountpoint.is_dir()):
        fail('PVE Restic mountpoint differs')
    if not mountpoint.exists():
        mountpoint.mkdir(mode=0o755)
    mounted = subprocess.run(['mountpoint', '-q', RESTIC_MOUNT], timeout=10).returncode == 0
    if not mounted and any(mountpoint.iterdir()):
        fail('PVE Restic mountpoint contains local files')
    if new != old:
        (backup / 'fstab').write_text(old)
        (backup / 'fstab').chmod(0o600)
        info = fstab.stat()
        fd, temporary = tempfile.mkstemp(prefix='.pve-host-recovery-', dir=fstab.parent)
        try:
            with os.fdopen(fd, 'w') as stream:
                os.fchmod(stream.fileno(), stat.S_IMODE(info.st_mode))
                os.fchown(stream.fileno(), info.st_uid, info.st_gid)
                stream.write(new)
                stream.flush()
                os.fsync(stream.fileno())
            os.replace(temporary, fstab)
        finally:
            if os.path.exists(temporary):
                os.unlink(temporary)
    checked(['systemctl', 'daemon-reload'])
    if not mounted:
        checked(['mount', RESTIC_MOUNT])
    # A persistent systemd automount may be present without the underlying NFS mount.
    # Accessing the expected repository path triggers that mount before verification.
    checked(['stat', '--', RESTIC_MOUNT + '/pve-restic-backup'])
    result = checked(['findmnt', '-rn', '-M', RESTIC_MOUNT, '-t', 'nfs4', '-o', 'SOURCE,OPTIONS'])
    lines = [line.split(None, 1) for line in result.splitlines()]
    if len(lines) != 1 or len(lines[0]) != 2 or lines[0][0] != RESTIC_SOURCE:
        fail('PVE Restic mount source differs')
    options = set(lines[0][1].split(','))
    if 'vers=4.1' not in options or 'clientaddr=192.168.1.68' not in options:
        fail('PVE Restic mount protocol or client address differs')


def verify_restic_repository():
    env = {key: value for key, value in os.environ.items() if not key.startswith('RESTIC_')}
    env['RESTIC_PASSWORD_FILE'] = '/etc/restic/restic-repository-password'
    env['RESTIC_REPOSITORY'] = RESTIC_MOUNT + '/pve-restic-backup'
    locks = checked(['restic', '--no-lock', '--no-cache', 'list', 'locks'], env=env)
    if locks.strip():
        fail('PVE Restic repository has a lock; inspect before activation')
    snapshots = checked(['restic', '--no-lock', '--no-cache', '--json', 'snapshots'], env=env)
    result = json.loads(snapshots)
    if not isinstance(result, list) or not result:
        fail('No PVE Restic recovery snapshots found')


def prepare_restic(bundle):
    """Prepare the new host and read the repository without starting a backup."""
    ensure_restic(bundle)
    restore_password(bundle)
    backup = Path(tempfile.mkdtemp(prefix='pve-host-recovery-', dir='/root'))
    print('PVE host configuration rollback directory:', backup, flush=True)
    setup_restic_mount(backup)
    verify_restic_repository()
    print('PVE Restic mount and repository verified read-only; backup timers remain stopped.')


def job_matches(job, enabled):
    expected = {'enabled': enabled, 'schedule': '05:00', 'storage': 'nas-rotom-vm-backup',
                'vmid': '100', 'mode': 'snapshot', 'compress': 'zstd', 'node': 'pve',
                'repeat-missed': 0,
                'notes-template': 'Scheduled Rotom VM backup - {{guestname}} VM {{vmid}} on {{node}}'}
    if not isinstance(job, dict) or any(str(job.get(key)) != str(value) for key, value in expected.items()):
        return False
    prune = job.get('prune-backups')
    return isinstance(prune, dict) and {k: str(v) for k, v in prune.items()} == {
        'keep-daily': '7', 'keep-monthly': '6', 'keep-weekly': '4'}


def governor_supported(root=Path('/sys/devices/system/cpu/cpufreq')):
    policies = sorted(root.glob('policy*'))
    if not policies:
        return False
    for policy in policies:
        available = policy / 'scaling_available_governors'
        if not available.is_file() or 'powersave' not in available.read_text().split():
            fail('CPU governor capabilities differ; review the hardware before activation')
    return True


def activate_jobs(bundle):
    """Apply the exact reviewed schedules only after the operator checkpoint."""
    if checked(['hostname', '-s']).strip() != 'pve':
        fail('PVE node name differs from the reviewed backup job')
    if checked(['qm', 'status', '100']).strip() != 'status: running':
        fail('Start and verify Rotom VM 100 before activating backups')
    config = checked(['qm', 'config', '100']).splitlines()
    network = [line for line in config if re.match(r'^net\d+:', line)]
    if 'onboot: 1' not in config or network != ['net0: virtio=BC:24:11:97:10:47,bridge=vmbr0']:
        fail('Rotom VM startup or network identity differs from the reviewed settings')
    vm_mount = checked(['findmnt', '-rn', '-M', '/mnt/pve/nas-rotom-vm-backup',
                        '-t', 'nfs4', '-o', 'SOURCE,OPTIONS']).strip().split(None, 1)
    if (len(vm_mount) != 2 or vm_mount[0] != '192.168.1.70:/Rotom_VM_Backup' or
            not {'vers=4.1', 'clientaddr=192.168.1.68'}.issubset(set(vm_mount[1].split(',')))):
        fail('VM backup mount source or protocol differs')
    jobs = json.loads(checked(['pvesh', 'get', '/cluster/backup', '--output-format', 'json']))
    if not isinstance(jobs, list) or jobs:
        fail('Existing PVE backup jobs need review before activation')
    for unit in ('pve-restic-backup.timer', 'pve-weekly-maintenance.timer',
                 'pve-backup-status-api.service', 'pve-cpu-temp-api.service',
                 'rotom-cpu-governor.service'):
        if subprocess.run(['systemctl', 'is-enabled', '--quiet', unit]).returncode == 0:
            fail('Existing enabled unit needs review: ' + unit)
    for unit in ('pve-restic-backup.service', 'pve-restic-backup.timer',
                 'pve-weekly-maintenance.service', 'pve-weekly-maintenance.timer',
                 'pve-backup-status-api.service', 'pve-cpu-temp-api.service',
                 'rotom-cpu-governor.service', 'rotom-vm-vzdump-manual.service'):
        if subprocess.run(['systemctl', 'is-active', '--quiet', unit]).returncode == 0:
            fail('Existing active unit needs review: ' + unit)
    governor = governor_supported()
    if not governor:
        print('CPU governor deferred: this host exposes no CPU frequency policies.', flush=True)
    prepare_restic(bundle)
    units = ['pve-backup-status-api.service', 'pve-cpu-temp-api.service',
             'pve-weekly-maintenance.timer']
    if governor:
        units.append('rotom-cpu-governor.service')
    for unit in units:
        checked(['systemctl', 'enable', '--now', unit])
    checked(['pvesh', 'create', '/cluster/backup', '--id', 'rotom-vm-daily', '--enabled', '0',
             '--compress', 'zstd', '--mode', 'snapshot', '--node', 'pve',
             '--notes-template', 'Scheduled Rotom VM backup - {{guestname}} VM {{vmid}} on {{node}}',
             '--prune-backups', 'keep-daily=7,keep-monthly=6,keep-weekly=4',
             '--repeat-missed', '0', '--schedule', '05:00', '--storage', 'nas-rotom-vm-backup',
             '--vmid', '100'])
    created = json.loads(checked(['pvesh', 'get', '/cluster/backup/rotom-vm-daily', '--output-format', 'json']))
    if not job_matches(created, 0):
        fail('Created VM backup job differs; it remains disabled and requires review')
    checked(['pvesh', 'set', '/cluster/backup/rotom-vm-daily', '--enabled', '1'])
    checked(['systemctl', 'enable', '--now', 'pve-restic-backup.timer'])
    for unit in units + ['pve-restic-backup.timer']:
        checked(['systemctl', 'is-enabled', '--quiet', unit])
        checked(['systemctl', 'is-active', '--quiet', unit])
    job = json.loads(checked(['pvesh', 'get', '/cluster/backup/rotom-vm-daily', '--output-format', 'json']))
    if not job_matches(job, 1):
        fail('Cannot verify the restored VM backup job')
    if governor:
        print('PVE services and reviewed backup schedules activated and checked.')
    else:
        print('Reviewed backup schedules and supported services activated; CPU governor remains deferred.')


def main():
    if os.geteuid() != 0 or len(sys.argv) != 3 or not sys.stdin.isatty() or not sys.stdout.isatty():
        fail('Run as root from the interactive PVE bootstrap')
    if os.environ.get('PVE_HOST_BOOTSTRAP_CONFIRMED') != '1':
        fail('Run only from the guarded PVE bootstrap')
    version = subprocess.run(['pveversion'], capture_output=True, text=True)
    if version.returncode or not version.stdout.startswith('pve-manager/9.2.'):
        fail('PVE host staging requires PVE 9.2')
    if Path('/etc/pve/corosync.conf').exists():
        fail('Clustered PVE requires a separate host recovery review')
    result = subprocess.run(['pvesh', 'get', '/cluster/resources', '--type', 'vm',
                             '--output-format', 'json'], capture_output=True, text=True)
    if result.returncode:
        fail('Cannot inspect the PVE guest inventory')
    guests = json.loads(result.stdout)
    mode, bundle = sys.argv[1], Path(sys.argv[2])
    if mode not in ('preflight', 'preflight-resume', 'stage', 'activate'):
        fail('Choose the guarded preflight, stage or activation step')
    snapshot = bundle / 'pve-host-snapshot'
    if snapshot.is_symlink() or not snapshot.is_dir():
        fail('Missing or unsafe PVE host snapshot directory')
    if mode in ('preflight', 'preflight-resume'):
        if mode == 'preflight' and guests != []:
            fail('Host preflight requires an empty PVE guest inventory')
        if mode == 'preflight-resume' and (not isinstance(guests, list) or len(guests) != 1 or
                int(guests[0].get('vmid', -1)) != 100 or guests[0].get('status') != 'stopped'):
            fail('Resume preflight requires only VM 100, stopped')
        read_archive(bundle / 'pve-host-snapshot' / ARCHIVE)
        check_restic_package(bundle)
        read_password(bundle)
        print('PVE host archive, offline Restic package and password source are present.')
        return
    expected_status = 'stopped' if mode == 'stage' else 'running'
    if not isinstance(guests, list) or len(guests) != 1 or int(guests[0].get('vmid', -1)) != 100 or guests[0].get('status') != expected_status:
        fail('PVE guest inventory or VM 100 status differs')
    archive = bundle / 'pve-host-snapshot' / ARCHIVE
    contents = read_archive(archive)
    if mode == 'stage':
        config = subprocess.run(['qm', 'config', '100'], capture_output=True, text=True)
        network = [line for line in config.stdout.splitlines() if re.match(r'^net\d+:', line)]
        if config.returncode or 'onboot: 0' not in config.stdout.splitlines() or network != [
                'net0: virtio=BC:24:11:97:10:47,bridge=vmbr0,link_down=1']:
            fail('VM 100 must have startup disabled and its network disconnected')
        count = stage_files(Path('/'), contents)
        print('Selected PVE host files staged:', count, 'new files; no services or backup jobs activated.')
        prepare_restic(bundle)
    else:
        # An activation must never silently install missing or changed source files.
        for name, mode_expected in FILES.items():
            path = Path('/') / name
            if path.is_symlink() or not path.is_file():
                fail('A staged host file is missing or unsafe: ' + name)
            info = path.stat()
            if (path.read_bytes() != contents[name] or stat.S_IMODE(info.st_mode) != mode_expected or
                    info.st_uid != 0 or info.st_gid != 0):
                fail('A staged host file differs: ' + name)
        activate_jobs(bundle)


if __name__ == '__main__':
    os.umask(0o077)
    try:
        main()
    except (OSError, RuntimeError, ValueError, tarfile.TarError, subprocess.TimeoutExpired) as exc:
        print('STOP:', exc, file=sys.stderr)
        sys.exit(1)
