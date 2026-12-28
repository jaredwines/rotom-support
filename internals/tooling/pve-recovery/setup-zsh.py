#!/usr/bin/env python3
"""Install pinned Zsh and configure PVE administrator login profiles."""
import importlib.machinery
import io
import os
import posixpath
from pathlib import Path, PurePosixPath
import pwd
import shutil
import stat
import subprocess
import sys
import tarfile
import tempfile

sys.dont_write_bytecode = True

ASSETS = importlib.machinery.SourceFileLoader(
    'pve_recovery_assets', str(Path(__file__).resolve().with_name('recovery-assets.py'))
).load_module()
ACCOUNT_LAYOUT = {
    'root': (0, 0, 'root'),
    'jared': (1000, 1000, 'home/jared'),
    'fran': (1001, 1001, 'home/fran'),
    'ai': (1002, 1002, 'home/ai'),
}
ZSH_PATH = '/usr/bin/zsh'
ZSHRC = b'''export ZSH="$HOME/.oh-my-zsh"
ZSH_THEME="robbyrussell"
plugins=(git)
zstyle ':omz:update' mode disabled
source "$ZSH/oh-my-zsh.sh"

set_terminal_tab_title() {
  printf '\\033]0;%s@%s\\007' "$USER" "$(hostname -s)"
}

autoload -Uz add-zsh-hook
add-zsh-hook precmd set_terminal_tab_title
'''
SMOKE_COMMAND = '''
zstyle -s ':omz:update' mode _rotom_update || exit 71
[[ -o interactive && -n "$ZSH" && "$ZSH_THEME" == robbyrussell ]] || exit 72
(( ${plugins[(Ie)git]} > 0 )) || exit 73
(( ${precmd_functions[(Ie)set_terminal_tab_title]} > 0 )) || exit 74
print -r -- "ROTOM_PVE_ZSH_OK|$ZSH_THEME|${(j:,:)plugins}|$_rotom_update"
'''


def fail(message):
    raise RuntimeError(message)


def checked_file(path, label):
    path = Path(path)
    if path.is_symlink() or not path.is_file():
        fail(label + ' is missing or unsafe: ' + str(path))
    return path.read_bytes()


def validate_assets(bundle):
    bundle = Path(bundle)
    if bundle.is_symlink() or not bundle.is_dir():
        fail('Recovery bundle is missing or unsafe')
    packages = bundle / 'packages'
    if packages.is_symlink() or not packages.is_dir():
        fail('Recovery package directory is missing or unsafe')
    data = {}
    for name, details in ASSETS.PUBLIC_ASSETS.items():
        contents = checked_file(packages / name, 'Pinned asset')
        ASSETS.verify_bytes(name, contents)
        data[name] = contents
        if 'package' in details:
            result = subprocess.run(
                ['dpkg-deb', '--field', str(packages / name), 'Package', 'Version', 'Architecture'],
                check=False, capture_output=True, text=True, timeout=30,
            )
            fields = {}
            for line in result.stdout.splitlines():
                key, separator, value = line.partition(':')
                if separator:
                    fields[key.strip().lower()] = value.strip()
            expected = (details['package'], details['version'], details['architecture'])
            actual = (fields.get('package'), fields.get('version'), fields.get('architecture'))
            if result.returncode or actual != expected:
                fail('Pinned Zsh package metadata differs: ' + name)
    return data


