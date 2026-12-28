#!/usr/bin/env python3
"""Synthetic tests for pinned Oh My Zsh profile installation and preservation."""
import hashlib
import io
import os
from pathlib import Path
import runpy
import tarfile
import tempfile

TOOLING = Path(__file__).resolve().parents[1]
scope = runpy.run_path(str(TOOLING / 'setup-zsh.py'), run_name='zsh_setup_fixture')
assets = scope['ASSETS']
commit = assets.OH_MY_ZSH_COMMIT
archive_name = assets.OH_MY_ZSH_ARCHIVE
root_name = 'ohmyzsh-' + commit
TITLE_HOOK = b'''set_terminal_tab_title() {
  printf '\\033]0;%s@%s\\007' "$USER" "$(hostname -s)"
}

autoload -Uz add-zsh-hook
add-zsh-hook precmd set_terminal_tab_title'''


def make_archive(path, unsafe_link=False):
    entries = {
        'oh-my-zsh.sh': b'# synthetic upstream startup\n',
        'themes/robbyrussell.zsh-theme': b'PROMPT=synthetic\n',
        'plugins/git/git.plugin.zsh': b'alias g=git\n',
        'plugins/git-commit/git-commands/omz_git_commit': b'#!/bin/sh\nexit 0\n',
    }
    with tarfile.open(path, 'w:gz') as tar:
        root = tarfile.TarInfo(root_name + '/')
        root.type = tarfile.DIRTYPE
        root.mode = 0o755
        tar.addfile(root)
        for name, data in entries.items():
            member = tarfile.TarInfo(root_name + '/' + name)
            member.size = len(data)
            member.mode = 0o755 if name.endswith('omz_git_commit') else 0o644
            tar.addfile(member, io.BytesIO(data))
        link = tarfile.TarInfo(root_name + '/plugins/git-commit/git-commands/git-build')
        link.type = tarfile.SYMTYPE
        link.linkname = '../../../../outside' if unsafe_link else './omz_git_commit'
        tar.addfile(link)


def account_homes(root):
    uid, gid = os.getuid(), os.getgid()
    accounts = {}
    for user, rel in (('root', 'root'), ('jared', 'home/jared'), ('fran', 'home/fran'), ('ai', 'home/ai')):
        home = root / rel
        home.mkdir(mode=0o700, parents=True)
        os.chown(home, uid, gid)
        home.chmod(0o700)
        accounts[user] = (uid, gid, rel)
    return accounts


with tempfile.TemporaryDirectory(prefix='pve-zsh-setup-test-') as temp:
    root = Path(temp)
    archive = root / archive_name
    make_archive(archive)
    contents = archive.read_bytes()
    assets.PUBLIC_ASSETS[archive_name]['sha256'] = hashlib.sha256(contents).hexdigest()
    files, directories, links = scope['source_tree'](contents)
    assert 'oh-my-zsh.sh' in files
    assert links['plugins/git-commit/git-commands/git-build'] == './omz_git_commit'
    accounts = account_homes(root / 'clean')
    scope['install_profiles'](root / 'clean', accounts, contents)
    for user, (uid, gid, home_rel) in accounts.items():
        home = root / 'clean' / home_rel
        checkout = home / '.oh-my-zsh'
        profile = home / '.zshrc'
        assert checkout.is_dir() and not checkout.is_symlink()
        assert (checkout / '.rotom-source-commit').read_text().strip() == commit
        assert (checkout / 'plugins/git-commit/git-commands/git-build').is_symlink()
        assert (checkout / 'plugins/git-commit/git-commands/git-build').readlink() == Path('./omz_git_commit')
        profile_bytes = profile.read_bytes()
        assert profile_bytes == scope['ZSHRC']
        assert TITLE_HOOK in profile_bytes
        assert 'precmd_functions[(Ie)set_terminal_tab_title]' in scope['SMOKE_COMMAND']
        assert (checkout.stat().st_uid, checkout.stat().st_gid, checkout.stat().st_mode & 0o777) == (uid, gid, 0o755)
        assert (profile.stat().st_uid, profile.stat().st_gid, profile.stat().st_mode & 0o777) == (uid, gid, 0o644)
    scope['install_profiles'](root / 'clean', accounts, contents)
    print('PASS: pinned Oh My Zsh profile installs for root and all PVE administrators and retries cleanly')

    conflicted = root / 'conflicted'
    conflict_accounts = account_homes(conflicted)
    conflict_profile = conflicted / 'home/fran/.zshrc'
    conflict_profile.write_text('custom profile\n')
    conflict_profile.chmod(0o644)
    try:
        scope['install_profiles'](conflicted, conflict_accounts, contents)
    except RuntimeError as exc:
        assert 'was preserved' in str(exc)
    else:
        raise AssertionError('Custom Zsh profile must stop without overwrite')
    assert conflict_profile.read_text() == 'custom profile\n'
    assert not (conflicted / 'root/.oh-my-zsh').exists()
    print('PASS: custom existing profiles stop before any account profile is changed')

    damaged = root / 'clean/home/ai/.oh-my-zsh/plugins/git/git.plugin.zsh'
    damaged.write_bytes(b'changed\n')
    try:
        scope['install_profiles'](root / 'clean', accounts, contents)
    except RuntimeError as exc:
        assert 'differs from its pinned source' in str(exc)
    else:
        raise AssertionError('Modified managed Oh My Zsh tree must stop')
    print('PASS: modified managed Oh My Zsh trees are preserved and rejected')

    protected = root / 'clean/home/fran/.oh-my-zsh/themes/robbyrussell.zsh-theme'
    protected.chmod(0o666)
    uid, gid, _ = accounts['fran']
    try:
        scope['verify_existing_tree'](root / 'clean/home/fran/.oh-my-zsh', uid, gid, files, directories, links)
    except RuntimeError as exc:
        assert 'owner or mode differs' in str(exc)
    else:
        raise AssertionError('Writable managed Oh My Zsh source must stop')
    print('PASS: unsafe managed Oh My Zsh permissions are rejected')

    unsafe = root / ('unsafe-' + archive_name)
    make_archive(unsafe, unsafe_link=True)
    unsafe_bytes = unsafe.read_bytes()
    assets.PUBLIC_ASSETS[archive_name]['sha256'] = hashlib.sha256(unsafe_bytes).hexdigest()
    try:
        scope['source_tree'](unsafe_bytes)
    except RuntimeError as exc:
        assert 'escapes' in str(exc)
    else:
        raise AssertionError('Escaping Oh My Zsh symlink must stop')
    print('PASS: unsafe Oh My Zsh archive symlinks are rejected')

print('PVE ZSH SETUP TESTS: PASS')
