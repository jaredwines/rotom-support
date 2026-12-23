#!/usr/bin/env python3
"""Render a short command that verifies a pinned online-recovery launcher."""
import re
import shlex
import sys


def render(revision, digest):
    if not re.fullmatch(r'[0-9a-f]{40}', revision):
        raise ValueError('Use the complete lowercase 40-character launcher commit ID')
    if not re.fullmatch(r'[0-9a-f]{64}', digest):
        raise ValueError('Use the independently verified lowercase launcher SHA-256')
    url = ('https://raw.githubusercontent.com/jaredwines/rotom-support/' + revision
           + '/internals/tooling/pve-recovery/online-recovery-launcher.sh')
    script = '''set -euo pipefail
umask 077
work=$(mktemp -d "${TMPDIR:-/tmp}/pve-online-launcher.XXXXXXXX")
trap 'rm -rf -- "$work"' EXIT
curl --fail --location --silent --show-error --proto '=https' --proto-redir '=https' --output "$work/launcher.sh" URL
printf '%s  %s\\n' SHA256 "$work/launcher.sh" | sha256sum --check --status || { echo "Launcher checksum mismatch" >&2; exit 1; }
bash "$work/launcher.sh"
'''.replace('URL', shlex.quote(url)).replace('SHA256', shlex.quote(digest))
    return 'bash -c ' + shlex.quote(script)


def main():
    if len(sys.argv) != 3:
        raise ValueError('Usage: render-online-command.py LAUNCHER-COMMIT-ID LAUNCHER-SHA256')
    print(render(sys.argv[1], sys.argv[2]))


if __name__ == '__main__':
    try:
        main()
    except ValueError as exc:
        print('STOP:', exc, file=sys.stderr)
        raise SystemExit(1)
