#!/usr/bin/env python3
"""Isolated safety tests for the candidate PVE host-file staging helper."""
from pathlib import Path
import io
import os
import runpy
import tarfile
import tempfile
from types import SimpleNamespace
from unittest.mock import patch

SOURCE = Path(__file__).resolve().parents[4]
module = runpy.run_path(str(SOURCE / 'internals/tooling/pve-recovery/restore-host.py'), run_name='fixture')
files = module['FILES']
read_archive = module['read_archive']
stage_files = module['stage_files']

with tempfile.TemporaryDirectory(prefix='pve-host-recovery-test-') as name:
    root = Path(name)
    archive = root / 'host.tar'
    with tarfile.open(archive, 'w') as tar:
        for path, mode in files.items():
            payload = ('synthetic ' + path + '\n').encode()
            info = tarfile.TarInfo('pve-restic-recovery/files/' + path)
            info.mode = mode
            info.size = len(payload)
            tar.addfile(info, io.BytesIO(payload))
        # Even a malicious unrelated path is not extracted or installed.
        info = tarfile.TarInfo('pve-restic-recovery/files/../../escape')
        info.size = 6
        tar.addfile(info, io.BytesIO(b'escape'))
    contents = {path: ('synthetic ' + path + '\n').encode() for path in files}
    digest = module['host_files_digest'](contents)
    data = read_archive(archive, digest)
    assert set(data) == set(files) and not (root / 'escape').exists()
    try:
        read_archive(archive, '0' * 64)
    except RuntimeError as exc:
        assert 'do not match' in str(exc)
    else:
        raise AssertionError('mismatched archive checksum must stop')

    host = root / 'host'
    for path in files:
        (host / path).parent.mkdir(parents=True, exist_ok=True)
    assert stage_files(host, data, os.getuid(), os.getgid()) == len(files)
    assert stage_files(host, data, os.getuid(), os.getgid()) == 0
    assert all((host / path).read_bytes() == value for path, value in data.items())
    print('PASS: selected files stage and repeat without overwriting')

    # Assemble the archive from an isolated restored tree and enforce its pin.
    assembler = runpy.run_path(str(SOURCE / 'internals/tooling/pve-recovery/assemble-host-archive.py'), run_name='fixture')
    isolated = root / 'isolated'
    for path, mode in files.items():
        f = isolated / path
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_bytes(contents[path])
        f.chmod(mode)
    assembled = root / 'assembled.tar'
    assembler['assemble'](isolated, assembled, digest)
    assert read_archive(assembled, digest) == contents
    try:
        assembler['assemble'](isolated, assembled, digest)
    except FileExistsError:
        pass
    else:
        raise AssertionError('existing archive must not be overwritten')
    changed = isolated / next(iter(files))
    changed.write_bytes(b'different')
    try:
        assembler['assemble'](isolated, root / 'bad.tar', digest)
    except RuntimeError:
        pass
    else:
        raise AssertionError('modified restored files must not be packaged')
    assert not (root / 'bad.tar').exists()
    changed.write_bytes(contents[next(iter(files))])
    bad_link = isolated / next(iter(files))
    bad_link.unlink()
    bad_link.symlink_to(root / 'elsewhere')
    try:
        assembler['assemble'](isolated, root / 'symlink.tar', digest)
    except RuntimeError:
        pass
    else:
        raise AssertionError('symlinked restore file must stop')
    assert not (root / 'symlink.tar').exists()
    print('PASS: isolated archive assembly checks the pin, symlinks and existing output')

    conflict = root / 'conflict'
    for path in files:
        (conflict / path).parent.mkdir(parents=True, exist_ok=True)
    first = next(iter(files))
    (conflict / first).write_bytes(b'preserve this existing content')
    try:
        stage_files(conflict, data, os.getuid(), os.getgid())
    except RuntimeError as exc:
        assert 'differs' in str(exc)
    else:
        raise AssertionError('conflicting file must stop')
    assert (conflict / first).read_bytes() == b'preserve this existing content'
    assert sum((conflict / path).exists() for path in files) == 1
    print('PASS: conflict stops before changing any target')

    bad = root / 'duplicate.tar'
    with tarfile.open(bad, 'w') as tar:
        for path, mode in files.items():
            info = tarfile.TarInfo('pve-restic-recovery/files/' + path)
            info.mode, info.size = mode, 1
            tar.addfile(info, io.BytesIO(b'x'))
        info = tarfile.TarInfo('pve-restic-recovery/files/' + first)
        info.mode, info.size = files[first], 1
        tar.addfile(info, io.BytesIO(b'y'))
    try:
        read_archive(bad, digest)
    except RuntimeError as exc:
        assert 'duplicate' in str(exc)
    else:
        raise AssertionError('duplicate archive member must stop')
    print('PASS: modified and duplicate archive members are rejected')

    fstab_update = module['fstab_update']
    fstab = '# original\nUUID=synthetic / ext4 defaults 0 1\n'
    updated = fstab_update(fstab)
    assert updated.startswith(fstab) and fstab_update(updated) == updated
    try:
        fstab_update(fstab + 'other:/bad /mnt/nas-pve-restic-backup nfs defaults 0 0\n')
    except RuntimeError as exc:
        assert 'differs' in str(exc)
    else:
        raise AssertionError('conflicting mount must stop')
    print('PASS: Restic mount entry is idempotent and conflicting sources stop')

    matches = module['job_matches']
    job = {'enabled': 0, 'schedule': '05:00', 'storage': 'nas-rotom-vm-backup',
           'vmid': '100', 'mode': 'snapshot', 'compress': 'zstd', 'node': 'pve',
           'repeat-missed': 0,
           'notes-template': 'Scheduled Rotom VM backup - {{guestname}} VM {{vmid}} on {{node}}',
           'prune-backups': {'keep-weekly': '4', 'keep-daily': '7', 'keep-monthly': '6'}}
    assert matches(job, 0)
    assert not matches(job, 1)
    job['prune-backups']['keep-daily'] = '1'
    assert not matches(job, 0)
    print('PASS: backup verification rejects a different enabled state or retention')

    governor = module['governor_supported']
    cpu = root / 'cpu'
    cpu.mkdir()
    assert governor(cpu) is False
    (cpu / 'policy0').mkdir()
    (cpu / 'policy0/scaling_available_governors').write_text('performance powersave\n')
    assert governor(cpu) is True
    (cpu / 'policy0/scaling_available_governors').write_text('performance\n')
    try:
        governor(cpu)
    except RuntimeError as exc:
        assert 'capabilities differ' in str(exc)
    else:
        raise AssertionError('unsupported CPU governor must stop')
    print('PASS: missing CPU policies defer; incompatible governor stops')

    activate = module['activate_jobs']
    scope = activate.__globals__
    calls = []
    pristine = {'enabled': 0, 'schedule': '05:00', 'storage': 'nas-rotom-vm-backup',
                'vmid': '100', 'mode': 'snapshot', 'compress': 'zstd', 'node': 'pve',
                'repeat-missed': 0,
                'notes-template': 'Scheduled Rotom VM backup - {{guestname}} VM {{vmid}} on {{node}}',
                'prune-backups': {'keep-daily': '7', 'keep-monthly': '6', 'keep-weekly': '4'}}
    def fake_checked(args, **kwargs):
        calls.append(args)
        if args[:2] == ['hostname', '-s']: return 'pve\n'
        if args[:3] == ['qm', 'status', '100']: return 'status: running\n'
        if args[:3] == ['qm', 'config', '100']:
            return 'onboot: 1\nnet0: virtio=BC:24:11:97:10:47,bridge=vmbr0\n'
        if args[0] == 'findmnt':
            return '192.168.1.70:/Rotom_VM_Backup vers=4.1,clientaddr=192.168.1.68\n'
        if args[:3] == ['pvesh', 'get', '/cluster/backup']: return '[]'
        if args[:3] == ['pvesh', 'get', '/cluster/backup/rotom-vm-daily']:
            result = pristine.copy()
            result['enabled'] = int(any(x[:3] == ['pvesh', 'set', '/cluster/backup/rotom-vm-daily'] for x in calls))
            import json
            return json.dumps(result)
        return ''
    with patch.dict(scope, {'checked': fake_checked, 'governor_supported': lambda: True}):
        module['start_services']()
    assert ['systemctl', 'enable', '--now', 'pve-backup-status-api.service'] in calls
    assert not any(call[-1].endswith('.timer') or call[0] == 'pvesh' for call in calls)
    calls.clear()

    synthetic_backup = root / 'host-backup'
    synthetic_backup.mkdir()
    with patch.dict(scope, {'checked': fake_checked, 'prepare_restic': lambda b: None,
                            'governor_supported': lambda: True}), \
         patch.object(scope['subprocess'], 'run', return_value=SimpleNamespace(returncode=1)), \
         patch.object(scope['tempfile'], 'mkdtemp', return_value=str(synthetic_backup)):
        activate(root)
    created = next(x for x in calls if x[:3] == ['pvesh', 'create', '/cluster/backup'])
    assert created[created.index('--enabled') + 1] == '0'
    assert any(x[:3] == ['pvesh', 'set', '/cluster/backup/rotom-vm-daily'] for x in calls)
    assert ['systemctl', 'enable', '--now', 'pve-restic-backup.timer'] in calls
    assert ['systemctl', 'enable', '--now', 'pve-weekly-maintenance.timer'] in calls
    assert not any(x[:2] == ['restic', 'backup'] for x in calls)
    print('PASS: synthetic activation creates a disabled job before enabling schedules')

    calls.clear()
    def existing_job_checked(args, **kwargs):
        if args[:3] == ['pvesh', 'get', '/cluster/backup']:
            return '[{"id":"existing"}]'
        return fake_checked(args, **kwargs)
    attempted = []
    with patch.dict(scope, {'checked': existing_job_checked,
                            'prepare_restic': lambda b: attempted.append('package')}):
        try:
            activate(root)
        except RuntimeError as exc:
            assert 'Existing PVE backup jobs' in str(exc)
        else:
            raise AssertionError('existing backup job must stop activation')
    assert not attempted
    assert not any(x[:2] in (['pvesh', 'create'], ['pvesh', 'set'], ['systemctl', 'enable']) for x in calls)
    print('PASS: an existing backup job stops before installation or activation')

print('PVE HOST RECOVERY STAGING TESTS: PASS')
