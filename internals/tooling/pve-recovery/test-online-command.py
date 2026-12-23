#!/usr/bin/env python3
"""Exercise the printed command with disposable source and a fake downloader."""
import hashlib
import io
import os
from pathlib import Path
import runpy
import subprocess
import tarfile
import tempfile

m = runpy.run_path(str(Path(__file__).with_name('render-online-command.py')))
render = m['render']
for revision, digest in [('x' * 40, 'a' * 64), ('a' * 40, 'bad')]:
    try: render(revision, digest)
    except ValueError: pass
    else: raise AssertionError('Invalid release identity was accepted')

with tempfile.TemporaryDirectory(prefix='pve-command-test-') as temp:
    root = Path(temp); archive = root / 'fixture.tar.gz'; marker = root / 'ran'
    program = b'import os,pathlib\npathlib.Path(os.environ["PVE_TEST_MARKER"]).write_text("ran")\n'
    with tarfile.open(archive, 'w:gz') as tar:
        name = 'source/internals/tooling/pve-recovery/setup-online-recovery.py'
        item = tarfile.TarInfo(name); item.size = len(program); tar.addfile(item, io.BytesIO(program))
    bin_dir = root / 'bin'; bin_dir.mkdir()
    (bin_dir / 'id').write_text('#!/bin/sh\necho 0\n')
    (bin_dir / 'curl').write_text('''#!/bin/sh
while [ "$#" -gt 0 ]; do
  if [ "$1" = --output ]; then shift; out=$1; fi
  shift
done
cp "$PVE_TEST_ARCHIVE" "$out"
''')
    for f in bin_dir.iterdir(): f.chmod(0o700)
    env = dict(os.environ, PATH=str(bin_dir) + ':' + os.environ['PATH'],
               PVE_TEST_ARCHIVE=str(archive), PVE_TEST_MARKER=str(marker))
    digest = hashlib.sha256(archive.read_bytes()).hexdigest()
    ok = subprocess.run(render('a' * 40, digest), shell=True, env=env, capture_output=True, text=True)
    assert ok.returncode == 0 and marker.read_text() == 'ran', 'verified source did not run'
    marker.unlink()
    bad = subprocess.run(render('a' * 40, '0' * 64), shell=True, env=env, capture_output=True, text=True)
    assert bad.returncode and not marker.exists(), 'unverified source was executed'
print('ONLINE COMMAND SYNTHETIC TEST: PASS')
