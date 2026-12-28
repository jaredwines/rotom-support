#!/usr/bin/env python3
"""Pinned public assets required by both PVE recovery routes."""
import hashlib
import os
from pathlib import Path
import urllib.request

OH_MY_ZSH_COMMIT = '119916dfc2629d3878b9b7ab33282249ac1856e1'
OH_MY_ZSH_ARCHIVE = 'oh-my-zsh-' + OH_MY_ZSH_COMMIT + '.tar.gz'
PUBLIC_ASSETS = {
    'zsh-common_5.9-8_all.deb': {
        'url': 'https://deb.debian.org/debian/pool/main/z/zsh/zsh-common_5.9-8_all.deb',
        'sha256': '400c958c7fdb66a945cad32c0edc81cedcfface0059b5e2beb46097a457099bd',
        'package': 'zsh-common', 'version': '5.9-8', 'architecture': 'all',
    },
    'zsh_5.9-8+b25_amd64.deb': {
        'url': 'https://deb.debian.org/debian/pool/main/z/zsh/zsh_5.9-8+b25_amd64.deb',
        'sha256': '4f8187d415f1335c51bc2411ae0472d0d1521768998ccf179aecb02a34ee3a0a',
        'package': 'zsh', 'version': '5.9-8+b25', 'architecture': 'amd64',
    },
    OH_MY_ZSH_ARCHIVE: {
        'url': 'https://codeload.github.com/ohmyzsh/ohmyzsh/tar.gz/' + OH_MY_ZSH_COMMIT,
        'sha256': '2f4ebf84eaf7c758b42b792a79f6e39566ab3523292a086f34a3b256ac44c8c6',
        'commit': OH_MY_ZSH_COMMIT,
    },
}
MAX_ASSET_BYTES = 64 * 1024 * 1024


def verify_bytes(name, data):
    if name not in PUBLIC_ASSETS:
        raise ValueError('Unknown PVE recovery asset: ' + name)
    if not data or len(data) > MAX_ASSET_BYTES:
        raise ValueError('Invalid PVE recovery asset size: ' + name)
    if hashlib.sha256(data).hexdigest() != PUBLIC_ASSETS[name]['sha256']:
        raise ValueError('PVE recovery asset checksum differs: ' + name)
    return data


def download_asset(name, destination):
    if name not in PUBLIC_ASSETS:
        raise ValueError('Unknown PVE recovery asset: ' + name)
    destination = Path(destination)
    with urllib.request.urlopen(PUBLIC_ASSETS[name]['url'], timeout=90) as response:
        if not response.geturl().startswith('https://'):
            raise ValueError('PVE recovery asset redirected away from HTTPS: ' + name)
        data = response.read(MAX_ASSET_BYTES + 1)
    verify_bytes(name, data)
    flags = os.O_WRONLY | os.O_CREAT | os.O_EXCL
    if hasattr(os, 'O_NOFOLLOW'):
        flags |= os.O_NOFOLLOW
    fd = os.open(destination, flags, 0o600)
    with os.fdopen(fd, 'wb') as stream:
        stream.write(data)
        stream.flush()
        os.fsync(stream.fileno())
    if destination.read_bytes() != data:
        raise ValueError('PVE recovery asset write verification failed: ' + name)

