#!/usr/bin/env python3
"""Candidate: assemble an existing bootstrap bundle from independently verified inputs."""
import hashlib
import importlib.machinery
import os
from pathlib import Path
import shutil
import stat
import subprocess
import sys

sys.dont_write_bytecode = True
base = Path(__file__).resolve().parent
host = importlib.machinery.SourceFileLoader('pve_host', str(base / 'restore-host.py')).load_module()
inputs_module = importlib.machinery.SourceFileLoader('pve_inputs', str(base / 'prepare-bitwarden-inputs.py')).load_module()
recovery_assets = importlib.machinery.SourceFileLoader('pve_recovery_assets', str(base / 'recovery-assets.py')).load_module()
ASSETS = {
    'pve-bootstrap': 'pve-bootstrap',
    'pve-ssh-recovery': 'pve-ssh-recovery',
    'pve-host-recovery': 'pve-host-recovery',
    'pve-zsh-setup': 'pve-zsh-setup',
    'recovery-assets.py': 'recovery-assets.py',
    'README.md': 'README.md',
    'rotom-support.tar': 'rotom-support.tar',
    'packages/sudo_1.9.16p2-3+deb13u5_amd64.deb': 'packages/sudo_1.9.16p2-3+deb13u5_amd64.deb',
    'packages/restic_0.18.0-1+b4_amd64.deb': 'packages/restic_0.18.0-1+b4_amd64.deb',
    'pve-host-snapshot/' + host.ARCHIVE: 'pve-host-snapshot/' + host.ARCHIVE,
}
for asset_name in recovery_assets.PUBLIC_ASSETS:
    ASSETS['packages/' + asset_name] = 'packages/' + asset_name
SUDO_SHA256 = 'fadefd6a81efae46d0fc5ba4299738a7335e53fd19e0c7bff1265b76c04efd50'
RESTIC_SHA256 = host.RESTIC_SHA256
PASSWORD = 'pve-host-snapshot/credentials/pve-restic-repository-password'


def read_regular(root, name):
    root = Path(root)
    if root.is_symlink() or not root.is_dir():
        raise RuntimeError('Input root is missing or unsafe')
    path = root / name
    for part in (path, *path.parents):
        if part == root.parent:
            break
        if part.is_symlink():
            raise RuntimeError('Input contains a symbolic link: ' + name)
    if not path.is_file() or path.stat().st_size <= 0 or path.stat().st_size > 64 * 1024 * 1024:
        raise RuntimeError('Required input is missing or invalid: ' + name)
    return path.read_bytes()


def validate_keys(target):
    def run(*args):
        result = subprocess.run(['ssh-keygen', *map(str, args)], capture_output=True, timeout=30)
        if result.returncode:
            raise RuntimeError('SSH input validation failed')
        return result.stdout
    for kind in ('ecdsa', 'ed25519', 'rsa'):
        private = target / ('keys/pve-host/ssh_host_' + kind + '_key')
        public = Path(str(private) + '.pub')
        if run('-y', '-f', private).split()[:2] != public.read_bytes().split()[:2]:
            raise RuntimeError('PVE host key pair mismatch')
    for user in ('jared', 'fran', 'ai'):
        run('-lf', target / 'keys/authorized' / user / 'authorized_keys')
    private = target / 'ssh-recovery/root/id_rsa'
    public = target / 'ssh-recovery/root/id_rsa.pub'
    if run('-y', '-f', private).split()[:2] != public.read_bytes().split()[:2]:
        raise RuntimeError('PVE root key pair mismatch')
    fingerprint = run('-lf', public).split()[1]
    allowed = run('-lf', target / 'ssh-recovery/root/authorized_keys')
    if fingerprint not in [line.split()[1] for line in allowed.splitlines() if len(line.split()) >= 2]:
        raise RuntimeError('PVE root key is not in saved authorization')


def assemble(parent, staged, assets):
    parent, staged, assets = Path(parent), Path(staged), Path(assets)
    if parent.is_symlink() or not parent.is_dir():
        raise RuntimeError('Output parent is missing or unsafe')
    st = parent.stat()
    if st.st_uid != os.geteuid() or stat.S_IMODE(st.st_mode) != 0o700:
        raise RuntimeError('Output parent must be operator-owned and mode 0700')
    if staged.is_symlink() or not staged.is_dir():
        raise RuntimeError('Staged inputs are missing or unsafe')
    staged_info = staged.stat()
    if staged_info.st_uid != os.geteuid() or stat.S_IMODE(staged_info.st_mode) != 0o700:
        raise RuntimeError('Staged inputs must be operator-owned and mode 0700')
    contents = {name: read_regular(staged, name) for name in (*inputs_module.SSH_FILES, PASSWORD)}
    for dest, source in ASSETS.items():
        contents[dest] = read_regular(assets, source)
    for output, source in (('pve-bootstrap', 'bootstrap.sh'), ('pve-ssh-recovery', 'restore-ssh.py'), ('pve-host-recovery', 'restore-host.py')):
        if contents[output] != read_regular(base, source):
            raise RuntimeError('Bootstrap asset differs from local candidate: ' + output)
    for output, source in (('pve-zsh-setup', 'setup-zsh.py'), ('recovery-assets.py', 'recovery-assets.py')):
        if contents[output] != read_regular(base, source):
            raise RuntimeError('Bootstrap asset differs from local candidate: ' + output)
    if hashlib.sha256(contents['packages/sudo_1.9.16p2-3+deb13u5_amd64.deb']).hexdigest() != SUDO_SHA256:
        raise RuntimeError('Sudo package checksum differs')
    if hashlib.sha256(contents['packages/restic_0.18.0-1+b4_amd64.deb']).hexdigest() != RESTIC_SHA256:
        raise RuntimeError('Restic package checksum differs')
    for name in recovery_assets.PUBLIC_ASSETS:
        recovery_assets.verify_bytes(name, contents['packages/' + name])
    host.read_archive(assets / ('pve-host-snapshot/' + host.ARCHIVE))
    target = parent / 'pve-recovery'
    target.mkdir(mode=0o700)
    try:
        for name, data in contents.items():
            path = target / name
            path.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
            mode = 0o700 if name in ('pve-bootstrap', 'pve-ssh-recovery', 'pve-host-recovery', 'pve-zsh-setup') else 0o600
            fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW, mode)
            with os.fdopen(fd, 'wb') as stream:
                stream.write(data)
            if path.read_bytes() != data:
                raise RuntimeError('Bundle write verification failed')
        validate_keys(target)
        host.read_archive(target / ('pve-host-snapshot/' + host.ARCHIVE))
    except Exception:
        shutil.rmtree(target)
        raise
    return target


def main():
    if len(sys.argv) != 4:
        raise RuntimeError('Usage: assemble-recovery-bundle.py PRIVATE-PARENT STAGED-INPUTS VERIFIED-ASSETS')
    target = assemble(*sys.argv[1:])
    print('Candidate bundle assembled and checked:', target)
    print('Review asset provenance and recovery gates before any bootstrap action.')


if __name__ == '__main__':
    os.umask(0o077)
    try:
        main()
    except (OSError, ValueError, RuntimeError, subprocess.SubprocessError) as exc:
        print('STOP:', str(exc), file=sys.stderr)
        sys.exit(1)
