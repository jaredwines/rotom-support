#!/usr/bin/env python3
"""Exercise combined candidate flow using synthetic vault, downloads and Restic."""
import base64
import hashlib
import json
import os
from pathlib import Path
import runpy
import shutil
import subprocess
import tempfile

TOOLING = Path(__file__).resolve().parents[1]
m = runpy.run_path(str(TOOLING / 'prepare-online-bundle.py'), run_name='fixture')
prepare = m['prepare']; scope = prepare.__globals__
host = scope['host']; bundle = scope['bundle']; inputs = scope['inputs']
public_assets = scope['recovery_assets']
bundle.recovery_assets.PUBLIC_ASSETS = public_assets.PUBLIC_ASSETS
public_fixture = {}
for asset_name, metadata in public_assets.PUBLIC_ASSETS.items():
    data = ('synthetic public asset ' + asset_name).encode()
    metadata['sha256'] = hashlib.sha256(data).hexdigest()
    public_fixture[asset_name] = data
public_assets.download_asset = lambda asset_name, path: path.write_bytes(public_fixture[asset_name])
with tempfile.TemporaryDirectory(prefix='pve-online-test-') as temp:
    root = Path(temp); nas = root / 'nas'; nas.mkdir()
    repo = nas / 'pve-restic-backup'; repo.mkdir()
    parent = root / 'out'; parent.mkdir(mode=0o700)
    real_command = scope['run_checked']
    mount = {'target': str(nas), 'source': host.RESTIC_SOURCE, 'fstype': 'nfs4', 'options': 'ro,vers=4.1'}
    scope['run_checked'] = lambda *args, **kwargs: json.dumps({'filesystems': [mount]})
    scope['check_mount'](nas)
    mount['options'] = 'rw,vers=4.1'
    try: scope['check_mount'](nas)
    except RuntimeError: pass
    else: raise AssertionError('Writable NAS mount must stop preparation')
    mount['options'] = 'ro,vers=4.1'; mount['source'] = 'unexpected:/share'
    try: scope['check_mount'](nas)
    except RuntimeError: pass
    else: raise AssertionError('Unexpected NAS export must stop preparation')
    mount['source'] = host.RESTIC_SOURCE
    mount['options'] = 'ro,vers=4.1'
    scope['run_checked'] = lambda command, _base=real_command, **kwargs: (json.dumps({'filesystems': [mount]}) if command[0] == 'findmnt' else _base(command, **kwargs))
    keys = {}
    for kind in ('ecdsa', 'ed25519', 'rsa'):
        key = root / ('key-' + kind)
        subprocess.run(['ssh-keygen', '-q', '-t', kind, '-N', '', '-f', str(key)], check=True, capture_output=True)
        keys[kind] = (key.read_bytes(), Path(str(key) + '.pub').read_bytes())
    items = []
    for i, (dest, source) in enumerate(inputs.SSH_FILES.items()):
        value = b'synthetic config\n'
        for kind in keys:
            prefix = 'keys/pve-host/ssh_host_' + kind + '_key'
            if dest == prefix: value = keys[kind][0]
            if dest == prefix + '.pub': value = keys[kind][1]
        if dest == 'ssh-recovery/root/id_rsa': value = keys['rsa'][0]
        if dest == 'ssh-recovery/root/id_rsa.pub': value = keys['rsa'][1]
        if dest == 'ssh-recovery/root/authorized_keys': value = keys['rsa'][1]
        if dest.startswith('keys/authorized/'): value = keys['ed25519'][1]
        items.append({'id': str(i), 'type': 2, 'notes': 'Source: Rotom Personal Recovery | prod | ' + source + '\nBase64 value follows:\n' + base64.b64encode(value).decode()})
    items.append({'id': 'pass', 'type': 1, 'name': inputs.PASSWORD_NAME, 'login': {'password': 'synthetic'}})
    def fake_bw(*args):
        if args == ('list', 'items'): return items
        return next(x for x in items if x['id'] == args[-1])
    scope['bw_json'] = fake_bw
    scope['check_environment'] = lambda parent: None
    def fake_verify(archive, checksum, work):
        source = work / 'source'; source.mkdir(mode=0o700)
        tools = source / 'internals/tooling/pve-recovery'; tools.parent.mkdir(parents=True)
        shutil.copytree(TOOLING, tools, ignore=shutil.ignore_patterns('__pycache__', 'tests'))
        guide = source / 'guide'; guide.mkdir(); (guide / 'PVE-Recovery-Online-and-USB-Methods.md').write_text('synthetic guide')
        return source
    scope['verify'].stage = fake_verify
    fake_package = b'synthetic package'
    scope['download'] = lambda url, out: out.write_bytes(fake_package)
    bundle.SUDO_SHA256 = bundle.RESTIC_SHA256 = host.RESTIC_SHA256 = hashlib.sha256(fake_package).hexdigest()
    contents = {name: ('synthetic ' + name).encode() for name in host.FILES}
    digest = host.host_files_digest(contents)
    host.HOST_FILES_SHA256 = digest
    original_read = host.read_archive
    host.read_archive = lambda path, expected=digest: original_read(path, expected)
    synthetic_files = root / 'synthetic-files'; synthetic_files.mkdir()
    for name, data in contents.items():
        path = synthetic_files / name; path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(data); path.chmod(host.FILES[name])
    password = root / 'synthetic-password'; password.write_text('synthetic\n'); password.chmod(0o600)
    env = dict(os.environ, RESTIC_PASSWORD_FILE=str(password))
    real_restic = shutil.which('restic')
    if not real_restic: raise RuntimeError('Test requires restic')
    def restic(*args):
        return subprocess.run([real_restic, '-r', str(repo), *args], env=env, check=True, capture_output=True).stdout
    restic('init')
    restic('backup', str(synthetic_files))
    scope['SNAPSHOT'] = json.loads(restic('snapshots', '--json'))[0]['id']
    scope['RESTORE_PREFIX'] = str(synthetic_files) + '/'
    locked = [False]
    real_command = scope['run_checked']
    def fake_command(command, **kwargs):
        if command[0] == 'dpkg-deb':
            destination = Path(command[-1]) / 'usr/bin/restic'
            destination.parent.mkdir(parents=True); shutil.copyfile(real_restic, destination); destination.chmod(0o700)
            return b''
        if command[-2:] == ['list', 'locks'] and locked[0]: return b'lock'
        return real_command(command, **kwargs)
    scope['run_checked'] = fake_command
    os.environ['BW_SESSION'] = 'synthetic-session'
    target = prepare(parent, 'synthetic-archive', 'synthetic-checksum', nas)
    assert (target / bundle.PASSWORD).read_bytes() == b'synthetic\n'
    assert (target / 'keys/pve-host/ssh_host_ed25519_key').read_bytes() == keys['ed25519'][0]
    assert (target / 'pve-host-snapshot' / host.ARCHIVE).is_file()
    assert (target / 'pve-zsh-setup').is_file()
    assert (target / 'packages' / public_assets.OH_MY_ZSH_ARCHIVE).read_bytes() == public_fixture[public_assets.OH_MY_ZSH_ARCHIVE]
    assert not list(parent.glob('pve-online-*'))
    local_archive = target / 'pve-host-snapshot' / host.ARCHIVE
    real_local_check = scope['check_local_host_archive']
    real_checked = scope['run_checked']
    scope['run_checked'] = lambda command, **kwargs: (json.dumps({'filesystems': [{'target': str(local_archive.parent), 'source': '/dev/test', 'fstype': 'ext4', 'options': 'ro,relatime'}]}) if command[0] == 'findmnt' else real_checked(command, **kwargs))
    assert real_local_check(local_archive) == local_archive
    try:
        scope['run_checked'] = lambda command, **kwargs: (json.dumps({'filesystems': [{'target': str(local_archive.parent), 'source': '/dev/test', 'fstype': 'ext4', 'options': 'rw,relatime'}]}) if command[0] == 'findmnt' else real_checked(command, **kwargs))
        real_local_check(local_archive)
    except RuntimeError: pass
    else: raise AssertionError('Writable local host source must stop preparation')
    try:
        scope['run_checked'] = lambda command, **kwargs: (json.dumps({'filesystems': [{'target': str(local_archive.parent), 'source': '/dev/mapper/pve-root', 'fstype': 'ext4', 'options': 'ro,relatime'}]}) if command[0] == 'findmnt' else real_checked(command, **kwargs))
        real_local_check(local_archive)
    except RuntimeError: pass
    else: raise AssertionError('LVM source must stop to avoid a duplicate PVE volume group')
    scope['run_checked'] = lambda command, **kwargs: (json.dumps({'filesystems': [{'target': str(local_archive.parent), 'source': '/dev/test', 'fstype': 'ext4', 'options': 'ro,relatime'}]}) if command[0] == 'findmnt' else real_checked(command, **kwargs))
    local_parent = root / 'local-out'; local_parent.mkdir(mode=0o700)
    local_target = prepare(local_parent, 'synthetic-archive', 'synthetic-checksum', local_host_archive=local_archive)
    assert (local_target / 'pve-host-snapshot' / host.ARCHIVE).is_file(), 'local host snapshot must assemble into the bundle'
    assert not list(local_parent.glob('pve-online-*'))
    scope['run_checked'] = real_checked
    try: prepare(parent, 'synthetic-archive', 'synthetic-checksum', nas)
    except RuntimeError: pass
    else: raise AssertionError('Existing bundle must be preserved')
    other = root / 'other'; other.mkdir(mode=0o700); locked[0] = True
    try: prepare(other, 'synthetic-archive', 'synthetic-checksum', nas)
    except RuntimeError: pass
    else: raise AssertionError('Restic locks must stop preparation')
    assert not list(other.iterdir())
    locked[0] = False
    scope['download'] = lambda url, out: out.write_bytes(b'changed package')
    try: prepare(other, 'synthetic-archive', 'synthetic-checksum', nas)
    except RuntimeError: pass
    else: raise AssertionError('Changed package must stop preparation')
    assert not list(other.iterdir())
    scope['download'] = lambda url, out: out.write_bytes(fake_package)
    items.pop(0)
    try: prepare(other, 'synthetic-archive', 'synthetic-checksum', nas)
    except RuntimeError: pass
    else: raise AssertionError('Missing vault item must stop preparation')
    assert not list(other.iterdir())
    del os.environ['BW_SESSION']
print('ONLINE BUNDLE COMBINED SYNTHETIC TEST: PASS')
