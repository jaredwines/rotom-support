#!/usr/bin/env bash
set -euo pipefail
umask 077

test "$(id -u)" -eq 0 || { echo "Run at the fresh PVE root console" >&2; exit 1; }

release='df032c52877aae91c1ac5c4ef011707311599f91'
archive_sha='a7aa8ede5da7b8315566713f0a2a54ca1ecddc07c61d55594c3e7573bfc0f1b8'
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
