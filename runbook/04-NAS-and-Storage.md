# 04 - Rotom NAS and Storage Architecture

<a id="8-outstanding--needs-verification"></a>

**Documentation set:** Rotom Support
**Document role:** Canonical source for NAS exports, NFS mounts, storage layout, automount behavior, and storage contracts
**Hosts:** PVE hypervisor `pve`, Debian VM `rotom`, and UniFi UNAS 2  
**Baseline verified:** Mixed evidence dates; see section-level evidence notes  
**Documentation updated:** 2026-12-18 — Record verified NFSv4.1 recovery state
**Related canonical sources:** `01-Rotom-Server-Inventory.md`, `02-Docker-Services.md`, `05-Backup-and-Restore.md`, `07-Users-and-Permissions.md`, `08-Rotom-Directory-Tree.txt`  
**Index:** [01-Rotom-Server-Inventory.md](01-Rotom-Server-Inventory.md)  
**Maintenance rules:** [00 — RS maintenance contract](00-Rotom-Change-Log.md#current-documentation-maintenance-rules)

**Protected dated history:** [09 — RS change history](09-RS-Change-History.md#change-history)

## Navigation and Authority

- Use the task router and mount-recovery procedure below for an incident. Its current inputs link to the storage reference; review the applicable contract before action.
- Treat recovery-critical historical artifacts as evidence, not as current mount or ownership instructions.
- Use **Recovery-Critical Historical Artifacts** only after reconciling it with the current three-mount contract, current identity data in document 07, and read-only live evidence.
- Review **Outstanding / Needs Verification** before changing NAS metadata, exports, automounts, or protection assumptions.
- This file owns NAS/NFS and storage contracts; backup retention and restore proof are canonical in document 05, while account and ACL policy are canonical in document 07.

## Start by Task or Symptom

- For an unavailable configured NFS path, inactive generated mount/automount, exact-source mismatch, or NAS-backed application dependency failure, use the procedure immediately below.
- For timer or retry-service scheduling behavior, follow [document 06](06-Maintenance-and-Automation.md#investigate-a-failed-timer-or-automation).
- For repository or restore work after storage is ready, follow [document 05](05-Backup-and-Restore.md#start-by-task-or-symptom).

## Diagnose and Recover a Configured NAS Mount

### 1. Outcome

Restore one existing Rotom NFS contract to its documented source without editing storage configuration or writing test data. When the Libraries mount caused eligible Docker startup failures, run the installed helper so it recovers only covered containers with a recorded NAS/mount failure signature. Seafile owns its separate Cloud startup behavior through `rotom-seafile.service`; do not substitute the Libraries helper for it.

### 2. Use this runbook when

- a current `/mnt/nas-*` path is not an active NFS mount;
- a systemd `.mount` unit failed during boot or transient NAS/network unavailability;
- a covered Libraries-mount-backed container, including Caddy, is stopped with a NAS mount startup error;
- an automount exists but the underlying NFS mount is not active when required.
- the exact active Libraries NFS filesystem unexpectedly reports read-only and blocks a write-dependent media import.

Do **not** use this runbook to:

- add, remove, or rename an export or mount;
- change NAS ownership, permissions, ACLs, snapshots, or share policy;
- repair PVE backup mounts;
- unmount storage used by running containers;
- create files as a write test;
- restart Docker globally.

### 3. Impact and authorization

Read-only commands do not intentionally change configuration. Accessing an automounted path or starting its `.mount` unit activates the existing NFS connection and is a live-state change, although it does not alter the mount contract.

The installed `rotom-nas-docker-recovery.service` validates the exact configured `/mnt/nas-libraries` NFS source and `games/`, then considers Caddy before checking the remaining required `movies/`, `shows/`, `torrents/`, `documents/paperless/`, `audiobooks/`, and `.rotom-qbt-media-ready/` paths and considering `qbittorrentvpn`, `radarr`, `sonarr`, `jellyfin`, `romm`, `paperless`, and `audiobookshelf`. Caddy's only NAS bind is the read-only Games path; recovering it first avoids coupling all public routes to unrelated Libraries directories. The retired `nginx-proxy-manager` container is no longer a recovery target. The helper starts a stopped covered container only when its restart policy is `unless-stopped` or `always` and its recorded error matches a NAS/mount startup failure. It leaves running, intentionally stopped, absent, and unrelated containers unchanged. The enabled oneshot retries a failed mount check after 30 seconds; Docker's restart policy did not retry Caddy's observed pre-start mount failure on 2026-12-16.

### 4. Canonical current-state inputs

| Mount | systemd mount unit | Current role |
|---|---|---|
| `/mnt/nas-rotom-restic-backup` | `mnt-nas\x2drotom\x2drestic\x2dbackup.mount` | Rotom Restic repository storage |
| `/mnt/nas-libraries` | `mnt-nas\x2dlibraries.mount` | Libraries, torrents, games, and Paperless media |
| `/mnt/nas-cloud` | `mnt-nas\x2dcloud.mount` | Seafile library payload and readiness sentinel |

The three Rotom mounts use NFSv4.1 systemd automounts. Verify their exact sources below and through `findmnt --fstab`. PVE backup mounts have separate contracts in [PVE Backup Storage](#3-pve-backup-storage).

Dated mount-failure and reboot outcomes are retained under [Recovery-Critical Historical Artifacts](#7-recovery-critical-historical-artifacts). They establish prior recovery evidence, not the present mount state. Verify the exact active source, both unit layers, and read/write semantics before a write-dependent action.

### 5. Read-only preflight

Do not begin by listing every mount path; that would activate all configured automounts. Inspect configuration and current activation first.

**Read-only**

```bash
findmnt --fstab -t nfs,nfs4 -o TARGET,SOURCE,FSTYPE,OPTIONS
findmnt -rn -t nfs,nfs4 -o TARGET,SOURCE,FSTYPE,OPTIONS
systemctl list-units --type=automount --all --no-pager
systemctl --failed --no-pager
sudo docker ps -a \
  --format 'table {{.Names}}\t{{.Status}}'
```

For one exact target—Libraries in this example—inspect its units and consumers:

**Read-only**

```bash
systemctl status 'mnt-nas\x2dlibraries.automount' \
  'mnt-nas\x2dlibraries.mount' \
  --no-pager
sudo journalctl -u 'mnt-nas\x2dlibraries.mount' -n 100 --no-pager
findmnt -M /mnt/nas-libraries -o TARGET,SOURCE,FSTYPE,OPTIONS
sudo docker inspect caddy \
  --format 'status={{.State.Status}} error={{.State.Error}} restart={{.HostConfig.RestartPolicy.Name}}'
sudo docker ps -a \
  --filter name='^/caddy$' \
  --filter name='qbittorrentvpn' \
  --filter name='radarr' \
  --filter name='sonarr' \
  --filter name='jellyfin' \
  --filter name='romm' \
  --filter name='paperless' \
  --filter name='audiobookshelf' \
  --format 'table {{.Names}}\t{{.Status}}'
```

If `findmnt -M` reports only an `autofs` layer or no NFS filesystem, the NFS mount is not yet active. Do not treat the visible local mountpoint directory as proof that NAS data is available. For the Cloud contract, inspect `rotom-seafile.service` too; its read-only preflight activates `/mnt/nas-cloud/seafile-data`, then its guard retries safely when the exact export is unavailable or unsuitable.

### 6. Stop conditions

Stop before recovery if:

- the target is not one of the three current guest NFS contracts;
- `findmnt --fstab` shows a different source or options from document 04;
- the target is mounted from an unexpected source;
- an active write, backup, or other operation requires a stable filesystem before an exact-source read/write remount;
- NAS address `192.168.1.70` is unreachable because of a broader network incident;
- an unmount would be required while a container, backup, or process uses the filesystem;
- local data may have been written beneath an inactive mountpoint;
- mount recovery requires changing `fstab`, export policy, ownership, permissions, or ACLs;
- a container is stopped without a NAS/mount failure signature;
- Restic or another writer is active against the affected filesystem.

### 7. Procedure

#### Recover one configured mount

If both the Libraries automount and NFS mount are inactive, reset only their failed state, arm the existing automount, and start the exact configured mount.

**Changes Rotom**

```bash
sudo systemctl reset-failed \
  'mnt-nas\x2dlibraries.automount' \
  'mnt-nas\x2dlibraries.mount'
sudo systemctl start 'mnt-nas\x2dlibraries.automount'
sudo systemctl start 'mnt-nas\x2dlibraries.mount'
```

If the NFS mount is already active but its automount is failed or inactive, do not unmount the working filesystem. Reset and start only the automount:

**Changes Rotom**

```bash
sudo systemctl reset-failed 'mnt-nas\x2dlibraries.automount'
sudo systemctl start 'mnt-nas\x2dlibraries.automount'
```

If systemd refuses to arm the automount while the NFS mount is active, stop. Do not unmount a filesystem with running consumers merely to clear the unit state.

#### Restore read/write access to an exact active Libraries mount

Use this branch only when `findmnt --fstab` and the active NFS mount show the exact documented Libraries source, the configured mount options do not request read-only access, and the active mount alone reports `ro`. Preserve the pre-remount `findmnt` result and ensure no active write or backup operation needs the current filesystem state. Do not use this branch for a wrong source, an unavailable NAS, or an NFS export known to be read-only.

**Changes Rotom**

```bash
sudo mount -o remount,rw /mnt/nas-libraries
```

If the command fails or the resulting NFS mount still reports `ro`, stop. Do not retry by unmounting a live filesystem or by changing `fstab`, NAS export settings, ownership, permissions, or ACLs without separately scoped authorization.

**Read-only**

```bash
findmnt -M /mnt/nas-libraries -t nfs,nfs4 \
  -o TARGET,SOURCE,FSTYPE,OPTIONS
```

The target must resolve to the exact Libraries NFS source from `findmnt --fstab`. If it does not, stop.

Verify required directories without creating anything:

**Read-only; may activate an existing automount**

```bash
sudo test -d /mnt/nas-libraries/games
sudo test -d /mnt/nas-libraries/movies
sudo test -d /mnt/nas-libraries/shows
sudo test -d /mnt/nas-libraries/torrents
sudo test -d /mnt/nas-libraries/documents/paperless
sudo test -d /mnt/nas-libraries/audiobooks
sudo test -d /mnt/nas-libraries/.rotom-qbt-media-ready
sudo stat -c '%u:%g %a %n' \
  /mnt/nas-libraries \
  /mnt/nas-libraries/games \
  /mnt/nas-libraries/movies \
  /mnt/nas-libraries/shows \
  /mnt/nas-libraries/torrents \
  /mnt/nas-libraries/documents/paperless \
  /mnt/nas-libraries/audiobooks \
  /mnt/nas-libraries/.rotom-qbt-media-ready
```

#### Recover eligible Libraries-mount-backed containers

Run the installed helper only after the Libraries mount and required directories pass. Because the oneshot unit uses `RemainAfterExit=yes`, use `restart` to execute a fresh check.

**Changes Rotom**

```bash
sudo systemctl restart rotom-nas-docker-recovery.service
```

The helper may start only the covered containers that meet its restart-policy and recorded-error gates. It must not start intentionally stopped containers without a qualifying NAS error.

#### Observe or recover the Cloud contract for Seafile

Do not use the Libraries helper or start Seafile containers directly. The enabled `rotom-seafile.service` activates the existing Cloud automount with a read-only directory check, validates the exact export, `.rotom-seafile-ready` sentinel, `seafile-data` directory, and writeability, then retries every 30 seconds for up to 15 minutes on guard failure. Inspect its state and the exact mount; this does not write application or NAS data.

**Read-only; may activate an existing automount**

```bash
systemctl status rotom-seafile.service \
  'mnt-nas\x2dcloud.automount' \
  'mnt-nas\x2dcloud.mount' \
  --no-pager
findmnt -M /mnt/nas-cloud -t nfs,nfs4 \
  -o TARGET,SOURCE,FSTYPE,OPTIONS
```

If the service is retrying, leave it to perform its bounded recovery. Stop and investigate the NAS/export rather than weakening the guard if retries are exhausted, the source is wrong, the mount is read-only, the sentinel/data directory is missing, or Seafile's post-start health check fails. Once the exact mount is active read/write, service-specific verification belongs to document 02.

### 8. Verification

**Read-only**

```bash
findmnt -M /mnt/nas-libraries -t nfs,nfs4 \
  -o TARGET,SOURCE,FSTYPE,OPTIONS
systemctl is-active 'mnt-nas\x2dlibraries.automount' \
  'mnt-nas\x2dlibraries.mount' \
  rotom-nas-docker-recovery.service
sudo journalctl -u rotom-nas-docker-recovery.service -n 120 --no-pager
sudo docker ps -a \
  --filter name='^/caddy$' \
  --filter name='qbittorrentvpn' \
  --filter name='radarr' \
  --filter name='sonarr' \
  --filter name='jellyfin' \
  --filter name='romm' \
  --filter name='paperless' \
  --filter name='audiobookshelf' \
  --format 'table {{.Names}}\t{{.Status}}'
systemctl --failed --no-pager
```

Success requires the exact NFS source, its automount, and read/write semantics to be active, the helper to complete successfully when it was needed, already-running containers to remain running, and only eligible NAS-failed containers to be recovered. Application-specific health and HTTP checks from documents 02/03 must also pass for every container the helper starts. For Caddy, verify healthy container state, listeners on ports 80/443, trusted local-SNI HTTPS for `rotom.casa`, and the expected HTTP-to-HTTPS redirect; a Rotom-local public-address probe is not an independent off-network check. An active mount with an inactive or failed automount is usable but remains degraded and is not complete recovery.

For the Cloud mount, success also requires `rotom-seafile.service` active, healthy Seafile, MariaDB, and Redis containers, and the expected `302` sign-in response from the direct listener and local-SNI route; document 02 owns those checks. For another non-Libraries mount, success is the exact NFS source plus the service-specific verification from its canonical reference. Do not run the Libraries recovery helper merely because another current mount was activated.

### 9. Rollback or recovery

Starting an existing mount has no configuration rollback. Do not unmount it automatically after recovery, especially when consumers may have resumed.

If the mount is wrong, read-only, unstable, or backed by an unexpected source, stop consumers safely under a separately scoped incident procedure before any unmount. Preserve journal and `findmnt` evidence. Never delete files from the local mountpoint or NAS to “clear” a mount failure.

If the helper starts a container that then fails application verification, leave the mount intact and troubleshoot that container. Do not stop all Docker workloads or change NAS data as a blanket rollback.

### 10. Troubleshooting branches

- **Automount active, NFS inactive:** start the exact `.mount` unit, then verify its source.
- **After a UniFi Drive update or NFS version change:** compare the NAS export table, configured source, and live negotiated mount version before touching a consumer. A mounted root or a progress line alone cannot verify file access or backup finalization. If the server has no exports, restore the existing share rules through the UniFi console under separate authorization. For NFSv4.1, use the client-visible short paths in this document even when NFSv3 discovery lists longer server paths.
- **Mount unit reports `Network is unreachable`:** diagnose NAS/LAN reachability; do not edit the export or `fstab` first.
- **Mount active but unexpectedly read-only:** preserve `findmnt --fstab` and active-mount evidence. If the exact documented source is active and no write/backup operation is in progress, use the read/write-remount branch; otherwise stop and investigate NAS/export state.
- **Mount active, required Libraries directory missing:** stop. This is a storage-layout or wrong-source incident.
- **Container stopped with a qualifying mount error:** run the targeted helper after mount verification.
- **Container stopped without a mount error:** leave it stopped and use its service runbook.
- **Backup mount unavailable:** do not run the Libraries helper; use the backup runbook after restoring the exact backup mount.
- **Unexpected local files beneath a mountpoint:** stop and preserve them. Do not mount over, move, merge, or delete them without a separate reconciliation plan.

### 11. Evidence to retain

Record the exact target, configured source, observed source, mount unit state, error text, consumer state before and after, helper result, and application verification. Do not record NAS credentials or protected application inputs.

### 12. Related documentation

- [04-NAS and Storage](04-NAS-and-Storage.md)
- [02-Docker Services](02-Docker-Services.md)
- [06-Maintenance and Automation](06-Maintenance-and-Automation.md)
- [Rotom Restic Backup](05-Backup-and-Restore.md#run-and-verify-rotom-restic-backup)

### 13. Maintenance notes

Revalidate this runbook whenever a mount/export, systemd unit, required directory, recovery-helper target list, container restart policy, or NAS-dependent service changes.


<a id="1-current-storage-and-recovery-policy"></a>

## Current Storage and Recovery Policy

**Evidence dates:** guest contract retirements and Libraries layout, 2026-10-20; Cloud contract and reboot verification, 2026-11-08; Audiobookshelf path, 2026-12-07.

Rotom uses three read/write NFSv4.1 systemd automounts, verified 2026-12-18:

| NAS export | Guest mount | Root contract | Use |
|---|---|---|---|
| `192.168.1.70:/Libraries` | `/mnt/nas-libraries` | `988:5000`; current descendants use Libraries identity | Authoritative Libraries payload and Paperless media |
| `192.168.1.70:/Rotom_Restic_Backup` | `/mnt/nas-rotom-restic-backup` | root-protected repository boundary | Rotom Restic Backup |
| `192.168.1.70:/Cloud` | `/mnt/nas-cloud` | Observed `988:988`, mode `0770` (2026-12-08); `seafile-data` root `0:0`, mode `0700`. VM-local Platform identity `997:5002` does not establish NAS-root ownership | Seafile library payload and readiness sentinel |

The fstab options explicitly pin `vers=4.1` and use `_netdev`, `nofail`, `x-systemd.automount`, and `x-systemd.mount-timeout=30s`. Verify the exact source and live options rather than reconstructing an entry from this summary.

On 2026-10-20, the unused Game Servers, Smart Home, and Hosted Websites contracts were retired after Jared reported deletion of their NAS drives. Their fstab entries, generated units, and verified-empty local mountpoint directories were removed; no running container used those paths. The 2026-11-08 Cloud contract is the third current guest automount. After its corrected Seafile startup configuration, a reboot verified the Cloud automount and mount active at the exact NFSv3 source read/write, followed by healthy Seafile service and proxy checks. Accessing an automount can activate it; use the command labels in the runbook above.

<a id="2-libraries-storage-contract"></a>

## Libraries Storage Contract

`/mnt/nas-libraries` is the sole active Libraries guest contract. Its required current paths are:

- `games/`, `movies/`, and `shows/` as root-level authoritative content.
- `torrents/` plus the qBittorrent readiness sentinel.
- `documents/paperless/` for authoritative Paperless media.
- `audiobooks/` for authoritative Audiobookshelf media, owned by `127:5000`, mode `2770`.

Jellyfin receives separate non-creating binds for the three media roots while retaining `/data/library/{games,movies,shows}` internally: `movies/` and `shows/` are writable, and `games/` is read-only. RomM receives `games/` read-only at `/romm/library` plus its only writable exception: the nested non-creating `games/roms` bind at `/romm/library/roms` for browser uploads. Radarr and Sonarr retain the broad `/media` bind and use `/media/movies` and `/media/shows` as their application roots. Paperless retains `/usr/src/paperless/media` internally. Audiobookshelf receives the non-creating writable `audiobooks/` bind at `/audiobooks`; its database and metadata remain VM-local under `/srv/rotom/appdata/libraries/audiobookshelf`.

Compose uses non-creating binds where a missing source would risk local shadow directories. The recovery helper fails closed when the exact NFS filesystem, automount state, required directories, or sentinel is wrong. Verify numeric ownership and write access separately before an application write; the helper does not check those properties.

At boot, Docker may request Libraries before the NAS is reachable. The enabled recovery helper resets failed generated units, arms `mnt-nas\x2dlibraries.automount`, mounts the exact export, verifies it, and conditionally recovers eligible containers. The prior verified path required the helper's configured retry approximately thirty seconds later. After the Libraries-layout reboot on 2026-10-20, the exact export returned read/write, both generated unit layers were active, and the helper completed with `Result=success` and exit zero against the new layout.

<a id="3-pve-backup-storage"></a>

## PVE Backup Storage

PVE uses two read/write NFSv4.1 backup mounts, verified 2026-12-18:

- `192.168.1.70:/PVE_Restic_Backup` at `/mnt/nas-pve-restic-backup`, containing repository `pve-restic-backup`.
- `192.168.1.70:/Rotom_VM_Backup` as PVE storage `nas-rotom-vm-backup` at `/mnt/pve/nas-rotom-vm-backup`, with content type `backup`.

The 2026-12-18 UniFi Drive screenshots show the following NFS connection rules. Each listed share has read/write permission and the UI displays squash mode **Isolated**. The configured maximum protocol version is NFSv4.1 and security is `AUTH_SYS`.

| UniFi hostname or IP | Shared drives | NFS write mode |
|---|---|---|
| `192.168.1.68` | `PVE_Restic_Backup`, `Rotom_VM_Backup` | sync |
| `192.168.1.69` | `Cloud`, `Libraries` | async |
| `rotom.casa` | `Rotom_Restic_Backup` | sync |

**Verified 2026-12-18:** On the UNAS, `getent ahostsv4 rotom.casa` returned `192.168.1.69`. The server's `/var/lib/nfs/etab` listed the two PVE backup shares for `192.168.1.68` as read/write, sync, `sec=sys`, `no_root_squash`, and `no_all_squash`. It listed Rotom Restic for `192.168.1.69` with the same settings, and Cloud and Libraries for `192.168.1.69` as read/write, async, `sec=sys`, `no_root_squash`, and `no_all_squash`. The kernel export cache showed entries for both guest application shares, Rotom Restic, and Rotom VM Backup; PVE Restic was absent from that cache output. Both PVE mounts and all three Rotom mounts reported read/write NFSv4.1 with their expected client addresses. This evidence supports the configured mappings but does not establish a live kernel-cache match for PVE Restic.

Verify hostname resolution and the effective export policy on the NAS before relying on a rule during recovery. Preserve the intended host restrictions and squash settings when restoring UniFi Drive configuration.

PVE does not mount Rotom guest application shares. The Restic mount is an `/etc/fstab` systemd automount. Proxmox manages `nas-rotom-vm-backup` in `/etc/pve/storage.cfg` with `export /Rotom_VM_Backup` and `options vers=4.1`. [Document 05](05-Backup-and-Restore.md#start-by-task-or-symptom) owns backup scope, retention, verification, and restores; [document 06](06-Maintenance-and-Automation.md#1-current-maintenance-and-automation) owns timer/job schedules and activation behavior.

<a id="4-numeric-identity-and-nas-access"></a>

## Numeric Identity and NAS Access

These NFSv4.1 mounts use `sec=sys`. Verify access as the relevant service identity and interpret ownership numerically; a local username displayed for UID or GID `988` does not establish application ownership.

[Document 07 — Current Identity and Access Model](07-Users-and-Permissions.md#1-current-identity-and-access-model) owns the service UID/GID table, application-specific identity exceptions, group policy, and ACL rules. Use those exact identities when checking the storage contracts above; the NAS root identity does not replace the application identity.

Ordinary administrators should not be added to service storage groups merely for convenience. Use the documented service identity or authorized root access for service-specific administration.

<a id="5-protection-boundaries"></a>

## Protection Boundaries

Rotom Restic Backup excludes `/mnt`; NAS-resident Libraries and Seafile library data require NAS-side protection. [Document 05 — NAS-Resident Application Data](05-Backup-and-Restore.md#nas-resident-application-data) owns coverage, retention, recovery-point evidence, and outstanding restore checks; [document 06](06-Maintenance-and-Automation.md#current-maintenance-and-automation) owns schedules. Mount readiness is not proof of recoverability.

The former Game Servers, Smart Home, and Hosted Websites shares were empty service boundaries, not backup copies of their VM-local application state; all three guest contracts were retired on 2026-10-20.

Do not manually reorganize or delete Restic repository internals. Do not change NAS exports, permissions, snapshot policy, or data during a guest-mount recovery unless separately authorized.

<a id="8-outstanding-needs-verification"></a>

## Outstanding / Needs Verification

- NAS-side disposition of guest-retired exports and their data.
- Root-only pre-change recovery-helper copy retention.
- Incident-specific selection and verification of a usable recovery point.

<a id="6-retired-guest-storage-contracts"></a>

## Retired Guest Storage Contracts

The following guest paths are retired and absent: `/mnt/nas-media`, `/mnt/nas-library`, `/mnt/nas-downloaders`, `/mnt/nas-documents`, `/mnt/nas-filesync`, `/mnt/nas-web`, `/mnt/nas-gameserver`, `/mnt/nas-smarthome`, `/mnt/nas-customapps`, `/mnt/nas-apps`, `/mnt/nas-auth`, and `/mnt/nas-shared-drive`.

Guest retirement does not prove NAS-side export or data deletion. The old Media, singular Library, Documents, Filesync, Web, Gameserver, Smarthome, Customapps, and Shared Drive names must not be recreated without current NAS-side evidence and explicit authorization.

The former Downloader read-only bindfs compatibility views are retired. No current container depends on them.

<a id="7-recovery-critical-historical-artifacts"></a>

## Recovery-Critical Historical Artifacts

### Mount recovery evidence

**Observed recovery, 2026-10-22:** the Libraries contract was observed active from its configured NFSv3 source but unexpectedly read-only, despite the `fstab` contract requesting defaults. After the exact source and configured mount options were verified, `mount -o remount,rw /mnt/nas-libraries` restored read/write access without changing `fstab`, NAS export configuration, ownership, or service configuration. Both Libraries systemd unit layers were active afterward. Radarr then successfully imported the previously blocked completed movie. This observation does not replace the normal preflight: verify the exact active source and read/write semantics before every write-dependent action or after a NAS/mount incident.

At the initial 2026-10-15 validation point, the Libraries NFS filesystem was active and healthy but `mnt-nas\x2dlibraries.automount` was inactive with boot result `mount-start-limit-hit`. A controlled repair restored both unit layers, confirmed the exact source, restarted the seven dependent containers, and verified their services. A same-day full reboot then proved the hardened recovery path: early Docker and first-helper attempts briefly failed before NAS reachability, while the helper's configured retry about 30 seconds later re-armed the automount, mounted the exact source, recovered eligible services, and completed successfully. Both generated Libraries units remained active and no systemd units were failed. An active mount with an inactive or failed automount is still degraded and requires targeted recovery.

### Historical raw image and retired layouts

The checksum-verified pre-virtualization raw NVMe image is recorded at:

`/mnt/nas-shared-drive/rotom-bare-metal/jar-25-2026-09-25/rotom-nvme-live-pre-proxmox-2026-09-25.img`

The guest Shared Drive mount is retired, so that path is a historical NAS location rather than a currently accessible guest path. Any access, retention change, or restore requires a separately authorized NAS access method. Preserve the image's recorded size, checksum, partition inspection, and crash-consistent limitation in document 05 and the protected change log.

Historical service-root, mount, export, and directory captures remain available through Git history and dated change-log evidence. They must be reconciled with the [three guest contracts](#1-current-storage-and-recovery-policy), [two PVE backup contracts](#3-pve-backup-storage), and current identity rules before any reconstruction.

<a id="9-related-documentation"></a>

## Related Documentation

- [02 — Docker Services](02-Docker-Services.md)
- [03 — Network and Domains](03-Network-and-Domains.md)
- [05 — Backup and Restore](05-Backup-and-Restore.md)
- [07 — Users and Permissions](07-Users-and-Permissions.md)

## Maintenance and Revalidation Triggers

Follow the canonical [Runbook-First Maintenance Standard](00-Rotom-Change-Log.md#runbook-first-maintenance-standard). Revalidate after an export, fstab entry, mount option, automount unit, ownership, ACL, sentinel, bind source, recovery-helper rule, snapshot policy, repository path, or storage dependency changes.
