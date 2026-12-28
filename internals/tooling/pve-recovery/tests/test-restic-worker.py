#!/usr/bin/env python3
"""Test PVE rollback-tree validation, staging, and isolated Restic recovery."""
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import tempfile

TOOLING = Path(__file__).resolve().parents[1]
WORKER = TOOLING / 'pve-restic-backup.sh'
text = WORKER.read_text(encoding='utf-8')


def function(name):
    match = re.search(rf'(?ms)^{name}\(\) \{{\n.*?^\}}\n', text)
    assert match, f'missing worker function: {name}'
    return match.group(0)


validate = function('validate_rollback_tree')
stage = function('stage_rollback_tree')
uid = str(os.getuid())
gid = str(os.getgid())


def shell(code, *args):
    return subprocess.run(
        ['bash', '-c', code, 'test-restic-worker', *map(str, args)],
        text=True, capture_output=True,
    )


with tempfile.TemporaryDirectory(prefix='pve-restic-worker-test-') as temporary:
    root = Path(temporary)
    source = root / 'rollback'
    task = source / '2026-12-27-synthetic'
    copied_root = root / 'stage' / 'files' / 'home' / 'ai'
    (task / 'before' / 'etc').mkdir(parents=True, mode=0o700)
    source.chmod(0o700)
    task.chmod(0o700)
    (task / 'before').chmod(0o700)
    (task / 'before' / 'etc').chmod(0o700)
    (task / 'manifest.txt').write_text('synthetic rollback manifest\n', encoding='utf-8')
    (task / 'before' / 'etc' / 'example.conf').write_text('synthetic=value\n', encoding='utf-8')
    (task / 'manifest.txt').chmod(0o600)
    (task / 'before' / 'etc' / 'example.conf').chmod(0o600)

    result = shell(validate + 'validate_rollback_tree "$1" "$2" "$3"\n', source, uid, gid)
    assert result.returncode == 0, result.stderr

    result = shell(stage + 'stage_rollback_tree "$1" "$2" "$3" "$4"\n', source, copied_root, uid, gid)
    assert result.returncode == 0, result.stderr
    staged = copied_root / 'rollback'
    assert (staged / '2026-12-27-synthetic' / 'before' / 'etc' / 'example.conf').read_text() == 'synthetic=value\n'
    result = shell(validate + 'validate_rollback_tree "$1" "$2" "$3"\n', staged, uid, gid)
    assert result.returncode == 0, result.stderr

    link = task / 'unsafe-link'
    link.symlink_to(task / 'manifest.txt')
    result = shell(validate + 'validate_rollback_tree "$1" "$2" "$3"\n', source, uid, gid)
    assert result.returncode != 0, 'symbolic links must stop staging'
    link.unlink()

    (task / 'manifest.txt').chmod(0o644)
    result = shell(validate + 'validate_rollback_tree "$1" "$2" "$3"\n', source, uid, gid)
    assert result.returncode != 0, 'unexpected file modes must stop staging'
    (task / 'manifest.txt').chmod(0o600)

    restic = shutil.which('restic')
    if not restic:
        raise RuntimeError('Test requires restic')
    repository = root / 'repository'
    password = root / 'restic-password'
    password.write_text('synthetic-test-password\n', encoding='ascii')
    password.chmod(0o600)
    env = dict(os.environ, RESTIC_PASSWORD_FILE=str(password))
    subprocess.run([restic, '-r', str(repository), 'init'], env=env, check=True, capture_output=True)
    snapshot_root = root / 'var' / 'backups' / 'pve-restic-recovery'
    snapshot_root.mkdir(parents=True)
    staged_rollback = snapshot_root / 'files' / 'home' / 'ai'
    result = shell(stage + 'stage_rollback_tree "$1" "$2" "$3" "$4"\n', source, staged_rollback, uid, gid)
    assert result.returncode == 0, result.stderr
    subprocess.run([restic, '-r', str(repository), 'backup', '--host', 'pve', str(snapshot_root)], env=env, check=True, capture_output=True)
    snapshots = json.loads(subprocess.run([restic, '-r', str(repository), 'snapshots', '--json'], env=env, check=True, capture_output=True, text=True).stdout)
    restored = root / 'restored'
    subprocess.run([restic, '-r', str(repository), 'restore', snapshots[0]['id'], '--target', str(restored)], env=env, check=True, capture_output=True)
    matches = list(restored.rglob('2026-12-27-synthetic/manifest.txt'))
    assert len(matches) == 1, 'Restic restore must recover the rollback bundle manifest'
    assert matches[0].read_text() == 'synthetic rollback manifest\n'

assert 'ROLLBACK_SOURCE="/home/ai/rollback"' in text
assert 'stage_rollback_tree "$ROLLBACK_SOURCE" "$STAGE/files/home/ai" root root' in text
assert 'validate_rollback_tree "$STAGE/files/home/ai/rollback" "$AI_UID" "$AI_GID"' in text
assert 'files/home/ai/rollback' in text
print('PVE RESTIC ROLLBACK WORKER TEST: PASS')
