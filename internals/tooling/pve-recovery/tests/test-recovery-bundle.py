#!/usr/bin/env python3
"""Synthetic integration tests for candidate bundle assembly."""
import hashlib
import io
import os
from pathlib import Path
import runpy
import subprocess
import tarfile
import tempfile

TOOLING = Path(__file__).resolve().parents[1]
m = runpy.run_path(str(TOOLING / 'assemble-recovery-bundle.py'), run_name='fixture')
assemble = m['assemble']
scope = assemble.__globals__
host = scope['host']
inputs_module = scope['inputs_module']
with tempfile.TemporaryDirectory(prefix='pve-bundle-integration-') as tmp:
    root = Path(tmp); stage = root / 'stage'; assets = root / 'assets'; out = root / 'out'
    for p in (stage, assets, out): p.mkdir(mode=0o700)
    def put(base, name, data):
        p = base / name; p.parent.mkdir(parents=True, exist_ok=True); p.write_bytes(data); p.chmod(0o600)
    keys = {}
    for kind in ('ecdsa','ed25519','rsa'):
        p = root / ('key-' + kind)
        subprocess.run(['ssh-keygen','-q','-t',kind,'-N','','-f',str(p)],check=True,capture_output=True)
        keys[kind] = (p.read_bytes(),Path(str(p)+'.pub').read_bytes())
    for dest in inputs_module.SSH_FILES:
        data = b'synthetic nonempty config\n'
        for kind in keys:
            prefix = 'keys/pve-host/ssh_host_' + kind + '_key'
            if dest == prefix: data = keys[kind][0]
            if dest == prefix + '.pub': data = keys[kind][1]
        if dest == 'ssh-recovery/root/id_rsa': data = keys['rsa'][0]
        if dest == 'ssh-recovery/root/id_rsa.pub': data = keys['rsa'][1]
        if dest == 'ssh-recovery/root/authorized_keys': data = keys['rsa'][1]
        if dest.startswith('keys/authorized/'): data = keys['ed25519'][1]
        put(stage,dest,data)
    put(stage,scope['PASSWORD'],b'synthetic-password\n')
    recovery_assets = scope['recovery_assets']
    public_names = set(recovery_assets.PUBLIC_ASSETS)
    for name, details in recovery_assets.PUBLIC_ASSETS.items():
        data = ('synthetic public asset ' + name).encode()
        details['sha256'] = hashlib.sha256(data).hexdigest()
        put(assets, 'packages/' + name, data)
    for dest in scope['ASSETS']:
        if dest != 'pve-host-snapshot/' + host.ARCHIVE and dest not in {'packages/' + n for n in public_names}:
            put(assets,dest,b'synthetic asset\n')
    for output, source in (('pve-bootstrap','bootstrap.sh'), ('pve-ssh-recovery','restore-ssh.py'),
                           ('pve-host-recovery','restore-host.py'), ('pve-zsh-setup','setup-zsh.py'),
                           ('recovery-assets.py','recovery-assets.py')):
        put(assets,output,(TOOLING / source).read_bytes())
    scope['SUDO_SHA256'] = hashlib.sha256(b'synthetic asset\n').hexdigest()
    scope['RESTIC_SHA256'] = scope['SUDO_SHA256']
    contents = {name: ('synthetic ' + name).encode() for name in host.FILES}
    digest = host.host_files_digest(contents)
    p = assets / 'pve-host-snapshot' / host.ARCHIVE; p.parent.mkdir(parents=True)
    with tarfile.open(p,'w') as tar:
        for name,data in contents.items():
            info=tarfile.TarInfo(host.PREFIX+name);info.size=len(data);info.mode=host.FILES[name];tar.addfile(info,io.BytesIO(data))
    original_read = host.read_archive
    host.read_archive = lambda path: original_read(path,digest)
    target = assemble(out,stage,assets)
    assert (target / scope['PASSWORD']).read_bytes() == b'synthetic-password\n'
    assert (target / 'keys/pve-host/ssh_host_rsa_key').read_bytes() == keys['rsa'][0]
    assert (target / 'packages' / recovery_assets.OH_MY_ZSH_ARCHIVE).read_bytes() == ('synthetic public asset ' + recovery_assets.OH_MY_ZSH_ARCHIVE).encode()
    try: assemble(out,stage,assets)
    except FileExistsError: pass
    else: raise AssertionError('existing bundle must not be overwritten')
    badout=root/'badout';badout.mkdir(mode=0o700)
    put(assets,'packages/sudo_1.9.16p2-3+deb13u5_amd64.deb',b'changed')
    try: assemble(badout,stage,assets)
    except RuntimeError: pass
    else: raise AssertionError('wrong package must stop')
    assert not (badout/'pve-recovery').exists()
    put(assets,'packages/sudo_1.9.16p2-3+deb13u5_amd64.deb',b'synthetic asset\n')
    put(assets,'pve-bootstrap',b'changed bootstrap\n')
    try: assemble(badout,stage,assets)
    except RuntimeError: pass
    else: raise AssertionError('different bootstrap must stop')
    assert not (badout/'pve-recovery').exists()
    put(assets,'pve-bootstrap',(TOOLING / 'bootstrap.sh').read_bytes())
    password = stage / scope['PASSWORD']
    password.unlink()
    password.symlink_to(root / 'external-secret')
    try: assemble(badout,stage,assets)
    except RuntimeError: pass
    else: raise AssertionError('symbolic link must stop')
    assert not (badout/'pve-recovery').exists()
    password.unlink()
    put(stage,scope['PASSWORD'],b'synthetic-password\n')
    put(stage,'ssh-recovery/root/authorized_keys',keys['ed25519'][1])
    try: assemble(badout,stage,assets)
    except RuntimeError: pass
    else: raise AssertionError('root key missing from authorization must stop')
    assert not (badout/'pve-recovery').exists()
print('RECOVERY BUNDLE INTEGRATION TESTS: PASS')
