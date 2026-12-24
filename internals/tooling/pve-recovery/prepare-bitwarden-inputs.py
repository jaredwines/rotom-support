#!/usr/bin/env python3
"""Candidate: stage selected Bitwarden recovery inputs; does not run recovery."""
import base64
import json
import os
from pathlib import Path
import shutil
import stat
import subprocess
import sys

# The live PVE login is ai. Its authorized_keys bytes were preserved during
# rename; the personal recovery-vault path remains codex until it is migrated.
AUTH_SOURCE_USERS = {'jared': 'jared', 'fran': 'fran', 'ai': 'codex'}
SSH_FILES = {
    **{'keys/pve-host/ssh_host_' + t + '_key' + suffix:
       '/ssh/pve/system/host-keys/' + branch + '/ssh_host_' + t + '_key' + suffix
       for t in ('ecdsa', 'ed25519', 'rsa')
       for branch, suffix in (('private', ''), ('public', '.pub'))},
    **{'keys/authorized/' + u + '/authorized_keys':
       '/ssh/pve/users/' + AUTH_SOURCE_USERS[u] + '/authorized_keys/authorized_keys'
       for u in ('jared', 'fran', 'ai')},
    'ssh-recovery/root/id_rsa': '/ssh/pve/users/root/keys/private/id_rsa',
    'ssh-recovery/root/id_rsa.pub': '/ssh/pve/users/root/keys/public/id_rsa.pub',
    'ssh-recovery/root/config': '/ssh/pve/users/root/config/config',
    'ssh-recovery/root/known_hosts': '/ssh/pve/users/root/known_hosts/known_hosts',
    'ssh-recovery/root/authorized_keys': '/ssh/pve/users/root/authorized_keys/authorized_keys',
    'ssh-recovery/jared/known_hosts': '/ssh/pve/users/jared/known_hosts/known_hosts',
    'ssh-recovery/system/ssh_config': '/ssh/pve/system/config/ssh_config',
    'ssh-recovery/system/sshd_config': '/ssh/pve/system/config/sshd_config',
    'ssh-recovery/proxmox/pve/ssh_known_hosts': '/ssh/pve/system/proxmox/nodes/pve/ssh_known_hosts',
    'ssh-recovery/proxmox/proxmox/ssh_known_hosts': '/ssh/pve/system/proxmox/nodes/proxmox/ssh_known_hosts',
}
PASSWORD_NAME = 'Restic repository password — Rotom and PVE'


def note_bytes(item, source):
    if item.get('type') != 2:
        raise RuntimeError('Recovery item is not a Secure Note')
    lines = (item.get('notes') or '').splitlines()
    expected = 'Source: Rotom Personal Recovery | prod | ' + source
    if lines.count(expected) != 1 or lines.count('Base64 value follows:') != 1:
        raise RuntimeError('Recovery item source or format differs')
    index = lines.index('Base64 value follows:')
    data = base64.b64decode(''.join(lines[index + 1:]), validate=True)
    if not data or len(data) > 4 * 1024 * 1024:
        raise RuntimeError('Recovery input has invalid size')
    return data


def select_inputs(items, get_item):
    result = {}
    for dest, source in SSH_FILES.items():
        marker = 'Source: Rotom Personal Recovery | prod | ' + source
        matches = [x for x in items if marker in (x.get('notes') or '').splitlines()]
        if len(matches) != 1 or not matches[0].get('id'):
            raise RuntimeError('Missing or ambiguous recovery item for ' + dest)
        item = get_item(matches[0]['id'])
        if item.get('id') != matches[0]['id']:
            raise RuntimeError('Recovery item ID mismatch')
        result[dest] = note_bytes(item, source)
    passwords = [x for x in items if x.get('name') == PASSWORD_NAME and x.get('type') == 1]
    if len(passwords) != 1 or not passwords[0].get('id'):
        raise RuntimeError('Restic password item missing or ambiguous')
    item = get_item(passwords[0]['id'])
    password = (item.get('login') or {}).get('password')
    if item.get('id') != passwords[0]['id'] or item.get('type') != 1 or item.get('name') != PASSWORD_NAME or not isinstance(password, str) or not password or '\n' in password or '\r' in password:
        raise RuntimeError('Restic password item differs or is invalid')
    result['pve-host-snapshot/credentials/pve-restic-repository-password'] = password.encode() + b'\n'
    return result


def stage_inputs(parent, result):
    parent = Path(parent)
    if parent.is_symlink() or not parent.is_dir():
        raise RuntimeError('Parent must be an existing non-symlink directory')
    st = parent.stat()
    if st.st_uid != os.geteuid() or stat.S_IMODE(st.st_mode) != 0o700:
        raise RuntimeError('Parent must be owned by the operator and mode 0700')
    target = parent / 'pve-bitwarden-inputs'
    target.mkdir(mode=0o700)  # refuses an existing directory
    try:
        for name, data in result.items():
            path = target / name
            path.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
            fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW, 0o600)
            with os.fdopen(fd, 'wb') as f:
                f.write(data)
            if path.read_bytes() != data:
                raise RuntimeError('Input staging verification failed')
    except Exception:
        shutil.rmtree(target)
        raise
    return target


def main():
    if len(sys.argv) != 2 or not os.environ.get('BW_SESSION'):
        raise RuntimeError('Usage: with a privately unlocked BW_SESSION, prepare-bitwarden-inputs.py PRIVATE-PARENT')
    def bw(*args):
        p = subprocess.run(['bw', *args], capture_output=True, text=True, timeout=60)
        if p.returncode:
            raise RuntimeError('Bitwarden command failed; check session and access')
        return json.loads(p.stdout)
    items = bw('list', 'items')
    result = select_inputs(items, lambda item_id: bw('get', 'item', item_id))
    target = stage_inputs(sys.argv[1], result)
    print('Selected inputs staged in:', target)
    print('Candidate only: scripts, packages, host archive and bootstrap validation are still required.')


if __name__ == '__main__':
    os.umask(0o077)
    try:
        main()
    except (OSError, ValueError, RuntimeError, subprocess.SubprocessError) as exc:
        print('STOP:', str(exc), file=sys.stderr)
        sys.exit(1)
