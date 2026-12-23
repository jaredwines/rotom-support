#!/usr/bin/env python3
"""Synthetic setup tests: never mount or access the real NAS or vault."""
import hashlib
import io
from pathlib import Path
import runpy
import shutil
import tempfile
import zipfile

TOOLING = Path(__file__).resolve().parents[1]
m = runpy.run_path(str(TOOLING / 'setup-online-recovery.py'), run_name='fixture')
scope = m['setup'].__globals__

def archive(name='bw', data=b'synthetic cli'):
    result = io.BytesIO()
    with zipfile.ZipFile(result, 'w') as z: z.writestr(name, data)
    return result.getvalue()

class Response:
    def __init__(self, data): self.data = data
    def __enter__(self): return self
    def __exit__(self, *args): pass
    def geturl(self): return 'https://example.invalid/cli.zip'
    def read(self, size): return self.data[:size]

data = archive()
scope['urllib'].request.urlopen = lambda *args, **kwargs: Response(data)
assert m['get_cli']('https://example.invalid', hashlib.sha256(data).hexdigest()) == b'synthetic cli'
try: m['get_cli']('https://example.invalid', '0' * 64)
except RuntimeError: pass
else: raise AssertionError('Changed CLI archive was accepted')
bad = archive('../bad')
scope['urllib'].request.urlopen = lambda *args, **kwargs: Response(bad)
try: m['get_cli']('https://example.invalid', hashlib.sha256(bad).hexdigest())
except RuntimeError: pass
else: raise AssertionError('Unexpected ZIP member was accepted')

class Result:
    def __init__(self, code=0, stdout=''): self.returncode = code; self.stdout = stdout

with tempfile.TemporaryDirectory(prefix='pve-setup-test-') as temp:
    root = Path(temp); original_mkdtemp = tempfile.mkdtemp
    m['require_no_child_mounts'](root)
    scope['preflight'] = lambda: None
    scope['shutil'].which = lambda name: '/usr/bin/' + name
    scope['tempfile'].mkdtemp = lambda prefix, dir: original_mkdtemp(prefix=prefix, dir=root)
    def fake_stage(archive, checksum, work):
        source = work / 'verified-source'; tools = source / 'internals/tooling/pve-recovery'; tools.parent.mkdir(parents=True)
        shutil.copytree(TOOLING, tools, ignore=shutil.ignore_patterns('__pycache__', 'tests'))
        return source
    scope['online'].verify.stage = fake_stage
    scope['online'].check_mount = lambda path: None
    scope['online'].check_local_host_archive = lambda path: Path(path)
    scope['get_cli'] = lambda: b'synthetic executable'
    def command(args, **kwargs):
        if args[-1] == '--version':
            env = kwargs.get('env', {})
            appdata = Path(env.get('BITWARDENCLI_APPDATA_DIR', '/'))
            assert appdata.name == 'bitwarden-data' and appdata.is_dir()
            assert 'BW_SESSION' not in env
            return '2026.11.2\n'
        if args[0] == 'mount':
            if args[2] == 'tmpfs':
                state['workspace_mounted'] = True
            elif state['mount_error']: raise RuntimeError('synthetic mount failure')
            return b''
        raise AssertionError('Unexpected command')
    scope['command'] = command
    state = {'unmount_fails': False, 'mounted': True, 'mount_error': False,
             'workspace_mounted': False, 'login_output': 'A' * 43 + '=', 'local_preparer_called': False}
    def run(args, **kwargs):
        if args[0] == 'findmnt' and '-M' in args:
            flag = 'mounted' if args[-1].endswith('/nas') else 'workspace_mounted'
            return Result(0 if state[flag] else 1)
        if args[0] == 'umount':
            if args[-1].endswith('/nas'):
                if state['unmount_fails']: return Result(1)
                state['mounted'] = False
            else: state['workspace_mounted'] = False
            return Result()
        if args[0] == 'findmnt': return Result(stdout='')
        if args[-2:] == ['login', '--raw']:
            assert kwargs.get('stdout') == scope['subprocess'].PIPE
            assert 'BW_SESSION' not in kwargs['env']
            return Result(stdout=state['login_output'])
        if args[0] == 'python3':
            assert kwargs['env']['BW_SESSION'] == 'A' * 43 + '='
            assert 'prepare-online-bundle.py' in args[1]
            assert '--nas' in args or '--local-host-archive' in args
            if '--local-host-archive' in args: state['local_preparer_called'] = True
            return Result()
        if args[-1] == 'logout': return Result()
        raise AssertionError('Unexpected subprocess')
    scope['subprocess'].run = run
    m['setup']('synthetic-source', 'synthetic-sha', confirm=False, source_mode='1')
    assert not list(root.iterdir()), 'clean setup must remove workspace'
    m['setup']('synthetic-source', 'synthetic-sha', confirm=False, source_mode='2', local_host_archive='/mnt/test/pve-restic-staging-c5476883.tar')
    assert state['local_preparer_called'], 'local snapshot must reach the bundle preparer'
    assert not list(root.iterdir()), 'local source setup must remove only its own workspace'
    state.update(mounted=True, login_output='bad session output')
    try: m['setup']('synthetic-source', 'synthetic-sha', confirm=False, source_mode='1')
    except RuntimeError: pass
    else: raise AssertionError('Invalid Bitwarden session must stop')
    assert not state['mounted'] and not list(root.iterdir()), 'failed login must clean the workspace'
    state['login_output'] = 'A' * 43 + '='
    state.update(mounted=True, mount_error=True)
    try: m['setup']('synthetic-source', 'synthetic-sha', confirm=False, source_mode='1')
    except RuntimeError: pass
    else: raise AssertionError('Mount failure must stop')
    assert not state['mounted'] and not list(root.iterdir()), 'a partially successful mount must be unmounted'
    state['mount_error'] = False
    state.update(mounted=True, unmount_fails=True)
    try: m['setup']('synthetic-source', 'synthetic-sha', confirm=False, source_mode='1')
    except RuntimeError: pass
    else: raise AssertionError('Failed unmount must stop')
    remaining = list(root.iterdir())
    assert len(remaining) == 1 and (remaining[0] / 'nas').is_dir(), 'failed unmount must preserve workspace'
print('ONLINE SETUP SYNTHETIC TESTS: PASS')
