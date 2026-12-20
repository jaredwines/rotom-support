#!/usr/bin/env python3
"""Candidate PVE SSH restoration. Run only from the guarded PVE bootstrap."""
import json
import os
from pathlib import Path
import pwd
import stat
import subprocess
import sys
import tempfile


def fail(message):
    raise RuntimeError(message)


def regular(path, required=True):
    if path.is_symlink():
        fail('Unexpected symbolic link: ' + str(path))
    if not path.exists():
        if required:
            fail('Missing file: ' + str(path))
        return False
    if not path.is_file():
        fail('Expected a regular file: ' + str(path))
    return True


def combine(existing, saved):
    """Preserve complete lines and options, adding only byte-identical missing lines."""
    lines = existing.splitlines()
    seen = set(lines)
    for line in saved.splitlines():
        if line not in seen:
            lines.append(line)
            seen.add(line)
    return b'\n'.join(lines) + b'\n' if lines else b''


def check_authorizations(auth, scratch):
    for number, line in enumerate(auth.splitlines()):
        if not line.strip() or line.lstrip().startswith(b'#'):
            continue
        candidate = scratch / ('authorization-' + str(number))
        candidate.write_bytes(line + b'\n')
        if subprocess.run(['ssh-keygen', '-lf', str(candidate)], capture_output=True).returncode:
            fail('Invalid SSH authorization line')


def check_key_pair(private, public, auth, scratch):
    private_copy = scratch / 'root-key'
    private_copy.write_bytes(private)
    private_copy.chmod(0o600)
    derived = subprocess.run(['ssh-keygen', '-y', '-f', str(private_copy)], capture_output=True)
    if derived.returncode or derived.stdout.split()[:2] != public.split()[:2]:
        fail('Saved root SSH key pair does not match')
    public_copy = scratch / 'root-key.pub'
    public_copy.write_bytes(public)
    auth_copy = scratch / 'authorized_keys'
    auth_copy.write_bytes(auth)
    public_fp = subprocess.run(['ssh-keygen', '-lf', str(public_copy)], capture_output=True)
    auth_fp = subprocess.run(['ssh-keygen', '-lf', str(auth_copy)], capture_output=True)
    if public_fp.returncode or auth_fp.returncode or len(public_fp.stdout.split()) < 2:
        fail('Invalid saved root SSH authorization')
    wanted = public_fp.stdout.split()[1]
    if wanted not in [line.split()[1] for line in auth_fp.stdout.splitlines() if len(line.split()) >= 2]:
        fail('Saved root SSH key is not authorized')
    check_authorizations(auth, scratch)


def replace_local(path, data, mode, uid, gid):
    fd, temporary = tempfile.mkstemp(prefix='.pve-ssh-recovery-', dir=path.parent)
    try:
        with os.fdopen(fd, 'wb') as stream:
            os.fchmod(stream.fileno(), mode)
            os.fchown(stream.fileno(), uid, gid)
            stream.write(data)
            stream.flush()
            os.fsync(stream.fileno())
        os.replace(temporary, path)
    finally:
        if os.path.exists(temporary):
            os.unlink(temporary)


def write_pve_authorization(path, data):
    fd = os.open(path, os.O_WRONLY | os.O_TRUNC | os.O_NOFOLLOW)
    with os.fdopen(fd, 'wb') as stream:
        stream.write(data)


