#!/usr/bin/env python3
"""Synthetic tests for Bitwarden recovery-input staging."""
import base64
from pathlib import Path
import runpy
import tempfile

TOOLING = Path(__file__).resolve().parents[1]
module = runpy.run_path(str(TOOLING / 'prepare-bitwarden-inputs.py'), run_name='fixture')
assert module['AUTH_SOURCE_USERS']['ai'] == 'ai'
assert module['SSH_FILES']['keys/authorized/ai/authorized_keys'] == '/ssh/pve/users/ai/authorized_keys/authorized_keys'
assert {path.split('/')[2] for path in module['SSH_FILES'] if path.startswith('keys/authorized/')} == {'ai', 'fran', 'jared'}
items = []
for n, (dest, source) in enumerate(module['SSH_FILES'].items()):
    value = base64.b64encode(('synthetic-' + dest).encode()).decode()
    items.append({'id': str(n), 'type': 2, 'notes': 'Source: Rotom Personal Recovery | prod | ' + source + '\nBase64 value follows:\n' + value})
items.append({'id': 'password', 'type': 1, 'name': module['PASSWORD_NAME'], 'login': {'password': 'synthetic-password'}})
def get(item_id):
    return next(x for x in items if x['id'] == item_id)
result = module['select_inputs'](items, get)
assert len(result) == 20
with tempfile.TemporaryDirectory(prefix='pve-bw-input-test-') as tmp:
    root = Path(tmp)
    target = module['stage_inputs'](root, result)
    assert all((target / path).read_bytes() == value for path, value in result.items())
    try:
        module['stage_inputs'](root, result)
    except FileExistsError:
        pass
    else:
        raise AssertionError('existing inputs must be preserved')
    first = items[0]
    try:
        module['select_inputs'](items + [dict(first, id='duplicate')], get)
    except RuntimeError:
        pass
    else:
        raise AssertionError('duplicate source must stop')
    broken = dict(first, notes=first['notes'].rsplit('\n', 1)[0] + '\n!invalid!')
    try:
        module['note_bytes'](broken, next(iter(module['SSH_FILES'].values())))
    except ValueError:
        pass
    else:
        raise AssertionError('invalid Base64 must stop')
print('BITWARDEN INPUTS SYNTHETIC TESTS: PASS')
