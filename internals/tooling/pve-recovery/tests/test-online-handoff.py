#!/usr/bin/env python3
"""Synthetic process handoff checks; never invokes the recovery bootstrap."""
import os
from pathlib import Path
import runpy
import subprocess
import sys
import tempfile
from unittest.mock import patch

TOOLING = Path(__file__).resolve().parents[1]
module = runpy.run_path(str(TOOLING / 'prepare-online-bundle.py'), run_name='fixture')
offer = module['offer_bootstrap']
if len(sys.argv) == 4 and sys.argv[1] == '--dispatch':
    offer.__globals__['HERE'] = Path(sys.argv[3])
    offer(Path(sys.argv[2]), lambda _: 'RUN-BOOTSTRAP')
    raise AssertionError('exec must replace the Python process')

with tempfile.TemporaryDirectory(prefix='pve-handoff-test-') as temp:
    root = Path(temp); source = root / 'source'; source.mkdir(); target = root / 'bundle'; target.mkdir()
    # This fixture executable only records its argument and checks its environment.
    script = b'''#!/bin/sh\nif env | grep -Eq '^(BW_|BITWARDENCLI_|RESTIC_)'; then exit 9; fi\nprintf '%s\\n' "$1" > "$HANDOFF_MARKER"\n'''
    (source / 'bootstrap.sh').write_bytes(script)
    executable = target / 'pve-bootstrap'; executable.write_bytes(script); executable.chmod(0o700)
    offer.__globals__['HERE'] = source
    with patch.object(os, 'execve') as execute:
        offer(target, lambda _: 'no')
        execute.assert_not_called()
    env = dict(os.environ, HANDOFF_MARKER=str(root / 'marker'), BW_SESSION='synthetic-session', RESTIC_PASSWORD='synthetic', BITWARDENCLI_APPDATA_DIR='synthetic')
    proc = subprocess.run([sys.executable, __file__, '--dispatch', str(target), str(source)], env=env, capture_output=True, text=True, timeout=30)
    if proc.returncode: raise AssertionError('Synthetic handoff did not complete')
    assert (root / 'marker').read_text().strip() == str(target)
    executable.write_bytes(b'changed')
    try: offer(target, lambda _: 'RUN-BOOTSTRAP')
    except RuntimeError: pass
    else: raise AssertionError('Changed bootstrap must not run')
print('ONLINE HANDOFF SYNTHETIC TEST: PASS')
