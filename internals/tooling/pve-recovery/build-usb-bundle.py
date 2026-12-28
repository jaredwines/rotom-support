#!/usr/bin/env python3
"""Prepare an unencrypted, operator-selected PVE recovery bundle; no secrets enter Git."""
import base64
import hashlib
import importlib.machinery
import io
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import tarfile

HERE = Path(__file__).resolve().parent
recovery_assets = importlib.machinery.SourceFileLoader('pve_recovery_assets', str(HERE / 'recovery-assets.py')).load_module()
PROJECT = 'aa4a508c-7126-44be-bca4-f1a5a386034e'
DOMAIN = 'https://secrets.rotom.casa'
PACKAGE = Path('/var/cache/apt/archives/sudo_1.9.16p2-3+deb13u5_amd64.deb')
PACKAGE_SHA256 = 'fadefd6a81efae46d0fc5ba4299738a7335e53fd19e0c7bff1265b76c04efd50'
RESTIC_PACKAGE = Path('/var/cache/apt/archives/restic_0.18.0-1+b4_amd64.deb')
RESTIC_SHA256 = '4888fb20b272a28b84ac39171b7d7f0d9a58c2aeae51ec28e54684648d66e12c'
HOST_TYPES = ('ecdsa', 'ed25519', 'rsa')
USERS = ('jared', 'fran', 'ai')
# Rotom Personal Recovery stores the current PVE ai authorization under its
# ai account path; use that source for the current bundle.
AUTH_SOURCE_USERS = {'jared': 'jared', 'fran': 'fran', 'ai': 'ai'}
SSH_RECOVERY = {
    'root/id_rsa': ('/ssh/pve/users/root/keys/private', 'id_rsa'),
    'root/id_rsa.pub': ('/ssh/pve/users/root/keys/public', 'id_rsa.pub'),
    'root/config': ('/ssh/pve/users/root/config', 'config'),
    'root/known_hosts': ('/ssh/pve/users/root/known_hosts', 'known_hosts'),
    'root/authorized_keys': ('/ssh/pve/users/root/authorized_keys', 'authorized_keys'),
    'jared/known_hosts': ('/ssh/pve/users/jared/known_hosts', 'known_hosts'),
    'system/ssh_config': ('/ssh/pve/system/config', 'ssh_config'),
    'system/sshd_config': ('/ssh/pve/system/config', 'sshd_config'),
    'proxmox/pve/ssh_known_hosts': ('/ssh/pve/system/proxmox/nodes/pve', 'ssh_known_hosts'),
    'proxmox/proxmox/ssh_known_hosts': ('/ssh/pve/system/proxmox/nodes/proxmox', 'ssh_known_hosts'),
}

def fail(message):
    raise RuntimeError(message)

def fetch(folder):
    command = ['infisical', 'secrets-manager', 'secrets', 'get', '--env', 'prod',
               '--projectId', PROJECT, '--domain', DOMAIN, '--path', folder,
               '--output', 'json', '--silent', '--expand=false']
    result = subprocess.run(command, capture_output=True, text=True, check=False)
    if result.returncode:
        fail('Infisical retrieval failed for ' + folder)
    entries = json.loads(result.stdout)
    if not isinstance(entries, list):
        fail('Unexpected Infisical response for ' + folder)
    out = {}
    for entry in entries:
        name = entry['secretKey']
        if name in out:
            fail('Duplicate Infisical entry in ' + folder)
        out[name] = base64.b64decode(entry['secretValue'], validate=True)
    return out

def put(path, data, mode):
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW, mode)
    with os.fdopen(fd, 'wb') as f:
        f.write(data)
    if path.read_bytes() != data:
        fail('Verification failed for ' + str(path))