def source_tree(archive_bytes):
    name = ASSETS.OH_MY_ZSH_ARCHIVE
    ASSETS.verify_bytes(name, archive_bytes)
    expected_root = 'ohmyzsh-' + ASSETS.OH_MY_ZSH_COMMIT
    files = {}
    directories = set()
    links = {}
    total = 0
    try:
        with tarfile.open(fileobj=io.BytesIO(archive_bytes), mode='r:gz') as archive:
            members = archive.getmembers()
            if len(members) > 12000:
                fail('Pinned Oh My Zsh archive contains too many entries')
            for member in members:
                raw = member.name
                path = PurePosixPath(raw)
                if path.is_absolute() or '\x00' in raw or '..' in path.parts or not path.parts:
                    fail('Pinned Oh My Zsh archive contains an unsafe path')
                if path.parts[0] != expected_root:
                    fail('Pinned Oh My Zsh archive has an unexpected root')
                relative = PurePosixPath(*path.parts[1:])
                if not relative.parts:
                    if not member.isdir():
                        fail('Pinned Oh My Zsh archive root is not a directory')
                    continue
                rel = relative.as_posix()
                if member.isdir():
                    if rel in files:
                        fail('Pinned Oh My Zsh archive has a path collision')
                    directories.add(rel)
                elif member.isfile():
                    if rel in files or rel in directories or member.size < 0:
                        fail('Pinned Oh My Zsh archive has a duplicate or invalid file')
                    total += member.size
                    if total > 64 * 1024 * 1024:
                        fail('Pinned Oh My Zsh archive expands beyond its size limit')
                    stream = archive.extractfile(member)
                    if stream is None:
                        fail('Pinned Oh My Zsh archive file cannot be read')
                    files[rel] = (stream.read(), member.mode & 0o755)
                elif member.issym():
                    if rel in files or rel in directories or rel in links or not member.linkname:
                        fail('Pinned Oh My Zsh archive has an invalid symbolic link')
                    target = PurePosixPath(member.linkname)
                    if target.is_absolute() or '\x00' in member.linkname:
                        fail('Pinned Oh My Zsh archive has an unsafe symbolic link')
                    resolved = posixpath.normpath(posixpath.join(PurePosixPath(rel).parent.as_posix(), member.linkname))
                    if resolved == '..' or resolved.startswith('../') or resolved.startswith('/'):
                        fail('Pinned Oh My Zsh archive symbolic link escapes its source tree')
                    links[rel] = member.linkname
                else:
                    fail('Pinned Oh My Zsh archive contains a hard link or special file')
    except (OSError, tarfile.TarError) as exc:
        fail('Cannot read pinned Oh My Zsh archive: ' + type(exc).__name__)
    required = ('oh-my-zsh.sh', 'themes/robbyrussell.zsh-theme', 'plugins/git/git.plugin.zsh')
    if any(item not in files for item in required):
        fail('Pinned Oh My Zsh archive is missing required startup files')
    if '.rotom-source-commit' in files or '.rotom-source-commit' in links:
        fail('Pinned Oh My Zsh archive uses the recovery provenance filename')
    for rel in (*files, *links):
        parts = PurePosixPath(rel).parts
        for index in range(1, len(parts)):
            parent = PurePosixPath(*parts[:index]).as_posix()
            if parent in files or parent in links:
                fail('Pinned Oh My Zsh archive has a file-directory collision')
            directories.add(parent)
    entries = set(files) | set(directories) | set(links)
    for rel, target in links.items():
        resolved = posixpath.normpath(posixpath.join(PurePosixPath(rel).parent.as_posix(), target))
        if resolved not in entries:
            fail('Pinned Oh My Zsh archive symbolic link has no target')
        seen = {rel}
        while resolved in links:
            if resolved in seen:
                fail('Pinned Oh My Zsh archive contains a symbolic link cycle')
            seen.add(resolved)
            resolved = posixpath.normpath(posixpath.join(PurePosixPath(resolved).parent.as_posix(), links[resolved]))
    return files, directories, links


def owned_mode(path, uid, gid, mode, label):
    try:
        info = Path(path).lstat()
    except OSError:
        fail(label + ' cannot be inspected: ' + str(path))
    if stat.S_ISLNK(info.st_mode) or not stat.S_ISREG(info.st_mode) and not stat.S_ISDIR(info.st_mode):
        fail(label + ' is not an ordinary file or directory: ' + str(path))
    if (info.st_uid, info.st_gid, stat.S_IMODE(info.st_mode)) != (uid, gid, mode):
        fail(label + ' owner or mode differs: ' + str(path))


