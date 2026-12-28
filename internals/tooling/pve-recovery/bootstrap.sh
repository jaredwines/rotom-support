#!/usr/bin/env bash
# DRAFT: never use for recovery until reviewed and tested.
set -euo pipefail
umask 077
fail() { printf 'STOP: %s\n' "$*" >&2; exit 1; }
ensure_ai_rollback_directory() {
 local path=$1 uid=$2 gid=$3 metadata
 if [[ -L $path || ( -e $path && ! -d $path ) ]]; then
  fail "AI rollback path is not a real directory: $path"
 fi
 if [[ -d $path ]]; then
  metadata=$(stat -c '%u:%g:%a' -- "$path") || fail "Cannot inspect AI rollback path: $path"
  [[ $metadata == "$uid:$gid:700" ]] || fail "Existing AI rollback directory ownership or mode differs: $path"
 else
  install -d -m 0700 -o "$uid" -g "$gid" -- "$path" || fail "Cannot create AI rollback directory: $path"
 fi
 [[ -d $path && ! -L $path ]] || fail "AI rollback path is not a real directory: $path"
 metadata=$(stat -c '%u:%g:%a' -- "$path") || fail "Cannot verify AI rollback path: $path"
 [[ $metadata == "$uid:$gid:700" ]] || fail "AI rollback directory ownership or mode verification failed: $path"
}
finish_after_boot() {
 local ack zsh_mode
 PVE_HOST_BOOTSTRAP_CONFIRMED=1 python3 "$bundle/pve-host-recovery" start-services "$bundle" || fail 'PVE host service startup stopped; inspect partial state. Schedules have not been activated by this run.'
 printf '\nFrom a separate trusted client, verify Rotom guest and application health (total-loss Phase 17) and test ai-pve from Rotom.\n'
 printf 'Recheck the reviewed NAS sources and confirm the old PVE and Rotom remain offline.\n'
 printf 'PVE Restic: daily 04:00. VM backup: daily 05:00, 7 daily, 4 weekly, 6 monthly. Weekly maintenance is also enabled here.\n'
 printf 'Persistent timers may run immediately. Restic can prune old backups and weekly maintenance can upgrade packages.\n'
 if read -r -p 'After verifying Rotom services, type ENABLE-SCHEDULES, or press Enter to defer: ' ack && [[ $ack == ENABLE-SCHEDULES ]]; then
  PVE_HOST_BOOTSTRAP_CONFIRMED=1 python3 "$bundle/pve-host-recovery" activate "$bundle" || fail 'Schedule activation stopped; inspect the reported partial state before retrying.'
 else
  printf 'Schedule activation deferred. Rotom remains running. Use the manual Phase 18 and Phase 20 procedures to finish later.\n'
 fi
 printf '\nOptional PVE administrator Zsh setup. Continue only after verifying Rotom services.\n'
 if read -r -p 'Type SETUP-ZSH for offline packages, DOWNLOAD-ZSH for pinned downloads, or press Enter to skip: ' ack; then
  case "$ack" in
   SETUP-ZSH) zsh_mode=--configure ;;
   DOWNLOAD-ZSH) zsh_mode=--download-and-configure ;;
   *) return 0 ;;
  esac
  if [[ ! -f "$bundle/pve-zsh-setup" || -L "$bundle/pve-zsh-setup" ||
        ! -f "$bundle/recovery-assets.py" || -L "$bundle/recovery-assets.py" ]] ||
     ! python3 "$bundle/pve-zsh-setup" "$zsh_mode" "$bundle"; then
   printf 'Optional Zsh setup did not complete. Inspect the reported shell setup before retrying it separately.\n' >&2
  fi
 fi
}
finish_recovery() {
 local restored line bdf ack agent_ready attempt resources inventory_ready
 restored=$(qm config 100) || fail 'Cannot inspect restored VM configuration.'
 printf '\nVM 100 is restored and stopped. Review its disks, network and hardware passthrough before starting it.\n'
 printf '%s\n' "$restored"
 PVE_HOST_BOOTSTRAP_CONFIRMED=1 python3 "$bundle/pve-host-recovery" stage "$bundle" || fail 'PVE host staging stopped; inspect partial state before retrying.'
 while IFS= read -r line; do
  [[ -n $line ]] || continue
  if [[ $line =~ ^hostpci[0-9]+:[[:space:]]*([0-9a-fA-F]{4}:[0-9a-fA-F]{2}:[0-9a-fA-F]{2}\.[0-7])([,]|$) ]]; then
   bdf=${BASH_REMATCH[1],,}
   [[ -L "/sys/bus/pci/devices/$bdf/iommu_group" && -d "/sys/bus/pci/devices/$bdf/iommu_group" ]] || fail "PCI device $bdf lacks a verified IOMMU group; VM remains stopped."
  else
   fail 'A PCI passthrough setting requires manual hardware review; VM remains stopped.'
  fi
 done < <(printf '%s\n' "$restored" | grep -E '^hostpci[0-9]+:' || true)
 printf '\nReview VM hardware, passthrough, identity, the PVE host files, and the backup settings.\n'
 printf 'Starting Rotom uses its production network identity. Backup and maintenance schedules require a later confirmation.\n'
 printf 'Production: confirm the original PVE and Rotom remain offline and the NAS sources are correct.\n'
 printf 'Synthetic rehearsal: confirm isolated networking and synthetic credentials and backup sources.\n'
 read -r -p 'Type START-ROTOM after review, or anything else to stop: ' ack
 [[ $ack == START-ROTOM ]] || fail 'Start deferred; VM remains stopped and disconnected.'
 qm set 100 --onboot 1 --net0 virtio=BC:24:11:97:10:47,bridge=vmbr0
 qm start 100
 inventory_ready=0
 for ((attempt=0; attempt<30; attempt++)); do
  resources=$(pvesh get /cluster/resources --type vm --output-format json) || fail 'Cannot inspect VM inventory after start.'
  if printf '%s' "$resources" | python3 -c 'import json,sys; x=json.load(sys.stdin); sys.exit(not(isinstance(x,list) and len(x)==1 and int(x[0].get("vmid",-1))==100 and x[0].get("status")=="running"))'; then inventory_ready=1; break; fi
  sleep 2
 done
 [[ $inventory_ready == 1 ]] || fail 'VM 100 is not reported running; backup activation has not started.'
 if grep -Eq '^agent: (1|enabled=1)(,|$)' <<<"$restored"; then
  agent_ready=0
  for ((attempt=0; attempt<60; attempt++)); do
   if timeout 5 qm agent 100 ping >/dev/null 2>&1; then agent_ready=1; break; fi
   sleep 5
  done
  [[ $agent_ready == 1 ]] || fail 'Rotom guest agent did not respond; backup activation has not started.'
 fi
 finish_after_boot
}
[[ $(id -u) -eq 0 ]] || fail 'Run as root at the PVE console.'
[[ -t 0 && -t 1 ]] || fail 'An interactive console is required.'
mode=initial
if [[ $# -eq 2 && $1 == --resume ]]; then mode=resume; shift; fi
[[ $# -eq 1 ]] || fail 'Usage: pve-bootstrap [--resume] /path/to/recovery-usb'
bundle=$(realpath -e -- "$1")
[[ -d "$bundle/keys/pve-host" && -d "$bundle/keys/authorized" ]] || fail 'Missing recovery key folders.'
[[ -f "$bundle/pve-ssh-recovery" && ! -L "$bundle/pve-ssh-recovery" ]] || fail 'Missing SSH recovery helper; prepare an updated bundle.'
[[ -f "$bundle/pve-host-recovery" && ! -L "$bundle/pve-host-recovery" ]] || fail 'Missing PVE host recovery helper; prepare an updated bundle.'
for cmd in dpkg-deb sha256sum usermod; do command -v "$cmd" >/dev/null || fail "Missing command $cmd"; done
command -v pveversion >/dev/null || fail 'This is not a Proxmox VE installation.'
pveversion | grep -q '^pve-manager/9\.2\.' || fail 'This draft is limited to tested PVE 9.2 installations'
for cmd in ssh-keygen sshd pveum pvesm pvesh qmrestore python3 timedatectl; do command -v "$cmd" >/dev/null || fail "Missing command $cmd"; done
[[ $(timedatectl show --property=Timezone --value) == America/Los_Angeles ]] || fail 'PVE timezone must be reviewed before restoring the scheduled jobs.'
resources=$(pvesh get /cluster/resources --type vm --output-format json) || fail 'Cannot inspect existing guests'
if [[ $mode == initial ]]; then
 printf '%s' "$resources" | python3 -c 'import json,sys; sys.exit(bool(json.load(sys.stdin)))' || fail 'Existing guests detected; this bootstrap requires an empty host'
else
 printf '%s' "$resources" | python3 -c 'import json,sys; x=json.load(sys.stdin); sys.exit(not(isinstance(x,list) and len(x)==1 and int(x[0].get("vmid",-1))==100 and x[0].get("status")=="stopped"))' || fail 'Resume requires only VM 100, stopped.'
fi
printf '\nDRAFT. This tool changes local users, SSH and PVE storage. Never run against an active production host.\n'
printf 'Hostname: '; hostname -f
ip -brief address
printf 'For production, the former PVE host and VM must be offline before reusing their identities.\n'
printf 'A synthetic rehearsal must be isolated from production and use no production credentials or backup sources.\n'
read -r -p 'Type REBUILD to continue: ' ack
[[ "$ack" == REBUILD ]] || fail 'Cancelled.'
if [[ $mode == resume ]]; then
 PVE_HOST_BOOTSTRAP_CONFIRMED=1 python3 "$bundle/pve-host-recovery" preflight-resume "$bundle" || fail 'PVE host recovery inputs need review.'
 ip -o -4 address show dev vmbr0 | grep -qE '(^|[[:space:]])192\.168\.1\.68/' || fail 'PVE address differs.'
 pvesm status --storage nas-rotom-vm-backup >/dev/null || fail 'VM backup storage is unavailable.'
 source=$(findmnt -rn -M /mnt/pve/nas-rotom-vm-backup -o SOURCE) || fail 'VM backup mount is unavailable.'
 options=$(findmnt -rn -M /mnt/pve/nas-rotom-vm-backup -o OPTIONS) || fail 'Cannot inspect VM backup mount.'
 [[ $source == '192.168.1.70:/Rotom_VM_Backup' && ,$options, == *,vers=4.1,* && ,$options, == *,clientaddr=192.168.1.68,* ]] || fail 'VM backup mount differs.'
 read -r -p 'Type SSH-VERIFIED after testing intended SSH access from separate clients: ' ack
 [[ $ack == SSH-VERIFIED ]] || fail 'SSH verification is still required.'
 finish_recovery
 exit 0
fi
PVE_HOST_BOOTSTRAP_CONFIRMED=1 python3 "$bundle/pve-host-recovery" preflight "$bundle" || fail 'PVE host recovery inputs need review.'
for user in jared fran ai; do
 f="$bundle/keys/authorized/$user/authorized_keys"
 [[ -f $f && ! -L $f && -s $f ]] || fail "Missing $f"
 ssh-keygen -lf "$f" >/dev/null || fail "Invalid authorized_keys for $user"
done
key_stage=$(mktemp -d /run/pve-bootstrap-keys.XXXXXXXX)
host_keys_changing=0
backup=''
cleanup() {
 status=$?
 if (( status != 0 )); then
  printf 'Bootstrap stopped. Keep the console open and inspect any partial changes before continuing.\n' >&2
 fi
 if (( status != 0 && host_keys_changing )); then
  for typ in ecdsa ed25519 rsa; do cp -a -- "$backup/ssh_host_${typ}_key" "$backup/ssh_host_${typ}_key.pub" /etc/ssh/ || true; done
  sshd -t && systemctl reload ssh || true
  printf 'Host-key change failed; attempted rollback from %s. Keep the console open.\n' "$backup" >&2
 fi
 rm -rf -- "$key_stage"
}
trap cleanup EXIT
for typ in ecdsa ed25519 rsa; do
 private="$bundle/keys/pve-host/ssh_host_${typ}_key"
 public="$private.pub"
 [[ -f $private && ! -L $private && -f $public && ! -L $public ]] || fail "Missing $typ host key pair"
 # Stage privately so this also works when the USB uses a FAT filesystem.
 install -m 0600 -- "$private" "$key_stage/ssh_host_${typ}_key"
 derived=$(ssh-keygen -y -f "$key_stage/ssh_host_${typ}_key" 2>/dev/null | awk '{print $1 " " $2}') || fail "Cannot read $typ private host key"
 expected=$(awk 'NR == 1 {print $1 " " $2}' "$public")
 [[ -n $derived && $derived == "$expected" ]] || fail "Host key pair mismatch: $typ"
done
for item in jared:1000 fran:1001 ai:1002; do
 user=${item%:*}; uid=${item#*:}
 if getent passwd "$user" >/dev/null; then
  [[ $(id -u "$user") == "$uid" && $(id -g "$user") == "$uid" && $(getent passwd "$user" | cut -d: -f6) == "/home/$user" && -d /home/$user && ! -L /home/$user && $(stat -c '%u:%g' "/home/$user") == "$uid:$uid" ]] || fail "Existing $user account or home differs"
 else
  ! getent passwd "$uid" >/dev/null || fail "UID $uid is already in use"
  ! getent group "$uid" >/dev/null || fail "GID $uid is already in use"
  [[ ! -e /home/$user && ! -L /home/$user ]] || fail "Existing /home/$user needs review"
 fi
 f="/home/$user/.ssh/authorized_keys"
 [[ ! -L "/home/$user/.ssh" && ! -L "$f" ]] || fail "SSH path for $user is a symlink"
 if [[ -e $f ]]; then
  [[ -f $f && $(stat -c '%u:%g:%a' "$f") == "$uid:$uid:600" ]] || fail "Existing $user authorized_keys ownership or mode differs"
  cmp -s "$f" "$bundle/keys/authorized/$user/authorized_keys" || fail "Existing $user authorized_keys differs; preserve and review"
 fi
 if [[ $user == ai ]]; then
  rollback_dir=/home/ai/rollback
  if [[ -L $rollback_dir || ( -e $rollback_dir && ! -d $rollback_dir ) ]]; then
   fail "AI rollback path is not a real directory: $rollback_dir"
  fi
  if [[ -d $rollback_dir && $(stat -c '%u:%g:%a' -- "$rollback_dir") != "$uid:$uid:700" ]]; then
   fail "Existing AI rollback directory ownership or mode differs: $rollback_dir"
  fi
 fi
done
if [[ -e /etc/sudoers.d/ai || -L /etc/sudoers.d/ai ]]; then
 [[ -f /etc/sudoers.d/ai && ! -L /etc/sudoers.d/ai ]] || fail 'Existing ai sudo policy is not a regular file'
 cmp -s /etc/sudoers.d/ai <(printf 'Defaults:ai timestamp_type=global\nDefaults:ai timestamp_timeout=120\n') || fail 'Existing ai sudo policy differs'
 [[ $(stat -c '%u:%g:%a' /etc/sudoers.d/ai) == 0:0:440 ]] || fail 'Existing ai sudo policy ownership or mode differs'
fi
for user in root jared fran ai; do
 policy=$(sshd -T -C "user=$user,host=localhost,addr=127.0.0.1") || fail "Cannot evaluate SSH policy for $user"
 grep -Fxq 'pubkeyauthentication yes' <<<"$policy" || fail "Public-key SSH is disabled for $user"
 awk '$1=="authorizedkeysfile" {for (i=2;i<=NF;i++) if ($i==".ssh/authorized_keys" || $i=="%h/.ssh/authorized_keys") ok=1} END {exit !ok}' <<<"$policy" || fail "Unexpected SSH authorization path for $user"
 if [[ $user == ai ]]; then
  grep -Fxq 'passwordauthentication yes' <<<"$policy" || fail 'ai password SSH policy differs'
  grep -Fxq 'kbdinteractiveauthentication no' <<<"$policy" || fail 'ai keyboard-interactive policy differs'
  grep -Fxq 'authenticationmethods any' <<<"$policy" || fail 'ai authentication methods differ'
 fi
 if [[ $user == root ]]; then
  grep -Fxq 'permitrootlogin yes' <<<"$policy" || fail 'Root SSH login policy differs; review before continuing'
 fi
done
if ! command -v visudo >/dev/null; then
 deb="$bundle/packages/sudo_1.9.16p2-3+deb13u5_amd64.deb"
 [[ -f $deb && ! -L $deb ]] || fail 'Missing the verified sudo package on the USB'
 printf '%s  %s\n' 'fadefd6a81efae46d0fc5ba4299738a7335e53fd19e0c7bff1265b76c04efd50' "$deb" | sha256sum -c --status || fail 'sudo package checksum mismatch'
 [[ $(dpkg --print-architecture) == amd64 ]] || fail 'sudo package requires amd64'
 dpkg -i -- "$deb"
fi
command -v visudo >/dev/null || fail 'sudo installation did not provide visudo'
printf 'Input keys and identity preflight passed.\n'
for item in jared:1000 fran:1001 ai:1002; do
 user=${item%:*}; uid=${item#*:}
 if ! getent passwd "$user" >/dev/null; then
  if [[ $user == ai ]]; then groups=sudo; else groups=sudo,users,systemd-journal; fi
  useradd -m -U -u "$uid" -s /bin/bash -G "$groups" "$user"
 fi
 if [[ $(passwd -S "$user" | awk '{print $2}') != P ]]; then
  printf 'Set the password for %s interactively.\n' "$user"
  passwd "$user"
 fi
 [[ $(id -g "$user") == "$uid" ]] || fail "$user primary group differs"
 chmod 0700 "/home/$user"
 if [[ $user == ai ]]; then groups=sudo; else groups=sudo,users,systemd-journal; fi
 usermod -a -G "$groups" "$user"
 if [[ $user == ai ]]; then
  ensure_ai_rollback_directory /home/ai/rollback "$uid" "$uid"
 fi
 install -d -m 0700 -o "$user" -g "$user" "/home/$user/.ssh"
 install -m 0600 -o "$user" -g "$user" -- "$bundle/keys/authorized/$user/authorized_keys" "/home/$user/.ssh/authorized_keys"
done
sudoers=$(mktemp /etc/sudoers.d/.pve-bootstrap.XXXXXXXX)
printf 'Defaults:ai timestamp_type=global\nDefaults:ai timestamp_timeout=120\n' >"$sudoers"
chmod 0440 "$sudoers"
visudo -cf "$sudoers" >/dev/null || fail 'Invalid ai sudo policy'
if [[ -e /etc/sudoers.d/ai ]]; then
 cmp -s "$sudoers" /etc/sudoers.d/ai || fail 'Existing ai sudoers differs'
 rm -- "$sudoers"
else
 mv -- "$sudoers" /etc/sudoers.d/ai
fi
for user in jared fran; do
 if ! pveum user list --output-format json | python3 -c 'import json,sys; n=sys.argv[1]+"@pam"; sys.exit(not any(x.get("userid")==n for x in json.load(sys.stdin)))' "$user"; then
  pveum user add "$user@pam"
 fi
 pveum acl modify / --users "$user@pam" --roles Administrator --propagate 1
done
# Retain a root-only copy of the fresh installation's host keys for rollback.
backup=$(mktemp -d /root/pve-bootstrap-ssh.XXXXXXXX)
for typ in ecdsa ed25519 rsa; do
 for suffix in '' .pub; do
  f="/etc/ssh/ssh_host_${typ}_key${suffix}"
  [[ -f $f && ! -L $f ]] || fail "Unexpected host key path $f"
  cp -a -- "$f" "$backup/"
 done
done
PVE_SSH_BOOTSTRAP_CONFIRMED=1 python3 "$bundle/pve-ssh-recovery" "$bundle" "$backup/root-ssh" || fail "Root SSH recovery stopped; inspect $backup/root-ssh before retrying"
host_keys_changing=1
for typ in ecdsa ed25519 rsa; do
 install -o root -g root -m 0600 -- "$key_stage/ssh_host_${typ}_key" "/etc/ssh/ssh_host_${typ}_key"
 install -o root -g root -m 0644 -- "$bundle/keys/pve-host/ssh_host_${typ}_key.pub" "/etc/ssh/ssh_host_${typ}_key.pub"
done
if ! sshd -t; then
 for typ in ecdsa ed25519 rsa; do cp -a -- "$backup/ssh_host_${typ}_key" "$backup/ssh_host_${typ}_key.pub" /etc/ssh/; done
 fail "sshd validation failed; prior host keys restored from $backup"
fi
systemctl reload ssh
host_keys_changing=0
printf 'SSH host keys installed; previous fresh keys saved in %s.\n' "$backup"
printf 'Verify SSH access from a separate client before closing this console.\n'
read -r -p 'Type SSH-VERIFIED after testing Jared, Fran, ai and intended root access: ' ack
[[ $ack == SSH-VERIFIED ]] || fail 'SSH verification is still required.'
printf '\nChoose the Rotom VM archive source.\n'
ip -brief address
ip -o -4 address show dev vmbr0 | grep -qE '(^|[[:space:]])192\.168\.1\.68/' || fail 'PVE must first have the documented NAS-authorized address 192.168.1.68'
read -r -p 'Enter NAS or LOCAL: ' archive_source
restore_arg=''
if [[ $archive_source == NAS ]]; then
 timeout 10 ping -c 1 -W 3 192.168.1.70 >/dev/null || fail 'NAS is not reachable; choose LOCAL only if a verified archive is available'
 storage_inventory=$(pvesh get /storage --output-format json) || fail 'Cannot inspect PVE storage configuration'
 if printf '%s' "$storage_inventory" | python3 -c 'import json,sys; sys.exit(not any(x.get("storage")=="nas-rotom-vm-backup" for x in json.load(sys.stdin)))'; then
  pvesh get /storage/nas-rotom-vm-backup --output-format json | python3 -c 'import json,sys; x=json.load(sys.stdin); sys.exit(not(x.get("type")=="nfs" and x.get("server")=="192.168.1.70" and x.get("export")=="/Rotom_VM_Backup" and x.get("options")=="vers=4.1" and x.get("content")=="backup"))' || fail 'Existing storage differs from the documented NAS contract'
 else
  printf 'The next step adds the documented NFS storage definition.\n'
  read -r -p 'Type ADD-STORAGE to add it: ' ack
  [[ $ack == ADD-STORAGE ]] || fail 'Storage setup deferred.'
  mountdir=/mnt/pve/nas-rotom-vm-backup
  [[ ! -L $mountdir ]] || fail 'NAS mountpoint is a symlink'
  if [[ -e $mountdir ]]; then
   [[ -d $mountdir ]] || fail 'NAS mountpoint is not a directory'
   mountpoint -q "$mountdir" && fail 'Unexpected existing mount at NAS mountpoint'
   [[ -z $(find "$mountdir" -mindepth 1 -maxdepth 1 -print -quit) ]] || fail 'NAS mountpoint contains local files; preserve and inspect them'
  else
   install -d -m 0755 "$mountdir"
  fi
  pvesm add nfs nas-rotom-vm-backup --server 192.168.1.70 --export /Rotom_VM_Backup --content backup --options vers=4.1 --create-base-path 0 --create-subdirs 0
 fi
 timeout 60 pvesm status --storage nas-rotom-vm-backup >/dev/null || fail 'Cannot activate the documented NAS storage'
 mountdir=/mnt/pve/nas-rotom-vm-backup
 source=$(findmnt -rn -M "$mountdir" -o SOURCE) || fail 'NAS mount is not active at the expected path'
 fstype=$(findmnt -rn -M "$mountdir" -o FSTYPE) || fail 'Cannot inspect NAS filesystem type'
 options=$(findmnt -rn -M "$mountdir" -o OPTIONS) || fail 'Cannot inspect NAS mount options'
 [[ $source == '192.168.1.70:/Rotom_VM_Backup' && $fstype == nfs4 ]] || fail 'NAS mount source or filesystem differs'
 [[ ,$options, == *,vers=4.1,* ]] || fail 'NAS mount is not NFSv4.1'
 [[ ,$options, == *,clientaddr=192.168.1.68,* ]] || fail 'NAS mount uses an unexpected client address'
 printf '\nAvailable VM backup archives:\n'
 timeout 60 pvesm list nas-rotom-vm-backup --content backup --vmid 100 || fail 'Cannot list the NAS backup storage'
 read -r -p 'Enter the exact storage volume ID to restore (or leave empty to stop): ' archive
 [[ $archive == nas-rotom-vm-backup:backup/vzdump-qemu-100-*.vma.zst ]] || fail 'Not an expected VM 100 archive'
 timeout 60 pvesm list nas-rotom-vm-backup --content backup --vmid 100 | awk '{print $1}' | grep -Fxq -- "$archive" || fail 'Archive not listed by the expected PVE storage'
 path=$(pvesm path "$archive")
 case "$path" in /mnt/pve/nas-rotom-vm-backup/dump/vzdump-qemu-100-*.vma.zst) ;; *) fail 'Unexpected archive path' ;; esac
 [[ -f $path && ! -L $path ]] || fail 'Archive is not an ordinary file'
 restore_arg=$archive
elif [[ $archive_source == LOCAL ]]; then
 read -r -p 'Full path to the local vzdump-qemu-100-*.vma.zst file: ' path
 [[ $path == /* && $path == */vzdump-qemu-100-*.vma.zst && -f $path && ! -L $path ]] || fail 'Select an exact regular VM 100 .vma.zst archive'
 mount_info=$(findmnt -J -T "$path" -o TARGET,SOURCE,FSTYPE,OPTIONS) || fail 'Cannot identify the local backup drive'
 printf '%s' "$mount_info" | python3 -c 'import json,os,sys; x=json.load(sys.stdin)["filesystems"]; p=os.path.abspath(sys.argv[1]); s=x[0].get("source","") if len(x)==1 else ""; sys.exit(not(len(x)==1 and os.path.realpath(p)==p and os.path.commonpath((p,x[0].get("target","/")))==x[0].get("target","/") and s.startswith("/dev/") and not s.startswith(("/dev/mapper/","/dev/dm-")) and x[0].get("fstype") in ("ext2","ext3","ext4","xfs","btrfs") and "ro" in x[0].get("options","").split(",")))' "$path" || fail 'Local VM archive must be on a read-only local Linux partition, not an LVM volume'
 archive=$path
 restore_arg=$path
else
 fail 'Enter NAS or LOCAL.'
fi
resources=$(pvesh get /cluster/resources --type vm --output-format json) || fail 'Cannot inspect guest inventory'
printf '%s' "$resources" | python3 -c 'import json,sys; sys.exit(any(int(x.get("vmid",-1))==100 for x in json.load(sys.stdin)))' || fail 'VMID 100 already exists; preserve and inspect it'
if [[ $archive_source == NAS ]]; then
 config=$(pvesm extractconfig "$archive") || fail 'Cannot read archived VM configuration'
else
 config=$(zstd -dc -- "$path" | vma config -) || fail 'Cannot read local archived VM configuration'
fi
netlines=$(printf '%s\n' "$config" | grep -E '^net[0-9]+:' || true)
[[ $netlines == 'net0: virtio=BC:24:11:97:10:47,bridge=vmbr0' ]] || fail 'Archived NIC differs from the documented isolation command; inspect manually'
printf '%s\n' "$config" | grep -E '^(scsi[0-9]+|efidisk[0-9]+|memory|onboot|net[0-9]+):'
printf '\nAvailable destination storage:\n'
pvesm status
read -r -p 'Enter the destination storage ID for the restored VM: ' target
[[ $target =~ ^[A-Za-z0-9][A-Za-z0-9_.-]*$ && $target != nas-rotom-vm-backup ]] || fail 'Invalid or disallowed destination storage'
pvesm status --storage "$target" >/dev/null || fail 'Destination storage unavailable'
status=$(pvesh get "/nodes/$(hostname -s)/storage/$target/status" --output-format json) || fail 'Cannot inspect destination capacity'
required=$(printf '%s\n' "$config" | python3 -c 'import re,sys; lines=[x for x in sys.stdin if re.match(r"^(?:scsi|sata|virtio|ide|efidisk|tpmstate)\d+:",x) and "media=cdrom" not in x and "none,media=" not in x]; sizes=[re.search(r"(?:^|,)size=(\d+(?:\.\d+)?)([KMGT])(?:,|\s|$)",x) for x in lines]; sys.exit(1) if not sizes or any(x is None for x in sizes) else None; print(int(sum(float(x.group(1))*1024**{"K":1,"M":2,"G":3,"T":4}[x.group(2)] for x in sizes)*1.05))') || fail 'Cannot determine sizes for every archived disk'
[[ $required -gt 0 ]] || fail 'Cannot determine required disk size from archive'
printf '%s' "$status" | python3 -c 'import json,sys; x=json.load(sys.stdin); need=int(sys.argv[1]); sys.exit(not(x.get("active") and "images" in x.get("content","").split(",") and int(x.get("avail",0))>=need))' "$required" || fail 'Destination does not support VM images or lacks conservative free capacity'
printf 'The selected archive will be fully read to verify it, then VM 100 will be restored on %s.\n' "$target"
read -r -p 'Type RESTORE to verify and restore: ' ack
[[ $ack == RESTORE ]] || fail 'Restore deferred.'
command -v zstd >/dev/null && command -v vma >/dev/null || fail 'Missing archive verification tools'
zstd -dc -- "$path" | vma verify -
qmrestore "$restore_arg" 100 --storage "$target" --start 0
qm set 100 --onboot 0
qm set 100 --net0 virtio=BC:24:11:97:10:47,bridge=vmbr0,link_down=1
[[ $(qm status 100) == "status: stopped" ]] || fail 'Restored VM is unexpectedly running'
restored=$(qm config 100)
grep -Fxq 'onboot: 0' <<<"$restored" || fail 'Cannot verify VM autostart is disabled'
grep -Fxq 'net0: virtio=BC:24:11:97:10:47,bridge=vmbr0,link_down=1' <<<"$restored" || fail 'Cannot verify VM network isolation'
finish_recovery
