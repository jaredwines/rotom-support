#!/bin/bash

set -euo pipefail
umask 077

MOUNT="/mnt/nas-pve-restic-backup"
REPOSITORY="${MOUNT}/pve-restic-backup"
PASSWORD_FILE="/etc/restic/restic-repository-password"
STAGE="/var/backups/pve-restic-recovery"
ROLLBACK_SOURCE="/home/ai/rollback"

export RESTIC_REPOSITORY="$REPOSITORY"
export RESTIC_PASSWORD_FILE="$PASSWORD_FILE"

log() {
    printf '[%s] %s\n' "$(date '+%Y-%m-%d %H:%M:%S %Z')" "$*"
}

copy_if_exists() {
    local source="$1"
    local destination="$2"

    if [[ -e "$source" || -L "$source" ]]; then
        mkdir -p "$(dirname "$destination")"
        cp -a "$source" "$destination"
    fi
}

validate_rollback_tree() {
    local source="$1"
    local uid="$2"
    local gid="$3"
    local path
    local metadata
    local expected_mode

    if [[ -L "$source" || ! -d "$source" ]]; then
        echo "ERROR: PVE AI rollback path is not a real directory: $source" >&2
        return 1
    fi

    metadata="$(stat -c '%u:%g:%a' -- "$source")"
    if [[ "$metadata" != "$uid:$gid:700" ]]; then
        echo "ERROR: PVE AI rollback root owner or mode is unexpected" >&2
        return 1
    fi

    while IFS= read -r -d '' path; do
        if [[ -L "$path" ]]; then
            echo "ERROR: PVE AI rollback tree contains a symbolic link" >&2
            return 1
        elif [[ -d "$path" ]]; then
            expected_mode=700
        elif [[ -f "$path" ]]; then
            expected_mode=600
        else
            echo "ERROR: PVE AI rollback tree contains an unsupported file type" >&2
            return 1
        fi

        metadata="$(stat -c '%u:%g:%a' -- "$path")"
        if [[ "$metadata" != "$uid:$gid:$expected_mode" ]]; then
            echo "ERROR: PVE AI rollback tree owner or mode is unexpected" >&2
            return 1
        fi
    done < <(find "$source" -mindepth 1 -print0)
}

stage_rollback_tree() {
    local source="$1"
    local parent="$2"
    local owner="$3"
    local group="$4"

    install -d -o "$owner" -g "$group" -m 0700 -- "$parent"
    cp -a -- "$source" "$parent/rollback"
}

capture_command() {
    local output="$1"
    shift

    {
        printf '$'
        printf ' %q' "$@"
        printf '\n\n'
        "$@"
    } > "$output" 2>&1 || true
}

if [[ "$(id -u)" -ne 0 ]]; then
    echo "ERROR: this backup must run as root" >&2
    exit 1
fi

AI_UID="$(id -u ai)"
AI_GID="$(id -g ai)"

if ! validate_rollback_tree "$ROLLBACK_SOURCE" "$AI_UID" "$AI_GID"; then
    exit 1
fi

if [[ ! -s "$PASSWORD_FILE" ]]; then
    echo "ERROR: Restic password file is missing or empty: $PASSWORD_FILE" >&2
    exit 1
fi

log "Triggering and verifying PVE Restic NFS storage"

if ! timeout 35s ls -A "$MOUNT" >/dev/null; then
    echo "ERROR: unable to access PVE Restic NFS storage: $MOUNT" >&2
    exit 1
fi

if ! findmnt -rn -T "$MOUNT" -t nfs,nfs4 >/dev/null; then
    echo "ERROR: $MOUNT is not backed by NFS" >&2
    exit 1
fi

NFS_SOURCE="$(findmnt -rn -T "$MOUNT" -t nfs,nfs4 -o SOURCE | tail -n 1)"

EXPECTED_SOURCE="192.168.1.70:/PVE_Restic_Backup"

if [[ "$NFS_SOURCE" != "$EXPECTED_SOURCE" ]]; then
    echo "ERROR: unexpected NFS source for $MOUNT" >&2
    echo "Expected: $EXPECTED_SOURCE" >&2
    echo "Actual:   $NFS_SOURCE" >&2
    exit 1
fi

if [[ ! -d "$REPOSITORY" ]]; then
    echo "ERROR: Restic repository is missing: $REPOSITORY" >&2
    exit 1
fi

log "Verifying Restic repository access"
restic snapshots --compact >/dev/null

if [[ "$STAGE" != "/var/backups/pve-restic-recovery" ]]; then
    echo "ERROR: staging safety check failed" >&2
    exit 1
fi

log "Rebuilding generated recovery staging directory"
rm -rf -- "$STAGE"

install -d -o root -g root -m 0700 \
    "$STAGE/files" \
    "$STAGE/inventory"

# Preserve only the validated, non-secret AI rollback bundle tree.
stage_rollback_tree "$ROLLBACK_SOURCE" "$STAGE/files/home/ai" root root
validate_rollback_tree "$STAGE/files/home/ai/rollback" "$AI_UID" "$AI_GID"

#
# Proxmox configuration.
#
# /etc/pve is pmxcfs-managed. Preserve non-secret configuration while
# deliberately excluding /etc/pve/priv and private *.key material.
#
install -d -o root -g root -m 0700 "$STAGE/files/etc/pve"

tar \
    -C /etc/pve \
    --exclude='./priv' \
    --exclude='./priv/*' \
    --exclude='*.key' \
    -cf - . \
    | tar -C "$STAGE/files/etc/pve" -xf -

#
# Conventional host configuration.
#
copy_if_exists /etc/network "$STAGE/files/etc/network"
copy_if_exists /etc/hosts "$STAGE/files/etc/hosts"
copy_if_exists /etc/hostname "$STAGE/files/etc/hostname"
copy_if_exists /etc/fstab "$STAGE/files/etc/fstab"