def verify_existing_tree(path, uid, gid, files, directories, links):
    info = path.lstat()
    if (not stat.S_ISDIR(info.st_mode) or (info.st_uid, info.st_gid) != (uid, gid)
            or stat.S_IMODE(info.st_mode) != 0o755):
        fail('Existing Oh My Zsh path has an unexpected type or owner: ' + str(path))
    marker = path / '.rotom-source-commit'
    owned_mode(marker, uid, gid, 0o444, 'Oh My Zsh provenance marker')
    if marker.read_text(encoding='ascii').strip() != ASSETS.OH_MY_ZSH_COMMIT:
        fail('Existing Oh My Zsh source revision differs: ' + str(path))
    actual_files = {}
    actual_file_metadata = {}
    actual_directories = set()
    actual_directory_metadata = {}
    actual_links = {}
    actual_link_owners = {}

    def visit(directory, prefix=''):
        for entry in os.scandir(directory):
            rel = entry.name if not prefix else prefix + '/' + entry.name
            if rel == '.rotom-source-commit':
                continue
            info = entry.stat(follow_symlinks=False)
            if stat.S_ISLNK(info.st_mode):
                actual_links[rel] = os.readlink(entry.path)
                actual_link_owners[rel] = (info.st_uid, info.st_gid)
            elif stat.S_ISDIR(info.st_mode):
                actual_directories.add(rel)
                actual_directory_metadata[rel] = (info.st_uid, info.st_gid, stat.S_IMODE(info.st_mode))
                visit(entry.path, rel)
            elif stat.S_ISREG(info.st_mode):
                actual_files[rel] = Path(entry.path).read_bytes()
                actual_file_metadata[rel] = (info.st_uid, info.st_gid, stat.S_IMODE(info.st_mode))
            else:
                fail('Existing Oh My Zsh tree contains a special file: ' + entry.path)

    visit(path)
    if set(actual_files) != set(files) or set(actual_directories) != directories or actual_links != links:
        fail('Existing Oh My Zsh tree differs from its pinned source: ' + str(path))
    for rel, (data, archive_mode) in files.items():
        if actual_files[rel] != data:
            fail('Existing Oh My Zsh file differs from its pinned source: ' + rel)
        expected_mode = (archive_mode & 0o755) | 0o400
        if actual_file_metadata[rel] != (uid, gid, expected_mode):
            fail('Existing Oh My Zsh file owner or mode differs from its pinned source: ' + rel)
    if any(actual_directory_metadata[rel] != (uid, gid, 0o755) for rel in directories):
        fail('Existing Oh My Zsh directory owner or mode differs from its pinned source: ' + str(path))
    if any(actual_link_owners[rel] != (uid, gid) for rel in links):
        fail('Existing Oh My Zsh symbolic link owner differs from its pinned source: ' + str(path))


def preflight_profiles(root, accounts, files, directories, links):
    root = Path(root)
    for user, (uid, gid, home_rel) in accounts.items():
        home = root / home_rel
        if home.is_symlink() or not home.is_dir():
            fail('Account home is missing or unsafe: ' + user)
        home_info = home.stat()
        if (home_info.st_uid, home_info.st_gid, stat.S_IMODE(home_info.st_mode)) != (uid, gid, 0o700):
            fail('Account home owner or mode differs: ' + user)
        checkout = home / '.oh-my-zsh'
        profile = home / '.zshrc'
        if checkout.exists() or checkout.is_symlink():
            if checkout.is_symlink() or not checkout.is_dir():
                fail('Existing Oh My Zsh path is unsafe: ' + user)
            verify_existing_tree(checkout, uid, gid, files, directories, links)
        if profile.exists() or profile.is_symlink():
            if profile.is_symlink() or not profile.is_file():
                fail('Existing Zsh profile is unsafe: ' + user)
            owned_mode(profile, uid, gid, 0o644, 'Zsh profile')
            if profile.read_bytes() != ZSHRC:
                fail('Existing Zsh profile needs review; it was preserved: ' + user)


