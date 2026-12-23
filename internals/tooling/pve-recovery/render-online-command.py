#!/usr/bin/env python3
"""Render a pinned download command; the operator must independently trust its inputs."""
import re
import shlex
import sys


def render(revision, digest):
    if not re.fullmatch(r'[0-9a-f]{40}', revision):
        raise ValueError('Use the complete lowercase 40-character commit ID')
    if not re.fullmatch(r'[0-9a-f]{64}', digest):
        raise ValueError('Use the independently verified lowercase SHA-256')
    url = 'https://github.com/jaredwines/rotom-support/archive/' + revision + '.tar.gz'
    script = '''set -euo pipefail
umask 077
test "$(id -u)" -eq 0 || { echo "Run at the fresh PVE root console" >&2; exit 1; }
work=$(mktemp -d /tmp/pve-online-source.XXXXXXXX)
trap 'rm -rf -- "$work"' EXIT
curl --fail --location --silent --show-error --proto '=https' --proto-redir '=https' --output "$work/source.tar.gz" URL
printf '%s  %s\\n' SHA256 "$work/source.tar.gz" | sha256sum --check --status || { echo "Source checksum mismatch" >&2; exit 1; }
mkdir -m 700 "$work/source"
tar -xzf "$work/source.tar.gz" --strip-components=1 -C "$work/source"
python3 "$work/source/internals/tooling/pve-recovery/setup-online-recovery.py" "$work/source.tar.gz" SHA256
'''.replace('URL', shlex.quote(url)).replace('SHA256', shlex.quote(digest))
    return 'bash -c ' + shlex.quote(script)


def main():
    if len(sys.argv) != 3:
        raise ValueError('Usage: render-online-command.py FULL-COMMIT-ID INDEPENDENT-SHA256')
    print(render(sys.argv[1], sys.argv[2]))


if __name__ == '__main__':
    try:
        main()
    except ValueError as exc:
        print('STOP:', exc, file=sys.stderr)
        raise SystemExit(1)
