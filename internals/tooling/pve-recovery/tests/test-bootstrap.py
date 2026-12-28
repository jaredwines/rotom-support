#!/usr/bin/env python3
"""Offline negative-path checks; integration recovery evidence is in the guide."""
from pathlib import Path
import os
import shutil
import subprocess
import tempfile
import runpy
import io
from types import SimpleNamespace
from unittest.mock import patch

SOURCE = Path(__file__).resolve().parents[4]
BOOTSTRAP = SOURCE / 'internals/tooling/pve-recovery/bootstrap.sh'

def run(args, **kwargs):
    return subprocess.run(args, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, **kwargs)

with tempfile.TemporaryDirectory(prefix='pve-bootstrap-test-') as name:
    root = Path(name)
    repo, dest, bin_dir = root / 'repo', root / 'destination', root / 'bin'
    for path in (repo / 'internals/tooling/pve-recovery', repo / 'guide', dest, bin_dir):
        path.mkdir(parents=True)
    for path in ('internals/tooling/pve-recovery/bootstrap.sh', 'internals/tooling/pve-recovery/build-usb-bundle.py',
                 'internals/tooling/pve-recovery/restore-ssh.py',
                 'internals/tooling/pve-recovery/restore-host.py',
                 'internals/tooling/pve-recovery/setup-zsh.py',
                 'internals/tooling/pve-recovery/recovery-assets.py',
                 'internals/tooling/pve-recovery/START-HERE.txt',
                 'guide/PVE-Recovery-Online-and-USB-Methods.md', 'guide/PVE-and-Rotom-Total-Loss-Recovery.md'):
        shutil.copy2(SOURCE / path, repo / path)
    for args in (['git', 'init', '-q'], ['git', 'add', '.'],
                 ['git', '-c', 'user.name=Fixture', '-c', 'user.email=fixture@example.invalid',
                  'commit', '-qm', 'fixture']):
        assert run(args, cwd=repo).returncode == 0
    rs = bin_dir / 'rs'
    rs.write_text('#!/bin/sh\nprintf "Working tree: clean\\n"\n')
    rs.chmod(0o755)
    env = os.environ.copy()
    env['PATH'] = str(bin_dir) + os.pathsep + env['PATH']
    tool = repo / 'internals/tooling/pve-recovery/build-usb-bundle.py'
    package = root / 'bad-sudo.deb'
    package.write_bytes(b'not a package')

    result = run(['python3', str(tool), str(dest), str(package)], cwd=repo, env=env)
    assert result.returncode and 'checksum' in result.stderr and not (dest / 'pve-recovery').exists()
    print('PASS: invalid package stops before creating a bundle')

    existing = dest / 'pve-recovery'
    existing.mkdir()
    marker = existing / 'keep'
    marker.write_text('preserve')
    result = run(['python3', str(tool), str(dest), str(package)], cwd=repo, env=env)
    assert result.returncode and marker.read_text() == 'preserve'
    print('PASS: an existing bundle is preserved')

    rs.write_text('#!/bin/sh\nprintf "Working tree: DIRTY\\n"\n')
    other = root / 'other'
    other.mkdir()
    result = run(['python3', str(tool), str(other), str(package)], cwd=repo, env=env)
    assert result.returncode and 'must be clean' in result.stderr and not (other / 'pve-recovery').exists()
    print('PASS: a dirty RS checkout stops bundle preparation')

    result = run(['bash', str(repo / 'internals/tooling/pve-recovery/bootstrap.sh')], cwd=repo, env=env)
    assert result.returncode and ('Run as root' in result.stderr or 'interactive console' in result.stderr)
    print('PASS: bootstrap requires root and an interactive console')

    # Exercise the bootstrap's actual rollback-directory function in isolated paths.
    bootstrap_text = BOOTSTRAP.read_text()
    start = bootstrap_text.index('ensure_ai_rollback_directory() {')
    end = bootstrap_text.index('\n}', start) + 2
    function = bootstrap_text[start:end]
    assert 'ensure_ai_rollback_directory /home/ai/rollback "$uid" "$uid"' in bootstrap_text
    preflight = bootstrap_text.index('rollback_dir=/home/ai/rollback')
    rebuild_confirmation = bootstrap_text.index("read -r -p 'Type REBUILD to continue: '")
    user_creation = bootstrap_text.index('useradd -m -U -u "$uid"')
    rollback_creation = bootstrap_text.index('ensure_ai_rollback_directory /home/ai/rollback')
    authorized_key_install = bootstrap_text.index('install -m 0600 -o "$user" -g "$user"')
    assert rebuild_confirmation < preflight < user_creation < rollback_creation < authorized_key_install
    print('PASS: rollback-path preflight precedes account changes and creation precedes AI SSH authorization')
    helper = root / 'test-rollback-directory.sh'
    helper.write_text(
        '#!/usr/bin/env bash\nset -euo pipefail\n'
        'fail() { printf "STOP: %s\\n" "$*" >&2; exit 1; }\n'
        + function + '\nensure_ai_rollback_directory "$1" "$2" "$3"\n'
    )
    uid, gid = os.getuid(), os.getgid()
    rollback_root = root / 'rollback-root'
    created = rollback_root / 'created'
    result = run(['bash', str(helper), str(created), str(uid), str(gid)])
    assert result.returncode == 0, result.stderr
    assert created.is_dir() and not created.is_symlink()
    assert (created.stat().st_uid, created.stat().st_gid, created.stat().st_mode & 0o777) == (uid, gid, 0o700)
    print('PASS: recovery creates the configured-owner mode-0700 rollback directory')

    marker = created / 'preserve-me'
    marker.write_text('synthetic existing content')
    result = run(['bash', str(helper), str(created), str(uid), str(gid)])
    assert result.returncode == 0, result.stderr
    assert marker.read_text() == 'synthetic existing content'
    print('PASS: recovery accepts a correct directory without changing its contents')

    wrong_mode = rollback_root / 'wrong-mode'
    wrong_mode.mkdir(mode=0o700)
    wrong_mode.chmod(0o750)
    result = run(['bash', str(helper), str(wrong_mode), str(uid), str(gid)])
    assert result.returncode and 'ownership or mode differs' in result.stderr
    assert wrong_mode.stat().st_mode & 0o777 == 0o750
    print('PASS: unexpected rollback-directory mode stops without changing it')

    wrong_owner = rollback_root / 'wrong-owner'
    wrong_owner.mkdir(mode=0o700)
    result = run(['bash', str(helper), str(wrong_owner), str(uid + 1), str(gid)])
    assert result.returncode and 'ownership or mode differs' in result.stderr
    assert wrong_owner.stat().st_uid == uid and wrong_owner.stat().st_gid == gid
    print('PASS: unexpected rollback-directory owner stops without changing it')

    ordinary_file = rollback_root / 'ordinary-file'
    ordinary_file.write_text('preserve')
    result = run(['bash', str(helper), str(ordinary_file), str(uid), str(gid)])
    assert result.returncode and 'not a real directory' in result.stderr
    assert ordinary_file.read_text() == 'preserve'
    print('PASS: a non-directory rollback path stops without changing it')

    symlink_target = rollback_root / 'symlink-target'
    symlink_target.mkdir(mode=0o700)
    symlink = rollback_root / 'symlink'
    symlink.symlink_to(symlink_target, target_is_directory=True)
    result = run(['bash', str(helper), str(symlink), str(uid), str(gid)])
    assert result.returncode and 'not a real directory' in result.stderr
    assert symlink.is_symlink() and symlink_target.is_dir()
    print('PASS: a symlinked rollback path stops without following it')

    # Run just the post-restore flow with fake PVE commands and no host changes.
    flow = root / 'post-restore.sh'
    definitions = BOOTSTRAP.read_text().split('[[ $(id -u) -eq 0 ]]', 1)[0]
    flow.write_text(definitions + """
bundle=$1
qm() {
 case $1 in
  config) printf 'onboot: 0\\n' ;;
  set|start) printf 'qm:%s\\n' "$1" ;;
 esac
}
pvesh() { printf '[{"vmid":100,"status":"running"}]'; }
python3() {
 case "$1" in
  -c) command python3 "$@" ;;
  */pve-host-recovery) printf 'host:%s\\n' "$2" ;;
  */pve-zsh-setup) printf 'zsh:%s\\n' "$2"; return 1 ;;
 esac
}
finish_recovery
""")
    result = run(['bash', str(flow), str(root)], input='START-AND-ACTIVATE\n')
    assert result.returncode and 'qm:start' not in result.stdout
    assert 'host:activate' not in result.stdout
    result = run(['bash', str(flow), str(root)], input='START-ROTOM\n\n\n')
    assert result.returncode == 0
    assert 'qm:start' in result.stdout and 'host:start-services' in result.stdout
    assert 'Schedule activation deferred' in result.stdout and 'host:activate' not in result.stdout
    result = run(['bash', str(flow), str(root)], input='START-ROTOM\nENABLE-SCHEDULES\nSETUP-ZSH\n')
    assert result.returncode == 0
    assert 'Optional Zsh setup did not complete' in result.stderr
    assert result.stdout.index('qm:start') < result.stdout.index('host:start-services')
    assert result.stdout.index('verify Rotom guest and application health') < result.stdout.index('host:activate')
    # Missing Zsh assets/helpers never block boot or schedule confirmation.
    assert 'zsh:' not in result.stdout
    (root / 'pve-zsh-setup').touch()
    (root / 'recovery-assets.py').touch()
    result = run(['bash', str(flow), str(root)], input='START-ROTOM\nENABLE-SCHEDULES\nDOWNLOAD-ZSH\n')
    assert result.returncode == 0
    assert result.stdout.index('host:activate') < result.stdout.index('zsh:--download-and-configure')
    assert 'Optional Zsh setup did not complete' in result.stderr
    print('PASS: startup and schedules require separate confirmations and optional shell setup cannot block them')

    # Exercise the real bundle builder with synthetic SSH identities only.
    import hashlib
    fixture = runpy.run_path(str(tool), run_name='bundle_fixture')
    main = fixture['main']
    scope = main.__globals__
    assert scope['USERS'] == ('jared', 'fran', 'ai')
    assert scope['AUTH_SOURCE_USERS']['ai'] == 'ai'
    public_assets = scope['recovery_assets']
    public_fixture = {}
    for asset_name, metadata in public_assets.PUBLIC_ASSETS.items():
        data = ('synthetic public asset ' + asset_name).encode()
        metadata['sha256'] = hashlib.sha256(data).hexdigest()
        public_fixture[asset_name] = data
    public_assets.download_asset = lambda asset_name, path: path.write_bytes(public_fixture[asset_name])
    keys = {}
    for kind in ('ecdsa', 'ed25519', 'rsa'):
        key = root / ('fixture-' + kind)
        assert run(['ssh-keygen', '-q', '-t', kind, '-N', '', '-f', str(key)]).returncode == 0
        keys[kind] = (key.read_bytes(), key.with_suffix('.pub').read_bytes())
    auth_line = keys['ed25519'][1]
    recovery = {}
    for destination, (folder, entry) in scope['SSH_RECOVERY'].items():
        data = b'synthetic fixture\n'
        if destination == 'root/id_rsa': data = keys['rsa'][0]
        if destination == 'root/id_rsa.pub': data = keys['rsa'][1]
        if destination == 'root/authorized_keys': data = keys['rsa'][1] + auth_line
        recovery.setdefault(folder, {})[entry] = data
    recovery['/ssh/pve/system/host-keys/private'] = {
        'ssh_host_' + kind + '_key': value[0] for kind, value in keys.items()}
    recovery['/ssh/pve/system/host-keys/public'] = {
        'ssh_host_' + kind + '_key.pub': value[1] for kind, value in keys.items()}
    for user in scope['USERS']:
        source_user = scope['AUTH_SOURCE_USERS'][user]
        recovery['/ssh/pve/users/' + source_user + '/authorized_keys'] = {'authorized_keys': auth_line}
    rs.write_text('#!/bin/sh\nprintf "Working tree: clean\\n"\n')
    package.write_bytes(b'synthetic package')
    restic_package = root / 'synthetic-restic.deb'
    restic_package.write_bytes(b'synthetic restic package')
    scope['PACKAGE_SHA256'] = hashlib.sha256(package.read_bytes()).hexdigest()
    scope['RESTIC_SHA256'] = hashlib.sha256(restic_package.read_bytes()).hexdigest()
    scope['fetch'] = lambda folder: recovery[folder]
    dest2 = root / 'complete'
    dest2.mkdir()
    with patch.dict(os.environ, {'PATH': str(bin_dir) + os.pathsep + os.environ['PATH']}), \
         patch('builtins.input', return_value='COPY'), \
         patch('sys.argv', [str(tool), str(dest2), str(package), str(restic_package)]):
        main()
    bundle = dest2 / 'pve-recovery'
    assert (bundle / 'ssh-recovery/root/id_rsa').read_bytes() == keys['rsa'][0]
    assert (bundle / 'ssh-recovery/root/authorized_keys').read_bytes() == keys['rsa'][1] + auth_line
    assert (bundle / 'keys/authorized/ai/authorized_keys').read_bytes() == auth_line
    assert {path.name for path in (bundle / 'keys/authorized').iterdir() if path.is_dir()} == {'ai', 'fran', 'jared'}
    assert (bundle / 'ssh-recovery/root/id_rsa').stat().st_mode & 0o777 == 0o600
    assert (bundle / 'pve-zsh-setup').read_bytes() == (repo / 'internals/tooling/pve-recovery/setup-zsh.py').read_bytes()
    assert (bundle / 'packages' / public_assets.OH_MY_ZSH_ARCHIVE).read_bytes() == public_fixture[public_assets.OH_MY_ZSH_ARCHIVE]
    assert (bundle / 'START-HERE.txt').read_bytes() == (SOURCE / 'internals/tooling/pve-recovery/START-HERE.txt').read_bytes()
    assert (bundle / 'packages' / scope['RESTIC_PACKAGE'].name).read_bytes() == restic_package.read_bytes()
    print('PASS: complete bundle contains verified synthetic root SSH recovery inputs')

    bad_restic = root / 'bad-restic.deb'
    bad_restic.write_bytes(b'wrong package')
    dest_bad = root / 'bad-restic'
    dest_bad.mkdir()
    with patch.dict(os.environ, {'PATH': str(bin_dir) + os.pathsep + os.environ['PATH']}), \
         patch('builtins.input', return_value='COPY'), \
         patch('sys.argv', [str(tool), str(dest_bad), str(package), str(bad_restic)]):
        try:
            main()
        except RuntimeError as exc:
            assert 'Restic package' in str(exc)
        else:
            raise AssertionError('mismatched Restic package must stop')
    assert not (dest_bad / 'pve-recovery').exists()
    print('PASS: unverified Restic package stops before creating the bundle')

    dest3 = root / 'missing-root'
    dest3.mkdir()
    del recovery['/ssh/pve/users/root/keys/private']['id_rsa']
    with patch.dict(os.environ, {'PATH': str(bin_dir) + os.pathsep + os.environ['PATH']}), \
         patch('builtins.input', return_value='COPY'), \
         patch('sys.argv', [str(tool), str(dest3), str(package), str(restic_package)]):
        try:
            main()
        except RuntimeError as exc:
            assert 'Missing PVE SSH recovery input' in str(exc)
        else:
            raise AssertionError('missing root key must stop bundle preparation')
    assert not (dest3 / 'pve-recovery').exists()
    print('PASS: missing root SSH input stops before creating the bundle')

    recovery['/ssh/pve/users/root/keys/private']['id_rsa'] = keys['rsa'][0]
    recovery['/ssh/pve/users/root/keys/public']['id_rsa.pub'] = keys['ed25519'][1]
    dest4 = root / 'mismatched-root'
    dest4.mkdir()
    with patch.dict(os.environ, {'PATH': str(bin_dir) + os.pathsep + os.environ['PATH']}), \
         patch('builtins.input', return_value='COPY'), \
         patch('sys.argv', [str(tool), str(dest4), str(package), str(restic_package)]):
        try:
            main()
        except RuntimeError as exc:
            assert 'mismatched PVE root SSH key pair' in str(exc)
        else:
            raise AssertionError('mismatched root key pair must stop bundle preparation')
    assert not (dest4 / 'pve-recovery').exists()
    print('PASS: mismatched root SSH pair stops before creating the bundle')

    recovery['/ssh/pve/users/root/keys/public']['id_rsa.pub'] = keys['rsa'][1]
    recovery['/ssh/pve/users/root/authorized_keys']['authorized_keys'] = auth_line
    dest5 = root / 'unlisted-root'
    dest5.mkdir()
    with patch.dict(os.environ, {'PATH': str(bin_dir) + os.pathsep + os.environ['PATH']}), \
         patch('builtins.input', return_value='COPY'), \
         patch('sys.argv', [str(tool), str(dest5), str(package), str(restic_package)]):
        try:
            main()
        except RuntimeError as exc:
            assert 'not in saved root authorization' in str(exc)
        else:
            raise AssertionError('unauthorized root key must stop bundle preparation')
    assert not (dest5 / 'pve-recovery').exists()
    print('PASS: missing root authorization stops before creating the bundle')

    # Test the SSH restore helper against an isolated filesystem, never the host.
    helper = runpy.run_path(str(repo / 'internals/tooling/pve-recovery/restore-ssh.py'), run_name='ssh_fixture')
    restore = helper['restore']
    helper_scope = restore.__globals__
    host = root / 'synthetic-pve'
    (host / 'root/.ssh').mkdir(parents=True)
    (host / 'home/jared/.ssh').mkdir(parents=True)
    (host / 'etc/pve/priv').mkdir(parents=True)
    (host / 'root/.ssh/authorized_keys').symlink_to('/etc/pve/priv/authorized_keys')
    fresh = root / 'fresh-root'
    assert run(['ssh-keygen', '-q', '-t', 'rsa', '-N', '', '-f', str(fresh)]).returncode == 0
    (host / 'root/.ssh/id_rsa').write_bytes(fresh.read_bytes())
    (host / 'root/.ssh/id_rsa.pub').write_bytes(fresh.with_suffix('.pub').read_bytes())
    (host / 'root/.ssh/config').write_bytes(b'fresh config\n')
    (host / 'root/.ssh/known_hosts').write_bytes(b'fresh-host ssh-ed25519 AAAA\n')
    (host / 'etc/pve/priv/authorized_keys').write_bytes(fresh.with_suffix('.pub').read_bytes())
    backup = host / 'root/backup'
    restore(bundle, host, backup, os.getuid(), os.getgid(), os.getuid(), os.getgid())
    restored_auth = (host / 'etc/pve/priv/authorized_keys').read_bytes().splitlines()
    assert fresh.with_suffix('.pub').read_bytes().strip() in restored_auth
    assert keys['rsa'][1].strip() in restored_auth and auth_line.strip() in restored_auth
    assert (host / 'root/.ssh/id_rsa').read_bytes() == keys['rsa'][0]
    assert (backup / 'file-0').read_bytes() == fresh.read_bytes()
    assert (backup / 'root-authorized-keys').read_bytes() == fresh.with_suffix('.pub').read_bytes()
    assert (host / 'home/jared/.ssh/known_hosts').read_bytes() == b'synthetic fixture\n'
    assert (host / 'root/.ssh/authorized_keys').is_symlink()
    assert (host / 'root/.ssh/authorized_keys.backup').is_symlink()
    print('PASS: synthetic SSH restore retains fresh authorization and restores saved files')

    # Inject a write failure and ensure previous files and authorization survive.
    before = {p: p.read_bytes() for p in (host / 'root/.ssh/id_rsa',
              host / 'root/.ssh/id_rsa.pub', host / 'etc/pve/priv/authorized_keys')}
    original_replace = helper_scope['replace_local']
    calls = [0]
    def fail_second(*args):
        calls[0] += 1
        if calls[0] == 2:
            raise OSError('synthetic failure')
        return original_replace(*args)
    helper_scope['replace_local'] = fail_second
    try:
        restore(bundle, host, host / 'root/failure-backup', os.getuid(), os.getgid(), os.getuid(), os.getgid())
    except OSError:
        pass
    else:
        raise AssertionError('synthetic write failure must stop')
    finally:
        helper_scope['replace_local'] = original_replace
    assert all(p.read_bytes() == value for p, value in before.items())
    print('PASS: synthetic SSH restore rolls back after a write failure')

    # Simulate a partial pmxcfs write and verify the original authorization returns.
    original_write = helper_scope['write_pve_authorization']
    writes = [0]
    def fail_first_auth(path, data):
        writes[0] += 1
        if writes[0] == 1:
            path.write_bytes(b'partial')
            raise OSError('synthetic pmxcfs failure')
        return original_write(path, data)
    helper_scope['write_pve_authorization'] = fail_first_auth
    try:
        restore(bundle, host, host / 'root/auth-failure-backup', os.getuid(), os.getgid(), os.getuid(), os.getgid())
    except OSError:
        pass
    else:
        raise AssertionError('synthetic authorization failure must stop')
    finally:
        helper_scope['write_pve_authorization'] = original_write
    assert all(p.read_bytes() == value for p, value in before.items())
    print('PASS: partial authorization write is rolled back in the synthetic fixture')

    # A fresh PVE may have an existing but empty pmxcfs authorization file.
    auth_path = host / 'etc/pve/priv/authorized_keys'
    auth_path.write_bytes(b'')
    restore(bundle, host, host / 'root/empty-auth-backup', os.getuid(), os.getgid(), os.getuid(), os.getgid())
    assert (host / 'root/empty-auth-backup/root-authorized-keys').read_bytes() == b''
    assert keys['rsa'][1].strip() in auth_path.read_bytes().splitlines()
    print('PASS: empty fresh root authorization is backed up and saved keys are restored')

    # A failed pmxcfs write must restore even an empty original file.
    auth_path.write_bytes(b'')
    writes[0] = 0
    helper_scope['write_pve_authorization'] = fail_first_auth
    try:
        restore(bundle, host, host / 'root/empty-auth-failure', os.getuid(), os.getgid(), os.getuid(), os.getgid())
    except OSError:
        pass
    else:
        raise AssertionError('synthetic empty authorization write failure must stop')
    finally:
        helper_scope['write_pve_authorization'] = original_write
    assert auth_path.read_bytes() == b''
    print('PASS: empty original authorization is restored after a write failure')

    (host / 'etc/pve/corosync.conf').write_text('fixture cluster\n')
    try:
        restore(bundle, host, host / 'root/cluster-backup', os.getuid(), os.getgid(), os.getuid(), os.getgid())
    except RuntimeError as exc:
        assert 'Clustered PVE' in str(exc)
    else:
        raise AssertionError('clustered PVE must require separate review')
    assert not (host / 'root/cluster-backup').exists()
    print('PASS: clustered PVE stops before SSH changes')

    # The CLI must refuse active PVE guests even when called directly as root.
    helper_main = helper['main']
    fake_tty = type('FakeTTY', (io.StringIO,), {'isatty': lambda self: True})
    executions = []
    def fake_command(args, **kwargs):
        return SimpleNamespace(returncode=0, stdout=('pve-manager/9.2.1\n' if args[0] == 'pveversion'
                                                    else '[{"vmid":100}]'))
    with patch.object(helper_scope['os'], 'geteuid', return_value=0), \
         patch.dict(os.environ, {'PVE_SSH_BOOTSTRAP_CONFIRMED': '1'}), \
         patch('sys.argv', ['helper', '/bundle', '/backup']), \
         patch('sys.stdin', fake_tty()), patch('sys.stdout', fake_tty()), \
         patch.object(helper_scope['subprocess'], 'run', side_effect=fake_command), \
         patch.dict(helper_scope, {'restore': lambda *a, **k: executions.append(True)}):
        try:
            helper_main()
        except RuntimeError as exc:
            assert 'empty PVE guest inventory' in str(exc)
        else:
            raise AssertionError('existing guest must stop SSH recovery')
    assert not executions
    print('PASS: SSH helper refuses an active PVE guest inventory')

    def empty_host_command(args, **kwargs):
        return SimpleNamespace(returncode=0, stdout=('pve-manager/9.2.1\n' if args[0] == 'pveversion'
                                                    else '[]'))
    with patch.object(helper_scope['os'], 'geteuid', return_value=0), \
         patch.dict(os.environ, {'PVE_SSH_BOOTSTRAP_CONFIRMED': '1'}), \
         patch('sys.argv', ['helper', '/bundle', '/backup']), \
         patch('sys.stdin', fake_tty()), patch('sys.stdout', fake_tty()), \
         patch.object(helper_scope['subprocess'], 'run', side_effect=empty_host_command), \
         patch.object(helper_scope['pwd'], 'getpwnam', return_value=SimpleNamespace(pw_uid=1000, pw_gid=1000)), \
         patch.dict(helper_scope, {'restore': lambda *a, **k: executions.append((a, k))}):
        helper_main()
    assert len(executions) == 1 and executions[0][1]['scratch_dir'] == '/run'
    print('PASS: guarded empty PVE dispatches SSH restore with temporary keys in /run')

print('PVE BOOTSTRAP OFFLINE TESTS: PASS')