def write_file(path, data, mode, uid, gid):
    flags = os.O_WRONLY | os.O_CREAT | os.O_EXCL
    if hasattr(os, 'O_NOFOLLOW'):
        flags |= os.O_NOFOLLOW
    fd = os.open(path, flags, mode)
    with os.fdopen(fd, 'wb') as stream:
        stream.write(data)
        stream.flush()
        os.fsync(stream.fileno())
        os.fchown(stream.fileno(), uid, gid)
        os.fchmod(stream.fileno(), mode)


def install_checkout(home, uid, gid, files, directories, links):
    target = home / '.oh-my-zsh'
    if target.exists():
        return
    staging = Path(tempfile.mkdtemp(prefix='.oh-my-zsh.pve-recovery.', dir=home))
    os.chown(staging, uid, gid)
    os.chmod(staging, 0o700)
    try:
        for rel in sorted(directories, key=lambda item: (item.count('/'), item)):
            path = staging / rel
            path.mkdir(mode=0o755, parents=True, exist_ok=True)
            os.chown(path, uid, gid)
            os.chmod(path, 0o755)
        for rel, (data, archive_mode) in files.items():
            path = staging / rel
            path.parent.mkdir(mode=0o755, parents=True, exist_ok=True)
            mode = (archive_mode & 0o755) | 0o400
            write_file(path, data, mode, uid, gid)
        for rel, link_target in links.items():
            path = staging / rel
            path.parent.mkdir(mode=0o755, parents=True, exist_ok=True)
            os.symlink(link_target, path)
            os.chown(path, uid, gid, follow_symlinks=False)
        write_file(staging / '.rotom-source-commit', (ASSETS.OH_MY_ZSH_COMMIT + '\n').encode(), 0o444, uid, gid)
        os.chmod(staging, 0o755)
        if target.exists() or target.is_symlink():
            fail('Oh My Zsh target appeared during setup: ' + str(target))
        os.rename(staging, target)
    except Exception:
        if staging.exists() and not staging.is_symlink():
            shutil.rmtree(staging)
        raise


def write_profile(home, uid, gid):
    target = home / '.zshrc'
    if target.exists():
        return
    fd, name = tempfile.mkstemp(prefix='.zshrc.pve-recovery.', dir=home)
    temp = Path(name)
    try:
        with os.fdopen(fd, 'wb') as stream:
            stream.write(ZSHRC)
            stream.flush()
            os.fsync(stream.fileno())
            os.fchown(stream.fileno(), uid, gid)
            os.fchmod(stream.fileno(), 0o644)
        os.link(temp, target, follow_symlinks=False)
    finally:
        if temp.exists():
            temp.unlink()


def install_profiles(root, accounts, archive_bytes):
    files, directories, links = source_tree(archive_bytes)
    preflight_profiles(root, accounts, files, directories, links)
    for user, (uid, gid, home_rel) in accounts.items():
        home = Path(root) / home_rel
        install_checkout(home, uid, gid, files, directories, links)
        write_profile(home, uid, gid)
    for user, (uid, gid, home_rel) in accounts.items():
        home = Path(root) / home_rel
        verify_existing_tree(home / '.oh-my-zsh', uid, gid, files, directories, links)
        owned_mode(home / '.zshrc', uid, gid, 0o644, 'Zsh profile')
        if (home / '.zshrc').read_bytes() != ZSHRC:
            fail('Zsh profile verification failed: ' + user)


def live_accounts():
    result = {}
    for user, (uid, gid, home_rel) in ACCOUNT_LAYOUT.items():
        try:
            entry = pwd.getpwnam(user)
        except KeyError:
            fail('Required PVE administrator account is missing: ' + user)
        expected_home = '/' + home_rel
        if (entry.pw_uid, entry.pw_gid, entry.pw_dir) != (uid, gid, expected_home):
            fail('PVE administrator identity differs: ' + user)
        if entry.pw_shell not in ('/bin/bash', '/usr/bin/bash', ZSH_PATH):
            fail('PVE administrator has an unexpected current login shell: ' + user)
        result[user] = (uid, gid, home_rel)
    return result


