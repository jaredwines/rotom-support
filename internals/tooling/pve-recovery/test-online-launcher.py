#!/usr/bin/env python3
"""Test the pinned launcher against disposable source archives and commands."""
import hashlib
import io
import os
from pathlib import Path
import subprocess
import tarfile
import tempfile

launcher_source = Path(__file__).with_name('online-recovery-launcher.sh').read_text()

with tempfile.TemporaryDirectory(prefix='pve-launcher-test-') as temp:
    root = Path(temp)
    archive = root / 'fixture.tar.gz'
    marker = root / 'ran'
    workspace = root / 'tmp'
    workspace.mkdir()
    program = (b'import os,pathlib,sys\n'
               b'assert len(sys.argv) == 3\n'
               b'pathlib.Path(os.environ["PVE_TEST_MARKER"]).write_text("ran")\n')
    with tarfile.open(archive, 'w:gz') as tar:
        name = 'source/internals/tooling/pve-recovery/setup-online-recovery.py'
        item = tarfile.TarInfo(name)
        item.size = len(program)
        tar.addfile(item, io.BytesIO(program))

    bin_dir = root / 'bin'
    bin_dir.mkdir()
    (bin_dir / 'id').write_text('#!/bin/sh\necho 0\n')
    (bin_dir / 'curl').write_text('''#!/bin/sh
while [ "$#" -gt 0 ]; do
  if [ "$1" = --output ]; then shift; out=$1; fi
  shift
done
if [ "${PVE_TEST_CORRUPT:-0}" = 1 ]; then
  printf broken > "$out"
else
  cp "$PVE_TEST_ARCHIVE" "$out"
fi
''')
    for command in bin_dir.iterdir():
        command.chmod(0o700)

    digest = hashlib.sha256(archive.read_bytes()).hexdigest()
    fixture = (launcher_source
               .replace('dba75e65f3956fcc8939f0da18ee28290cae746e', 'a' * 40)
               .replace('ac4950ac5d62a6c7b3e3a0f60d16793720b5b31698822ad45538b891f5ea7d45', digest)
               .replace('https://github.com/jaredwines/rotom-support/archive/', 'https://fixture.invalid/archive/'))
    script = root / 'launcher.sh'
    script.write_text(fixture)
    env = dict(os.environ, PATH=str(bin_dir) + ':' + os.environ['PATH'],
               TMPDIR=str(workspace), PVE_TEST_ARCHIVE=str(archive),
               PVE_TEST_MARKER=str(marker))

    good = subprocess.run(['bash', str(script)], env=env, capture_output=True, text=True)
    assert good.returncode == 0 and marker.read_text() == 'ran', 'verified archive did not reach setup'
    assert not list(workspace.iterdir()), 'successful launcher left its workspace behind'

    marker.unlink()
    bad = subprocess.run(['bash', str(script)], env={**env, 'PVE_TEST_CORRUPT': '1'},
                         capture_output=True, text=True)
    assert bad.returncode and not marker.exists(), 'corrupt archive reached setup'
    assert not list(workspace.iterdir()), 'rejected archive left its workspace behind'

print('ONLINE LAUNCHER SYNTHETIC TEST: PASS')
