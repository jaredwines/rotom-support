#!/usr/bin/env bash
set -euo pipefail
umask 077

test "$(id -u)" -eq 0 || { echo "Run at the fresh PVE root console" >&2; exit 1; }

release='fc3834566aba15bae043d2b6683699cd8a7fdd3f'
archive_sha='b04c246b13bd6226b2728dab3ff08a5c42865c3fc9fee22d5ed1153458757682'
work=$(mktemp -d "${TMPDIR:-/tmp}/pve-online-source.XXXXXXXX")
trap 'rm -rf -- "$work"' EXIT

curl --fail --location --silent --show-error --proto '=https' --proto-redir '=https' \
    --output "$work/source.tar.gz" \
    "https://github.com/jaredwines/rotom-support/archive/${release}.tar.gz"
printf '%s  %s\n' "$archive_sha" "$work/source.tar.gz" |
    sha256sum --check --status || { echo "Source checksum mismatch" >&2; exit 1; }
mkdir -m 700 "$work/source"
tar -xzf "$work/source.tar.gz" --strip-components=1 -C "$work/source"
python3 "$work/source/internals/tooling/pve-recovery/setup-online-recovery.py" \
    "$work/source.tar.gz" "$archive_sha"
