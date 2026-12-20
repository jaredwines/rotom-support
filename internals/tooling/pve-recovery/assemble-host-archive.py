#!/usr/bin/env python3
"""Build the pinned bootstrap host archive from an isolated Restic restore."""
import importlib.machinery
import io
import os
from pathlib import Path
import stat
import sys
import tarfile

sys.dont_write_bytecode = True
host = importlib.machinery.SourceFileLoader('pve_host', str(Path(__file__).with_name('restore-host.py'))).load_module()


def assemble(source, output, expected_digest):
    source = Path(source)
    output = Path(output)
    if source.is_symlink() or not source.is_dir():
        raise RuntimeError('Restore source must be an existing non-symlink directory')
    parent = output.parent
    if parent.is_symlink() or not parent.is_dir():
        raise RuntimeError('Output parent must be an existing non-symlink directory')
    info = parent.stat()
    if info.st_uid != os.geteuid() or stat.S_IMODE(info.st_mode) != 0o700:
        raise RuntimeError('Output parent must be owned by the operator and mode 0700')
    contents = {}
    for name, mode in host.FILES.items():
        p = source / name
        for component in (p, *p.parents):
            if component == source.parent:
                break
            if component.is_symlink():
                raise RuntimeError('Restore source contains a symlink: ' + name)
        if not p.is_file() or stat.S_IMODE(p.stat().st_mode) != mode:
            raise RuntimeError('Restored file or mode differs: ' + name)
        if p.stat().st_size <= 0 or p.stat().st_size > 4 * 1024 * 1024:
            raise RuntimeError('Restored file size differs: ' + name)
        contents[name] = p.read_bytes()
    if host.host_files_digest(contents) != expected_digest:
        raise RuntimeError('Restored files do not match the pinned host data')
    fd = os.open(output, os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW, 0o600)
    try:
        with os.fdopen(fd, 'wb') as stream:
            with tarfile.open(fileobj=stream, mode='w') as archive:
                for name in sorted(contents):
                    data = contents[name]
                    info = tarfile.TarInfo(host.PREFIX + name)
                    info.mode = host.FILES[name]
                    info.size = len(data)
                    archive.addfile(info, io.BytesIO(data))
            stream.flush()
            os.fsync(stream.fileno())
        host.read_archive(output, expected_digest)
    except Exception:
        output.unlink(missing_ok=True)
        raise


def main():
    if len(sys.argv) != 3:
        raise RuntimeError('Usage: assemble-host-archive.py ISOLATED-FILES-DIRECTORY NEW-ARCHIVE')
    assemble(sys.argv[1], sys.argv[2], host.HOST_FILES_SHA256)
    print('Pinned host archive assembled and verified.')


if __name__ == '__main__':
    os.umask(0o077)
    try:
        main()
    except (OSError, RuntimeError, tarfile.TarError) as exc:
        print('STOP:', str(exc), file=sys.stderr)
        sys.exit(1)
