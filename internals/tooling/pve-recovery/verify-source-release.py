#!/usr/bin/env python3
"""Verify an independently obtained checksum before staging a source archive.

Candidate component only: the operator must first trust this verifier itself.
"""
import hashlib
import io
import os
from pathlib import Path, PurePosixPath
import re
import shutil
import stat
import sys
import tarfile

MAX_ARCHIVE = 32 * 1024 * 1024
MAX_EXPANDED = 100 * 1024 * 1024
REQUIRED = {
    'internals/tooling/pve-recovery/bootstrap.sh',
    'internals/tooling/pve-recovery/restore-ssh.py',
    'internals/tooling/pve-recovery/restore-host.py',
    'internals/tooling/pve-recovery/prepare-bitwarden-inputs.py',
    'internals/tooling/pve-recovery/assemble-host-archive.py',
    'internals/tooling/pve-recovery/assemble-recovery-bundle.py',
    'internals/tooling/pve-recovery/recovery-assets.py',
    'internals/tooling/pve-recovery/setup-zsh.py',
    'guide/PVE-Recovery-Online-and-USB-Methods.md',
    'guide/PVE-and-Rotom-Total-Loss-Recovery.md',
}


def stage(archive_path, expected, parent):
    if not re.fullmatch(r'[0-9a-fA-F]{64}', expected):
        raise RuntimeError('Expected checksum must be a complete SHA-256 value')
    archive_path, parent = Path(archive_path), Path(parent)
    if archive_path.is_symlink() or not archive_path.is_file():
        raise RuntimeError('Archive must be a regular, non-symlink file')
    if parent.is_symlink() or not parent.is_dir():
        raise RuntimeError('Output parent must be an existing non-symlink directory')
    info = parent.stat()
    if info.st_uid != os.geteuid() or stat.S_IMODE(info.st_mode) != 0o700:
        raise RuntimeError('Output parent must be operator-owned and mode 0700')
    with archive_path.open('rb') as stream:
        data = stream.read(MAX_ARCHIVE + 1)
    if not data or len(data) > MAX_ARCHIVE:
        raise RuntimeError('Archive is empty or exceeds the size limit')
    if hashlib.sha256(data).hexdigest() != expected.lower():
        raise RuntimeError('Archive checksum does not match the independently saved value')
    files, seen, root, total = {}, set(), None, 0
    with tarfile.open(fileobj=io.BytesIO(data), mode='r:gz') as archive:
        for member in archive:
            name = member.name.rstrip('/')
            path = PurePosixPath(name)
            if not name or path.is_absolute() or any(p in ('', '.', '..') for p in name.split('/')):
                raise RuntimeError('Archive contains an unsafe path')
            parts = name.split('/')
            if root is None:
                root = parts[0]
            if parts[0] != root or name in seen:
                raise RuntimeError('Archive has multiple roots or duplicate paths')
            seen.add(name)
            if len(parts) == 1:
                if not member.isdir():
                    raise RuntimeError('Archive root is not a directory')
                continue
            rel = '/'.join(parts[1:])
            if member.isdir():
                continue
            if not member.isfile() or member.size < 0:
                raise RuntimeError('Archive contains an unsupported member')
            total += member.size
            if total > MAX_EXPANDED:
                raise RuntimeError('Expanded archive exceeds size limit')
            source = archive.extractfile(member)
            if source is None:
                raise RuntimeError('Cannot read archive member')
            content = source.read(member.size + 1)
            if len(content) != member.size:
                raise RuntimeError('Archive member is truncated')
            files[rel] = (content, bool(member.mode & 0o111))
    if not REQUIRED.issubset(files):
        raise RuntimeError('Source archive lacks required recovery files')
    target = parent / 'rotom-support-source'
    target.mkdir(mode=0o700)
    try:
        for name, (content, executable) in files.items():
            dest = target / name
            dest.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
            fd = os.open(dest, os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW,
                         0o700 if executable else 0o600)
            with os.fdopen(fd, 'wb') as stream:
                stream.write(content)
    except Exception:
        shutil.rmtree(target)
        raise
    return target


def main():
    if len(sys.argv) != 4:
        raise RuntimeError('Usage: verify-source-release.py ARCHIVE EXPECTED-SHA256 PRIVATE-PARENT')
    print('Verified source staged at:', stage(*sys.argv[1:]))
    print('Candidate source only; online retrieval and complete recovery are not yet implemented.')


if __name__ == '__main__':
    os.umask(0o077)
    try:
        main()
    except (OSError, ValueError, RuntimeError, tarfile.TarError) as exc:
        print('STOP:', str(exc), file=sys.stderr)
        sys.exit(1)