def restore(bundle, root, backup, jared_uid, jared_gid, root_uid=0, root_gid=0, scratch_dir=None):
    """Restore selected SSH files; root and backup parameters permit isolated tests."""
    source = bundle / 'ssh-recovery'
    for directory in (source, source / 'root', source / 'jared'):
        if directory.is_symlink() or not directory.is_dir():
            fail('Missing or unsafe SSH recovery directory')
    needed = ['root/id_rsa', 'root/id_rsa.pub', 'root/config', 'root/known_hosts',
              'root/authorized_keys', 'jared/known_hosts']
    data = {}
    for name in needed:
        path = source / name
        regular(path)
        data[name] = path.read_bytes()
        if not data[name]:
            fail('Empty SSH recovery input: ' + name)
    if (root / 'etc/pve/corosync.conf').exists():
        fail('Clustered PVE requires separate SSH recovery review')
    root_ssh, jared_ssh = root / 'root/.ssh', root / 'home/jared/.ssh'
    for path in (root_ssh, jared_ssh):
        if path.is_symlink() or not path.is_dir():
            fail('Unsafe SSH directory: ' + str(path))
    auth_path = root / 'etc/pve/priv/authorized_keys'
    regular(auth_path)
    root_auth_link = root_ssh / 'authorized_keys'
    if not root_auth_link.is_symlink() or os.readlink(root_auth_link) != '/etc/pve/priv/authorized_keys':
        fail('Unexpected PVE root authorization link')
    backup_link = root_ssh / 'authorized_keys.backup'
    backup_link_exists = backup_link.is_symlink()
    if backup_link_exists:
        if os.readlink(backup_link) != '/etc/pve/priv/authorized_keys':
            fail('Unexpected PVE root backup authorization link')
    elif backup_link.exists():
        fail('Existing PVE root backup authorization needs review')
    targets = {
        root_ssh / 'id_rsa': (data['root/id_rsa'], 0o600, root_uid, root_gid),
        root_ssh / 'id_rsa.pub': (data['root/id_rsa.pub'], 0o644, root_uid, root_gid),
        root_ssh / 'config': (data['root/config'], 0o640, root_uid, root_gid),
        root_ssh / 'known_hosts': (None, 0o600, root_uid, root_gid),
        jared_ssh / 'known_hosts': (None, 0o600, jared_uid, jared_gid),
    }
    originals = {}
    for path in targets:
        exists = regular(path, required=False)
        originals[path] = (path.read_bytes(), stat.S_IMODE(path.stat().st_mode),
                           path.stat().st_uid, path.stat().st_gid) if exists else None
    old_auth = auth_path.read_bytes()
    with tempfile.TemporaryDirectory(prefix='pve-ssh-validate-', dir=scratch_dir) as tmp:
        check_key_pair(data['root/id_rsa'], data['root/id_rsa.pub'], data['root/authorized_keys'], Path(tmp))
        check_authorizations(old_auth, Path(tmp))
        merged_auth = combine(old_auth, data['root/authorized_keys'])
        merged_copy = Path(tmp) / 'merged-authorization'
        merged_copy.write_bytes(merged_auth)
        if subprocess.run(['ssh-keygen', '-lf', str(merged_copy)], capture_output=True).returncode:
            fail('Merged PVE root authorization is invalid')
    backup.mkdir(mode=0o700)
    (backup / 'root-authorized-keys').write_bytes(old_auth)
    auth_stat = auth_path.stat()
    manifest = {'etc/pve/priv/authorized_keys': {'file': 'root-authorized-keys',
                'mode': stat.S_IMODE(auth_stat.st_mode), 'uid': auth_stat.st_uid,
                'gid': auth_stat.st_gid},
                'root/.ssh/authorized_keys.backup': {'existed': backup_link_exists}}
    for index, (path, original) in enumerate(originals.items()):
        manifest[str(path.relative_to(root))] = None
        if original:
            name = 'file-' + str(index)
            (backup / name).write_bytes(original[0])
            manifest[str(path.relative_to(root))] = {'file': name, 'mode': original[1],
                                                     'uid': original[2], 'gid': original[3]}
    (backup / 'manifest.json').write_text(json.dumps(manifest, indent=2) + '\n')
    for item in backup.iterdir():
        item.chmod(0o600)
    # Keep the fresh PVE key and all other existing authorization lines.
    targets[root_ssh / 'known_hosts'] = (combine(originals[root_ssh / 'known_hosts'][0]
                                                if originals[root_ssh / 'known_hosts'] else b'',
                                                data['root/known_hosts']), 0o600, root_uid, root_gid)
    targets[jared_ssh / 'known_hosts'] = (combine(originals[jared_ssh / 'known_hosts'][0]
                                                 if originals[jared_ssh / 'known_hosts'] else b'',
                                                 data['jared/known_hosts']), 0o600, jared_uid, jared_gid)
    changed = []
    made_backup_link = False
    auth_touched = False
    try:
        for path, (content, mode, uid, gid) in targets.items():
            changed.append(path)
            replace_local(path, content, mode, uid, gid)
        if not backup_link_exists:
            os.symlink('/etc/pve/priv/authorized_keys', backup_link)
            made_backup_link = True
        # pmxcfs is not a regular filesystem: do not replace or extract its directory.
        auth_touched = True
        write_pve_authorization(auth_path, merged_auth)
        if auth_path.read_bytes() != merged_auth:
            fail('Cannot verify PVE root authorization')
        for path, (content, _, _, _) in targets.items():
            if path.read_bytes() != content:
                fail('Cannot verify SSH file: ' + str(path))
    except Exception:
        try:
            if auth_touched:
                write_pve_authorization(auth_path, old_auth)
            if made_backup_link:
                backup_link.unlink()
            for path in reversed(changed):
                old = originals[path]
                if old is None:
                    path.unlink(missing_ok=True)
                else:
                    replace_local(path, *old)
        except Exception as exc:
            print('SSH rollback incomplete; keep console open and inspect backup:', exc, file=sys.stderr)
        raise


def main():
    if os.geteuid() != 0 or len(sys.argv) != 3:
        fail('Run as root: pve-ssh-recovery BUNDLE NEW-BACKUP-DIRECTORY')
    if (os.environ.get('PVE_SSH_BOOTSTRAP_CONFIRMED') != '1' or
            not sys.stdin.isatty() or not sys.stdout.isatty()):
        fail('Run only from the guarded interactive PVE bootstrap')
    version = subprocess.run(['pveversion'], capture_output=True, text=True)
    if version.returncode or not version.stdout.startswith('pve-manager/9.2.'):
        fail('This SSH recovery requires PVE 9.2')
    inventory = subprocess.run(['pvesh', 'get', '/cluster/resources', '--type', 'vm',
                                '--output-format', 'json'], capture_output=True, text=True)
    if inventory.returncode:
        fail('Cannot verify the PVE guest inventory')
    resources = json.loads(inventory.stdout)
    if not isinstance(resources, list) or resources:
        fail('SSH recovery requires an empty PVE guest inventory')
    account = pwd.getpwnam('jared')
    restore(Path(sys.argv[1]), Path('/'), Path(sys.argv[2]), account.pw_uid, account.pw_gid,
            scratch_dir='/run')
    print('Root SSH identity and selected trust records restored; backup:', sys.argv[2])


if __name__ == '__main__':
    os.umask(0o077)
    try:
        main()
    except (OSError, RuntimeError, KeyError, ValueError) as exc:
        print('STOP:', exc, file=sys.stderr)
        sys.exit(1)