def install_packages(bundle):
    packages = Path(bundle) / 'packages'
    common = packages / 'zsh-common_5.9-8_all.deb'
    zsh = packages / 'zsh_5.9-8+b25_amd64.deb'
    subprocess.run(['apt-get', '--no-download', '--no-upgrade', '-y', 'install', str(common), str(zsh)], check=True)
    if not Path(ZSH_PATH).is_file() or os.access(ZSH_PATH, os.X_OK) is False:
        fail('Pinned Zsh package did not provide /usr/bin/zsh')
    shells = Path('/etc/shells').read_text(encoding='utf-8').splitlines()
    if ZSH_PATH not in shells:
        fail('/usr/bin/zsh is not listed in /etc/shells')


def verify_startup(user, home_rel):
    home = '/' + home_rel
    env = os.environ.copy()
    env.update({'HOME': home, 'USER': user, 'LOGNAME': user, 'SHELL': ZSH_PATH,
                'ZDOTDIR': home, 'DISABLE_AUTO_UPDATE': 'true', 'ZSH_DISABLE_COMPFIX': 'true'})
    result = subprocess.run(
        ['/usr/sbin/runuser', '--user', user, '--preserve-environment', '--', ZSH_PATH, '-l', '-i', '-c', SMOKE_COMMAND],
        env=env, check=False, capture_output=True, text=True, timeout=30,
    )
    expected = 'ROTOM_PVE_ZSH_OK|robbyrussell|git|disabled'
    if result.returncode or expected not in result.stdout:
        fail('Fresh interactive Zsh verification failed for ' + user)


def switch_shells(accounts):
    previous = {user: pwd.getpwnam(user).pw_shell for user in accounts}
    attempted = []
    try:
        for user in accounts:
            if previous[user] == ZSH_PATH:
                continue
            attempted.append(user)
            subprocess.run(['usermod', '--shell', ZSH_PATH, user], check=True)
        for user in accounts:
            if pwd.getpwnam(user).pw_shell != ZSH_PATH:
                fail('NSS login shell verification failed for ' + user)
    except Exception:
        for user in reversed(attempted):
            try:
                subprocess.run(['usermod', '--shell', previous[user], user], check=True,
                               stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            except Exception:
                pass
        raise


def configure(bundle, assets):
    install_packages(bundle)
    accounts = live_accounts()
    archive = assets[ASSETS.OH_MY_ZSH_ARCHIVE]
    install_profiles('/', accounts, archive)
    for user, (_, _, home_rel) in accounts.items():
        subprocess.run([ZSH_PATH, '-n', '/' + home_rel + '/.zshrc'], check=True, timeout=15)
    for user, (_, _, home_rel) in accounts.items():
        verify_startup(user, home_rel)
    switch_shells(accounts)
    print('PVE root, jared, fran, and ai now use /usr/bin/zsh with the pinned Oh My Zsh profile.')


def main(argv):
    if os.geteuid() != 0:
        fail('Run the PVE Zsh setup as root')
    if len(argv) != 3 or argv[1] not in ('--check-assets', '--configure', '--download-and-configure'):
        fail('Usage: pve-zsh-setup --check-assets|--configure|--download-and-configure /path/to/recovery-bundle')
    bundle = Path(argv[2]).resolve(strict=True)
    if argv[1] == '--download-and-configure':
        with tempfile.TemporaryDirectory(prefix='pve-zsh-assets-') as temporary:
            downloaded = Path(temporary)
            packages = downloaded / 'packages'
            packages.mkdir(mode=0o700)
            for name in ASSETS.PUBLIC_ASSETS:
                ASSETS.download_asset(name, packages / name)
            configure(downloaded, validate_assets(downloaded))
        return
    assets = validate_assets(bundle)
    if argv[1] == '--check-assets':
        print('Pinned Zsh packages and Oh My Zsh source passed verification.')
        return
    configure(bundle, assets)


if __name__ == '__main__':
    try:
        main(sys.argv)
    except (OSError, RuntimeError, ValueError, subprocess.SubprocessError, tarfile.TarError) as exc:
        print('STOP:', str(exc), file=sys.stderr)
        sys.exit(1)