copy_if_exists /etc/default/grub "$STAGE/files/etc/default/grub"
copy_if_exists /etc/default/grub.d "$STAGE/files/etc/default/grub.d"

copy_if_exists /etc/kernel "$STAGE/files/etc/kernel"
copy_if_exists /etc/modules "$STAGE/files/etc/modules"
copy_if_exists /etc/modules-load.d "$STAGE/files/etc/modules-load.d"
copy_if_exists /etc/modprobe.d "$STAGE/files/etc/modprobe.d"

copy_if_exists /etc/apt "$STAGE/files/etc/apt"

copy_if_exists /etc/ssh/sshd_config "$STAGE/files/etc/ssh/sshd_config"
copy_if_exists /etc/ssh/sshd_config.d "$STAGE/files/etc/ssh/sshd_config.d"

copy_if_exists /etc/systemd/system "$STAGE/files/etc/systemd/system"

copy_if_exists /usr/local/bin "$STAGE/files/usr/local/bin"
copy_if_exists /usr/local/sbin "$STAGE/files/usr/local/sbin"

#
# /root/.ssh/authorized_keys is currently a symlink into /etc/pve/priv.
# Preserve its resolved PUBLIC authorized-key contents, but no SSH
# private keys and no other /etc/pve/priv material.
#
if [[ -e /root/.ssh/authorized_keys ]]; then
    install -d -o root -g root -m 0700 "$STAGE/files/root/.ssh"
    cp -L /root/.ssh/authorized_keys "$STAGE/files/root/.ssh/authorized_keys"
    chmod 0600 "$STAGE/files/root/.ssh/authorized_keys"
fi

#
# Human-readable reconstruction inventories.
#
capture_command "$STAGE/inventory/pveversion.txt" pveversion -v
capture_command "$STAGE/inventory/vm-100-config.txt" qm config 100
capture_command "$STAGE/inventory/pve-storage.txt" pvesm status
capture_command "$STAGE/inventory/pve-backup-jobs.txt" \
    pvesh get /cluster/backup --output-format yaml

capture_command "$STAGE/inventory/block-devices.txt" \
    lsblk -o NAME,PATH,SIZE,TYPE,FSTYPE,FSVER,LABEL,UUID,PARTUUID,MOUNTPOINTS

capture_command "$STAGE/inventory/blkid.txt" blkid
capture_command "$STAGE/inventory/findmnt.txt" findmnt
capture_command "$STAGE/inventory/disk-usage.txt" df -hT

capture_command "$STAGE/inventory/network-addresses.txt" ip address
capture_command "$STAGE/inventory/network-routes.txt" ip route
capture_command "$STAGE/inventory/network-routes-ipv6.txt" ip -6 route

capture_command "$STAGE/inventory/enabled-units.txt" \
    systemctl list-unit-files --state=enabled --no-pager

capture_command "$STAGE/inventory/installed-packages.txt" \
    dpkg-query -W '-f=${binary:Package}\t${Version}\n'

capture_command "$STAGE/inventory/manually-installed-packages.txt" \
    apt-mark showmanual

capture_command "$STAGE/inventory/kernel.txt" uname -a
capture_command "$STAGE/inventory/cpu.txt" lscpu

if command -v proxmox-boot-tool >/dev/null 2>&1; then
    capture_command "$STAGE/inventory/proxmox-boot-tool.txt" \
        proxmox-boot-tool status
fi

if command -v efibootmgr >/dev/null 2>&1; then
    capture_command "$STAGE/inventory/efi-boot.txt" efibootmgr -v
fi

cat > "$STAGE/RESTORE-NOTES.txt" <<'EOF'
PVE Restic Recovery Bundle
==============================

Purpose
-------
This bundle preserves Proxmox host configuration and reconstruction
information. It is not a whole-disk image and it is not a VM backup.

Whole Rotom VM recovery remains the responsibility of the native Proxmox
VZDump backups stored on Rotom_VM_Backup.

Important restore rule
----------------------
Do NOT recursively restore files from this bundle directly over a live
/etc/pve filesystem.

After installing a compatible Proxmox version:

1. Restore this Restic snapshot into a temporary recovery directory.
2. Review the preserved configuration and inventories.
3. Re-establish host networking and required Proxmox configuration
   deliberately.
4. Reconnect the Rotom_VM_Backup PVE storage.
5. Restore VMID 100 from its verified VZDump archive.
6. Reapply remaining host configuration as needed.

Intentional exclusions
----------------------
- /etc/pve/priv
- Proxmox private *.key files
- Restic repository password
- SSH private keys
- VM disk images
- VZDump archives
- /mnt and /mnt/pve data

/root/.ssh/authorized_keys is preserved as a resolved copy because it
contains public authorized keys and is useful for administrative recovery.

Local AI rollback bundles
-------------------------
The validated, non-secret /home/ai/rollback tree is included at
files/home/ai/rollback in this staging tree and in each Restic snapshot.
Restore an appropriate snapshot to a temporary location first, verify the
selected bundle's SHA256SUMS and manifest, then restore only the exact
pre-change files needed for that rollback. This directory is not a system
image or a replacement for the normal host and VM recovery procedures.
EOF

chmod 0600 "$STAGE/RESTORE-NOTES.txt"

log "Staging complete"

log "Creating Restic snapshot"
restic backup \
    "$STAGE" \
    --host pve \
    --tag automatic

log "Applying retention policy"
restic forget \
    --tag automatic \
    --keep-daily 7 \
    --keep-weekly 4 \
    --keep-monthly 12 \
    --prune

log "PVE Restic backup completed successfully"