def main():
    if len(sys.argv) not in (2, 3, 4):
        fail('Usage: pve-recovery-bundle EXISTING-USB-DIRECTORY [SUDO-DEB [RESTIC-DEB]]')
    parent = Path(sys.argv[1]).resolve(strict=True)
    if not parent.is_dir():
        fail('Destination must be an existing directory')
    source_root = Path(__file__).resolve().parents[3]
    if parent == source_root or source_root in parent.parents:
        fail('Destination must be outside the Rotom Support checkout')
    target = parent / 'pve-recovery'
    if target.exists() or target.is_symlink():
        fail('Destination pve-recovery already exists; preserve it and choose another directory')
    status = subprocess.run(['rs', 'status'], cwd=source_root, capture_output=True, text=True, check=False)
    if status.returncode or 'Working tree: clean' not in status.stdout:
        fail('Rotom Support must be clean before preparing the recovery bundle')
    revision = subprocess.run(['git', 'rev-parse', 'HEAD'], cwd=source_root, capture_output=True, text=True, check=True).stdout.strip()
    archive = subprocess.run(['git', 'archive', '--format=tar', 'HEAD'], cwd=source_root, capture_output=True, check=True).stdout
    with tarfile.open(fileobj=io.BytesIO(archive), mode='r:') as tar:
        names = set(tar.getnames())
        required = {'internals/tooling/pve-recovery/bootstrap.sh', 'internals/tooling/pve-recovery/restore-ssh.py',
                    'internals/tooling/pve-recovery/restore-host.py',
                    'internals/tooling/pve-recovery/setup-zsh.py', 'internals/tooling/pve-recovery/recovery-assets.py',
                    'internals/tooling/pve-recovery/START-HERE.txt',
                    'guide/PVE-Recovery-Online-and-USB-Methods.md', 'guide/PVE-and-Rotom-Total-Loss-Recovery.md'}
        if not required.issubset(names):
            fail('Committed RS revision lacks required bootstrap files')
    bootstrap = (source_root / 'internals/tooling/pve-recovery/bootstrap.sh').read_bytes()
    ssh_helper = (source_root / 'internals/tooling/pve-recovery/restore-ssh.py').read_bytes()
    host_helper = (source_root / 'internals/tooling/pve-recovery/restore-host.py').read_bytes()
    guide = (source_root / 'guide/PVE-Recovery-Online-and-USB-Methods.md').read_bytes()
    package_source = Path(sys.argv[2]) if len(sys.argv) >= 3 else PACKAGE
    package = package_source.read_bytes()
    if hashlib.sha256(package).hexdigest() != PACKAGE_SHA256:
        fail('Cached sudo package does not match the reviewed checksum')
    restic_source = Path(sys.argv[3]) if len(sys.argv) == 4 else RESTIC_PACKAGE
    restic_package = restic_source.read_bytes()
    if hashlib.sha256(restic_package).hexdigest() != RESTIC_SHA256:
        fail('Restic package does not match the reviewed checksum')
    print('Destination:', target, flush=True)
    print('Rotom Support revision:', revision, flush=True)
    subprocess.run(['findmnt', '-T', str(parent), '-o', 'TARGET,SOURCE,FSTYPE'], check=True)
    print('This writes unencrypted PVE host and root SSH private keys to the selected destination.')
    if input('Type COPY after confirming this is the intended USB: ') != 'COPY':
        fail('Cancelled')
    public_assets = {}
    try:
        with tempfile.TemporaryDirectory(prefix='pve-public-assets-', dir='/dev/shm') as temporary:
            for name in recovery_assets.PUBLIC_ASSETS:
                path = Path(temporary) / name
                recovery_assets.download_asset(name, path)
                public_assets[name] = path.read_bytes()
    except (OSError, ValueError) as exc:
        public_assets.clear()
        print('Optional offline Zsh packages omitted:', exc, file=sys.stderr)
    private = fetch('/ssh/pve/system/host-keys/private')
    public = fetch('/ssh/pve/system/host-keys/public')
    auth = {u: fetch('/ssh/pve/users/' + AUTH_SOURCE_USERS[u] + '/authorized_keys') for u in USERS}
    folders = {folder: fetch(folder) for folder in {item[0] for item in SSH_RECOVERY.values()}}
    ssh_recovery = {}
    for destination, (folder, name) in SSH_RECOVERY.items():
        data = folders[folder].get(name)
        if not data:
            fail('Missing PVE SSH recovery input: ' + destination)
        ssh_recovery[destination] = data
    with tempfile.TemporaryDirectory(prefix='pve-key-check-', dir='/dev/shm') as scratch:
        checkdir = Path(scratch)
        for kind in HOST_TYPES:
            name = 'ssh_host_' + kind + '_key'
            if name not in private or name + '.pub' not in public:
                fail('Missing backed-up PVE ' + kind + ' host key pair')
            keyfile = checkdir / name
            put(keyfile, private[name], 0o600)
            result = subprocess.run(['ssh-keygen', '-y', '-f', str(keyfile)], capture_output=True, check=False)
            if result.returncode or result.stdout.split()[:2] != public[name + '.pub'].split()[:2]:
                fail('Invalid or mismatched PVE ' + kind + ' host key pair')
        for user in USERS:
            data = auth[user].get('authorized_keys')
            if not data:
                fail('Missing authorized_keys for ' + user)
            checkfile = checkdir / (user + '-authorized-keys')
            put(checkfile, data, 0o600)
            if subprocess.run(['ssh-keygen', '-lf', str(checkfile)], capture_output=True).returncode:
                fail('Invalid authorized_keys for ' + user)
        root_key = checkdir / 'root-id-rsa'
        put(root_key, ssh_recovery['root/id_rsa'], 0o600)
        derived = subprocess.run(['ssh-keygen', '-y', '-f', str(root_key)], capture_output=True, check=False)
        if derived.returncode or derived.stdout.split()[:2] != ssh_recovery['root/id_rsa.pub'].split()[:2]:
            fail('Invalid or mismatched PVE root SSH key pair')
        root_auth = checkdir / 'root-authorized-keys'
        put(root_auth, ssh_recovery['root/authorized_keys'], 0o600)
        root_public = checkdir / 'root-id-rsa.pub'
        put(root_public, ssh_recovery['root/id_rsa.pub'], 0o600)
        auth_fingerprints = subprocess.run(['ssh-keygen', '-lf', str(root_auth)], capture_output=True)
        public_fingerprint = subprocess.run(['ssh-keygen', '-lf', str(root_public)], capture_output=True)
        if auth_fingerprints.returncode or public_fingerprint.returncode:
            fail('Invalid PVE root authorized_keys')
        fingerprints = [line.split()[1] for line in auth_fingerprints.stdout.splitlines() if len(line.split()) >= 2]
        if public_fingerprint.stdout.split()[1] not in fingerprints:
            fail('PVE root SSH key is not in saved root authorization')
    os.mkdir(target, 0o700)
    for folder in ('keys', 'keys/pve-host', 'keys/authorized', 'packages'):
        os.mkdir(target / folder, 0o700)
    for user in USERS:
        os.mkdir(target / 'keys/authorized' / user, 0o700)
        put(target / 'keys/authorized' / user / 'authorized_keys', auth[user]['authorized_keys'], 0o600)
    for kind in HOST_TYPES:
        name = 'ssh_host_' + kind + '_key'
        put(target / 'keys/pve-host' / name, private[name], 0o600)
        put(target / 'keys/pve-host' / (name + '.pub'), public[name + '.pub'], 0o644)
    for directory in ('ssh-recovery', 'ssh-recovery/root', 'ssh-recovery/jared',
                      'ssh-recovery/system', 'ssh-recovery/proxmox',
                      'ssh-recovery/proxmox/pve', 'ssh-recovery/proxmox/proxmox'):
        os.mkdir(target / directory, 0o700)
    for destination, data in ssh_recovery.items():
        put(target / 'ssh-recovery' / destination, data, 0o600)
    put(target / 'pve-bootstrap', bootstrap, 0o700)
    put(target / 'pve-ssh-recovery', ssh_helper, 0o700)
    put(target / 'pve-host-recovery', host_helper, 0o700)
    put(target / 'pve-zsh-setup', (source_root / 'internals/tooling/pve-recovery/setup-zsh.py').read_bytes(), 0o700)
    put(target / 'recovery-assets.py', (source_root / 'internals/tooling/pve-recovery/recovery-assets.py').read_bytes(), 0o600)
    put(target / 'README.md', guide, 0o600)
    put(target / 'START-HERE.txt', (source_root / 'internals/tooling/pve-recovery/START-HERE.txt').read_bytes(), 0o600)
    put(target / 'rotom-support.tar', archive, 0o600)
    put(target / 'packages' / PACKAGE.name, package, 0o600)
    put(target / 'packages' / RESTIC_PACKAGE.name, restic_package, 0o600)
    for name, data in public_assets.items():
        put(target / 'packages' / name, data, 0o600)
    print('Bundle created and each written file compared:', target)
    print('The bundle is unencrypted. Safely eject the USB and keep it available for recovery.')

if __name__ == '__main__':
    os.umask(0o077)
    try:
        main()
    except (OSError, ValueError, KeyError, RuntimeError, subprocess.SubprocessError) as exc:
        print('STOP:', str(exc), file=sys.stderr)
        sys.exit(1)
