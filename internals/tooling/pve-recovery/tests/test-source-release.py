#!/usr/bin/env python3
"""Synthetic tests for independently verified source staging."""
import hashlib
import io
import os
from pathlib import Path
import runpy
import tarfile
import tempfile

TOOLING = Path(__file__).resolve().parents[1]
m = runpy.run_path(str(TOOLING / 'verify-source-release.py'))
stage, required = m['stage'], m['REQUIRED']


def make_archive(path, extra=()):
    with tarfile.open(path, 'w:gz') as tar:
        root = tarfile.TarInfo('release'); root.type = tarfile.DIRTYPE
        tar.addfile(root)
        for name in sorted(required):
            data = ('synthetic ' + name).encode()
            member = tarfile.TarInfo('release/' + name); member.size = len(data)
            tar.addfile(member, io.BytesIO(data))
        for member, data in extra:
            tar.addfile(member, io.BytesIO(data) if data is not None else None)


def checksum(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def rejects(fn):
    try: fn()
    except (RuntimeError, FileExistsError): return
    raise AssertionError('Unsafe input was accepted')


with tempfile.TemporaryDirectory(prefix='source-release-test-') as temp:
    root = Path(temp); root.chmod(0o700)
    archive = root / 'source.tar.gz'; make_archive(archive)
    rejects(lambda: stage(archive, '0' * 64, root))
    assert not (root / 'rotom-support-source').exists()
    target = stage(archive, checksum(archive), root)
    assert (target / sorted(required)[0]).is_file()
    rejects(lambda: stage(archive, checksum(archive), root))
    second = root / 'second'; second.mkdir(mode=0o700)
    link = tarfile.TarInfo('release/bad-link'); link.type = tarfile.SYMTYPE; link.linkname = '../../outside'
    make_archive(archive, [(link, None)])
    rejects(lambda: stage(archive, checksum(archive), second))
    traversal = tarfile.TarInfo('release/../escape'); traversal.size = 1
    make_archive(archive, [(traversal, b'x')])
    rejects(lambda: stage(archive, checksum(archive), second))
    duplicate = tarfile.TarInfo('release/' + sorted(required)[0]); duplicate.size = 1
    make_archive(archive, [(duplicate, b'x')])
    rejects(lambda: stage(archive, checksum(archive), second))
    assert not (second / 'rotom-support-source').exists()
print('SOURCE RELEASE VERIFICATION TESTS: PASS')
