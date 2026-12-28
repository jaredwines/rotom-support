# PVE Recovery: Online and USB Methods

<a id="pve-recovery-usb-and-online-methods"></a>

**Artifact class:** Supplementary RS guide; outside the Core Numbered Reference Set

**Status:** Candidate operator-run recovery aid. On 2026-12-18 its synthetic archive restore path and a separate real-archive restore plus isolated Rotom-to-PVE SSH connection were rehearsed. The unmodified expanded script completed one isolated synthetic first run on 2026-12-20. Direct real-archive restore and SSH were rehearsed separately on 2026-12-22. On 2026-12-27 the recovery source's synthetic tests passed for pinned Zsh and Oh My Zsh provisioning for all four PVE administrator accounts, including the `username@pve` terminal title hook. Neither the current Online Recovery flow nor the USB bootstrap has completed a full first run on fresh replacement hardware, so this setup remains untested on a fresh PVE install. The canonical backup and identity boundaries remain in [05](../runbook/05-Backup-and-Restore.md#backup-preservation-rule) and [07](../runbook/07-Users-and-Permissions.md#personal-ssh-file-recovery); the [total-loss guide](PVE-and-Rotom-Total-Loss-Recovery.md#emergency-recovery-path) owns recovery orchestration. This aid does not replace its incident gates.

**Candidate scope, updated 2026-12-27:** The expanded bootstrap restores selected root SSH identity and trust, stages a pinned set of 15 host files, verifies and installs pinned Zsh packages and an official Oh My Zsh snapshot for PVE administrator accounts `root`, `jared`, `fran`, and `ai`, and configures each prompt to set the terminal title to `username@pve`. It checks the PVE Restic repository and offers a final operator confirmation to start VM 100 and activate the reviewed PVE services and backup schedules. It preserves any fresh PVE root authorization while merging saved entries; a fresh empty authorization file is also backed up before saved entries are restored. System SSH configuration and PVE node trust remain review material. PVE service accounts are not changed. It is not a complete byte-for-byte reconstruction. Verify the saved [ONLINE-COMMAND.txt](../internals/tooling/pve-recovery/ONLINE-COMMAND.txt) and the USB's offline copy against the reviewed revision before use; publishing RS does not refresh either copy.

## Start here

Use Online Recovery as the preferred route when the replacement has internet access and you can authenticate to Bitwarden privately. Use USB Recovery when either online prerequisite is unavailable. Both methods run the same candidate bootstrap and keep the same restore and activation gates. NAS remains supported; Online Recovery also accepts the prepared PVE host snapshot from the recovery USB or another local drive. VM archives can come from NAS or a separate data-only drive. Mount local backup media read-only before selecting it; never use the original PVE SSD or put guest backup data on the credential-bearing recovery USB. For the full recovery gates and manual fallback, start with the [surviving-NAS recovery path](PVE-and-Rotom-Total-Loss-Recovery.md#start-here-replacement-pve-with-a-surviving-nas). The recovery USB contains unencrypted credentials; keep it under Jared's control.

1. **Before shutdown:** verify a separate trusted SSH client, installer, exact replacement disk, NAS, backup, capacity, credentials, and offline instructions. The AI assistant runs on Rotom and will be unavailable while it is down. Preserve the original SSD and backup sources.
2. **Install and start:** ensure the original PVE and Rotom cannot return or conflict; install PVE on the verified replacement disk. At the physical console, use Online Recovery when its prerequisites are available; otherwise use the USB Recovery fallback. Follow [Run the recovery bootstrap at the replacement PVE console](#run-the-recovery-bootstrap-at-the-replacement-pve-console).
3. **Restore and review:** verify access for the intended users at `SSH-VERIFIED`, choose `NAS` or `LOCAL` for the VM archive, select the reviewed archive and target, and confirm `RESTORE`. VM 100 is restored stopped, disconnected, and with autostart disabled. Review its disk, NIC, identity, passthrough, IOMMU, host files, and backup settings.
4. **Activate only after the recovery gates pass:** if isolated guest inspection or other Phase 15 checks remain, stop at the prompt and follow the manual [Phase 15 procedure](PVE-and-Rotom-Total-Loss-Recovery.md#phase-15---adapt-hardware-specific-configuration). `START-AND-ACTIVATE` starts the VM on the production network and enables reviewed PVE services and backup schedules. Persistent Restic and weekly maintenance timers may run immediately; retention can remove older backups and maintenance can upgrade packages. Jared's operator-run exception allows the reviewed PVE backup schedules before Phase 20; AI must not change production backup jobs.
5. **Verify:** check real Rotom guest and service health and its existing `ai-pve` SSH connection, then follow the total-loss guide's [Phase 19 acceptance steps](PVE-and-Rotom-Total-Loss-Recovery.md#phase-19---final-reboot-and-acceptance). A running VM or guest-agent reply alone does not establish recovery.

Stop on missing or conflicting inputs, preserve partial state, and do not blindly retry. This guide's detailed steps and the total-loss gates remain required. The complete flow with the real archive on replacement hardware has not been verified.

## Recovery checklist

Use the checkboxes to keep your place. Keep this guide and the [total-loss guide](PVE-and-Rotom-Total-Loss-Recovery.md#start-here-replacement-pve-with-a-surviving-nas) available offline on a separate computer. The AI assistant is unavailable while Rotom is offline.

### Before shutdown

- [ ] Review the full plan. Verify a separate trusted SSH client, save [ONLINE-COMMAND.txt](../internals/tooling/pve-recovery/ONLINE-COMMAND.txt) and its launcher checksum on that device, confirm internet and private Bitwarden access for the preferred route, and keep the USB fallback ready. Confirm NAS access or the verified local source drives and archive paths.
- [ ] Verify the installer and recovery USB. Identify the original SSD and the replacement SSD by model and serial number; preserve the original unchanged.
- [ ] Select a recent Rotom VM backup from NAS or a separate data-only drive; verify its zstd and VMA streams. Confirm the replacement's planned VM storage has enough capacity and headroom. Keep any local source drive read-only and do not use the original PVE SSD.
- [ ] Shut down Rotom and the original PVE only after the plan is approved. Prevent both from returning before reusing their network identities.

### Install and restore

- [ ] Install PVE 9.2 on the verified replacement SSD. Set timezone `America/Los_Angeles`. Only after the originals cannot conflict, configure `vmbr0` with PVE's recorded address, gateway, and DNS as described below.
- [ ] At the replacement PVE's physical root console, run the saved [ONLINE-COMMAND.txt](../internals/tooling/pve-recovery/ONLINE-COMMAND.txt) when internet and Bitwarden are available. Otherwise mount the recovery USB and use the [USB Recovery fallback](#run-the-recovery-bootstrap-at-the-replacement-pve-console). Keep the console open.
- [ ] Follow the prompts in the table below. Confirm the selected source, exact archive and destination's free capacity before restoring.
- [ ] Leave Rotom stopped and disconnected. Review its disks, NIC and identity, PCI/USB passthrough and IOMMU, staged host files, and backup settings. Complete the total-loss guide's [isolation and activation gate](PVE-and-Rotom-Total-Loss-Recovery.md#isolation-and-activation-gate) and [Phase 15 checks](PVE-and-Rotom-Total-Loss-Recovery.md#phase-15---adapt-hardware-specific-configuration).
- [ ] Only after those checks pass, decide whether to activate. Starting Rotom and enabling schedules can run persistent timers immediately; Restic retention can remove old backups and weekly maintenance can upgrade packages.
- [ ] Verify Rotom's guest and services and its existing `ai-pve` SSH connection. Complete the remaining total-loss acceptance checks.

### What to enter when prompted

| Prompt | What to do |
|---|---|
| `REBUILD` | Confirm this is the fresh replacement and the original PVE and Rotom cannot conflict. Enter `REBUILD`; set missing account passwords privately when asked. |
| `SSH-VERIFIED` | From separate trusted clients, test Jared, Fran, `ai`, and intended root access and verify the host fingerprint. Enter `SSH-VERIFIED` only after the tests pass. |
| Source and `ADD-STORAGE` | Enter `NAS` or `LOCAL`. For NAS, if asked, confirm the displayed storage is the reviewed source, then enter `ADD-STORAGE`. For LOCAL, connect a data-only drive mounted read-only and enter the full path to the exact `vzdump-qemu-100-*.vma.zst` file. The script rejects writable, network, symlinked, or unexpected filesystem sources. |
| Archive and destination | For NAS, enter the exact VM 100 archive volume ID from the list. For LOCAL, confirm the exact file path. Then enter the reviewed destination storage ID. Check the recovery point and free capacity; do not use backup storage as the destination. |
| `RESTORE` | After reviewing the archive and destination, enter `RESTORE`. The script verifies the archive and restores VM 100 stopped, with its NIC disconnected and autostart off. |
| `START-AND-ACTIVATE` | Enter this only after the full review and isolation gates pass. It starts Rotom on the production network and enables reviewed schedules. Enter anything else to defer activation. |

**Stop if anything differs or fails.** Keep the console open, record the message, and inspect the partial state using the detailed steps below and the total-loss guide's [troubleshooting and fallback paths](PVE-and-Rotom-Total-Loss-Recovery.md#30-troubleshooting-and-fallback-paths). Do not guess, rerun over a partial VM, overwrite a recovery source, or share passwords and private keys. If isolated guest inspection is still needed, defer activation and follow the manual [Phase 15 procedure](PVE-and-Rotom-Total-Loss-Recovery.md#phase-15---adapt-hardware-specific-configuration).

## Online Recovery

**Preferred when internet and private Bitwarden access are available.** The offline RS copy contains a short checksum-pinned command in [ONLINE-COMMAND.txt](../internals/tooling/pve-recovery/ONLINE-COMMAND.txt). Save that complete file on a separate trusted device before the outage. It checks the launcher's independently saved SHA-256 before running it; the launcher then checks its pinned recovery-source archive before setup. Keep the recovery USB as the offline fallback.

On the fresh PVE 9.2 replacement, with the original PVE and Rotom offline and internet access established, run the saved [ONLINE-COMMAND.txt](../internals/tooling/pve-recovery/ONLINE-COMMAND.txt) as root at the console. It downloads and checks the pinned source and prompts for Bitwarden login without displaying the session key. Then choose the PVE host source: the NAS Restic repository (read-only and without a Restic lock; first confirm no backup writer can run) or the already prepared `pve-restic-staging-c5476883.tar` on the recovery USB or another read-only local Linux drive. For the local choice, mount that drive read-only yourself and enter the archive path. The bootstrap later lets you choose the NAS or a separate read-only local drive for Rotom's VM archive. The online route still needs internet for the pinned source and packages. Its prompts and all recovery and activation gates above still apply.

An earlier full command using a prior recovery-source release was rehearsed with real Bitwarden inputs and verified read-only copies of the PVE Restic repository and Rotom VM archive. It restored the VM stopped and disconnected; the virtual test host then correctly stopped at the missing physical PCI/IOMMU guard. A separate minimal boot of that restored VM authenticated to the isolated test PVE using its existing `former-ai-pve` key. Jared approved a test-only exception to the earlier separate-client SSH checkpoint; Jared's, Fran's, and intended root client logins were not established on that test host. The current shortened launcher and source release passed synthetic checksum and source-selection tests but have not repeated the real-input flow or restored from the new local VM path. Production activation, normal Rotom service health, the real NAS as the test host's direct source, and the complete flow on replacement hardware remain unverified.

## USB Recovery: Prepare the USB while Rotom and Secrets are available

Prepare USB Recovery as the offline fallback for when the Online Recovery prerequisites are unavailable. The prepared USB holds **unencrypted**, owner-authorized copies of the existing PVE SSH host private keys, their public keys, the three users' authorized public keys, and the PVE Restic repository password. The expanded bundle also includes the PVE root SSH private key and additional SSH recovery files. Anyone able to read the USB can copy the private keys and password. Keep the USB under Jared's control. Never commit keys, passwords, or the USB bundle to RS. Rotom's client private key remains in its VM or independent recovery source; it is not installed on PVE.

On Rotom as the authorized account with access to **Rotom Personal Recovery** in Infisical, mount the intended USB and verify the exact mountpoint and device. The builder requires a clean RS checkout, a live authorized Infisical session, and the reviewed Debian 13 amd64 `sudo_1.9.16p2-3+deb13u5_amd64.deb` and `restic_0.18.0-1+b4_amd64.deb`. By default it reads the package from the APT cache; exact alternate sudo and Restic package paths may be passed as the second and third arguments. Its pinned SHA-256 is checked before copying. If the package or personal recovery project is unavailable, stop and obtain the reviewed input; do not substitute a package or credentials silently.

**Credential-sensitive**

```bash
infisical login --interactive --domain https://secrets.rotom.casa
python3 "$(rs path)/internals/tooling/pve-recovery/build-usb-bundle.py" /media/EXACT-USB-MOUNT
```

Replace the mountpoint with the verified USB directory. The builder displays the destination and filesystem and requires `COPY`; it refuses an existing `pve-recovery` directory and destinations inside the RS checkout. It fetches the exact key files without printing their contents, checks the host key pairs, copies the script, this guide, the pinned package, and a tar archive of the clean tracked RS revision, then compares each written file. It does not generate keys. Record the printed RS revision outside the secrets and safely eject the USB. FAT filesystems may not enforce Unix permissions; the USB is intentionally unencrypted.

The prepared physical USB also has a root-level `START-HERE.txt` with the console sequence. Its tracked source is [START-HERE.txt](../internals/tooling/pve-recovery/START-HERE.txt) in the offline RS copy.

Layout:

```text
pve-recovery/
├── pve-bootstrap
├── pve-ssh-recovery               # Candidate guarded root SSH helper
├── pve-host-recovery              # Reviewed host and backup reconstruction
├── README.md
├── rotom-support.tar
├── packages/                      # Pinned sudo and Restic packages
├── keys/
│   ├── pve-host/                  # Existing three SSH host key pairs
│   └── authorized/{jared,fran,ai}/authorized_keys
├── ssh-recovery/                  # Expanded builder; helper restores selected files
│   ├── root/                      # Includes unencrypted root private key
│   ├── jared/                     # Saved client known_hosts
│   ├── system/                    # Saved SSH system configurations
│   └── proxmox/                   # Saved PVE-managed node trust records
└── pve-host-snapshot/             # Added to the prepared USB separately
    ├── README.txt
    ├── pve-restic-staging-c5476883.tar
    └── credentials/pve-restic-repository-password
```

To use the offline RS copy, extract `rotom-support.tar` into a new empty directory and open its `guide/` and `runbook/` paths. Never extract it over an existing checkout.

Rebuild and reverify the USB after SSH key, authorization, script, PVE-version, package, or RS changes. Jared requested restoration of the current root authorization, including its previously flagged entry; identify and verify the intended clients during recovery. The builder creates the base bundle only; it does not automatically add or refresh `pve-host-snapshot/`. The prepared physical USB was separately supplemented with the verified PVE staging snapshot and PVE Restic password on 2026-12-18. The saved PVE Restic password was separately verified to match Rotom’s password at the time of preparation. NAS administration credentials, Infisical decryption inputs, and other private inputs are not included by this preparation.

PVE recovery-media name audit, verified 2026-12-24: The physical 128GB USB is `vfat`, superseding the earlier ext4 observation in the dated history below. The PVE SSH daemon recovery value was reconciled to live PVE and verified by exact decoded Infisical readback. The active bundle was rebuilt after the RS terminology cleanup and verified against its committed source, live PVE authorizations and SSH configuration, and package pins; active filenames and content returned zero legacy-marker matches. Rebuild and verify after any later RS changes. The host-snapshot supplement contains 15 selected service files, all byte-for-byte equal to live PVE, with no account or SSH configuration paths; no rename-driven refresh is needed. Older recovery copies remain preserved until their unique contents are reviewed.

**Current USB status, checked 2026-12-27:** Jared later reported that the 128GB recovery USB was formatted. Rotom currently sees only its system disk and no recovery USB, so its present contents and mount are not verified. Treat it as unprepared; the 2026-12-24 bundle verification above is historical. Rebuild and verify the USB after the current recovery-script and RS changes before relying on it.

## Run the recovery bootstrap at the replacement PVE console

**PVE — Jared executes**

Use a clean PVE 9.2 amd64 installation, a selected blank destination disk, and an independently verified installer. During the PVE installer, configure `vmbr0` with `192.168.1.68/24`, gateway `192.168.1.1`, and DNS `192.168.1.1` only after confirming the old PVE and Rotom cannot return with conflicting identities. Confirm the NAS export and network on the replacement hardware. The bootstrap checks the address and NAS but does **not** configure the bridge or select a NIC. It refuses a host containing any VM or container.

### Online Recovery (preferred)

When internet and private Bitwarden access are available, keep the physical console open and run the complete saved [ONLINE-COMMAND.txt](../internals/tooling/pve-recovery/ONLINE-COMMAND.txt) as root. Follow the [Online Recovery steps](#online-recovery) and all prompts below. A local PVE host snapshot is optional; if selected, mount its drive read-only. This route does not require mounting the recovery USB when the NAS is the selected host source.

### USB Recovery fallback

Use this route when internet or private Bitwarden access is unavailable. Mount the recovery USB at a verified location **other than `/mnt`**, so it does not obscure PVE's storage mountpoints. Keep the physical console open. The bundle itself is the directory containing `pve-bootstrap` and `keys/`:

```bash
bash /media/EXACT-USB-MOUNT/pve-recovery/pve-bootstrap /media/EXACT-USB-MOUNT/pve-recovery
```

### REBUILD — create accounts and restore SSH identity

The script checks the empty-host condition, backed-up key pairs, account and SSH-policy conflicts, and pinned offline packages. After `REBUILD`, it creates or verifies `jared`, `fran`, and `ai`, sets missing passwords interactively, restores their public-key authorizations and existing PVE host identity, and creates the documented sudo and PVE Administrator grants for Jared and Fran. It then verifies and installs pinned Zsh packages and the pinned official Oh My Zsh source snapshot; `root`, `jared`, `fran`, and `ai` receive the standard `robbyrussell` theme, `git` plugin, disabled update mode, `/usr/bin/zsh` login shell, and a `precmd` title hook that emits `username@pve`. The interactive startup check confirms the hook is registered. Existing custom profiles or mismatched managed trees stop setup without being overwritten. PVE service accounts and other non-administrator users are not changed. For `ai`, it creates `/home/ai/rollback/` as `ai:ai` mode `0700` when absent, or verifies an existing real directory without changing its contents; a symlink, other file type, or unexpected owner or mode stops recovery before account and SSH changes. Verify it after `REBUILD` with `stat -c '%U:%G %a %n' /home/ai/rollback`. This creates the local directory only; it does not restore rollback bundles onto the PVE host or copy them to the USB. See the canonical [local change rollback policy](../runbook/05-Backup-and-Restore.md#local-change-rollback-bundles). The helper refuses a cluster, preserves the fresh root authorization, and restores selected root identity and trust files. It saves original files and a metadata manifest in the root-only host-key rollback directory under `root-ssh/`. It attempts rollback if its own write fails. An interruption or later bootstrap failure can leave partial changes: keep the console open and inspect that backup and the PVE-managed files before retrying. It stages selected host and backup files after the VM restore and offers a separate activation checkpoint described below.

### SSH-VERIFIED — test access from separate clients

Test Jared, Fran, `ai`, and intended root access from appropriate separate trusted clients and confirm the existing host fingerprint before entering `SSH-VERIFIED`. If access fails, keep the console open; restore the exact saved host-key files from the printed rollback directory, validate `sshd -t`, reload SSH, and investigate the `root-ssh/` backup and its manifest before continuing. The host-key rollback alone does not undo root SSH changes. Do not paste credentials or private keys into a chat or evidence log.

### Choose the VM archive source

Choose `NAS` or `LOCAL` after `SSH-VERIFIED`. NAS verifies the PVE address, adds or checks the exact NFS storage definition, checks its live source, protocol and client address, and lists VM 100 archives. The `ADD-STORAGE` prompt appears if the definition needs to be added. LOCAL asks for the full path to an exact VM 100 `.vma.zst` archive on a read-only local Linux partition. It does not mount, format, or change the drive. Never select the original PVE SSD or the credential-bearing recovery USB as a guest backup drive. The script rejects writable, network, symlinked, LVM and unexpected filesystem sources. Both sources are fully checked before restore.

#### Prepare a local VM backup drive

Use an already prepared ext4 data partition. Keep the original PVE SSD disconnected. At the PVE console, identify the backup drive by model, serial number, size, and partition before mounting it. Never select a device from its `/dev/sdX` name alone or use a PVE LVM volume.

**PVE — Jared executes**

```bash
lsblk -e7 -o NAME,PATH,SIZE,MODEL,SERIAL,TRAN,TYPE,FSTYPE,LABEL,RO,MOUNTPOINTS
```

After matching the device and partition to the external drive, substitute its exact `/dev/disk/by-id/...-partN` path below. The mount is read-only and disables ext4 journal loading. If the mount path already exists, stop and inspect it before proceeding.

**PVE — Jared executes**

```bash
mkdir -m 0755 /mnt/pve-recovery-source
mount -t ext4 -o ro,noload,nosuid,nodev,noexec /dev/disk/by-id/EXACT-DRIVE-PARTITION /mnt/pve-recovery-source
findmnt -T /mnt/pve-recovery-source -o TARGET,SOURCE,FSTYPE,OPTIONS
find /mnt/pve-recovery-source -type f -name 'vzdump-qemu-100-*.vma.zst' -print
```

Check that `findmnt` shows the intended partition, `ext4`, and `ro`. Choose the exact archive path from the `find` output and enter that full path when the bootstrap asks for the local archive. If no archive appears, stop and choose NAS or inspect the source drive. The bootstrap checks the file and archive streams again. It does not mount or unmount the drive. Keep the drive connected until restore completes.

### Select the archive and destination; confirm RESTORE
 Select the exact archive and destination after checking capacity and the incident's recovery point. The script requires the documented single NIC/MAC/bridge; a different configuration stops for manual review. After `RESTORE`, it verifies the full archive stream, restores VM 100 stopped, disables its automatic startup, disconnects its NIC, and verifies those settings. If a restore fails, preserve any partial VM and volumes for inspection; do not rerun over them or delete them blindly.

### Review the stopped VM and staged host files

The helper validates the pinned selected host files in the saved archive, installs the offline Restic package, configures the PVE Restic mount and password, and checks the repository read-only. It stages services and leaves timers stopped. Review the VM disks, NIC, passthrough and IOMMU, source identity, host files, and backup settings. If a reboot is needed while VM 100 remains stopped and disconnected, the guarded `--resume` mode repeats the review; inspect partial state before resuming.

### START-AND-ACTIVATE — start Rotom and activate reviewed schedules

After completing the total-loss guide's [isolation and activation gate](PVE-and-Rotom-Total-Loss-Recovery.md#isolation-and-activation-gate) and [Phase 15 checks](PVE-and-Rotom-Total-Loss-Recovery.md#phase-15---adapt-hardware-specific-configuration), at `START-AND-ACTIVATE`, Jared may authorize starting VM 100 on the production network and activating the reviewed PVE host services, daily 04:00 Restic timer, and daily 05:00 VM backup job with 7 daily, 4 weekly and 6 monthly retention. Persistent timers can run immediately: Restic retention can prune old backups and weekly maintenance can upgrade packages. This is Jared's limited exception for this operator-run recovery script; it does not authorize AI to change production backups. The exception advances replacement PVE backup activation before the ordinary total-loss Phase 20 gate. Recheck that the original PVE and Rotom are offline and NAS sources correct. If a checkpoint fails, preserve and inspect partial state; do not blindly retry. The CPU governor may be deferred if the new hardware exposes no compatible policy. A running VM or guest-agent response does not prove Rotom services or SSH are healthy; verify them separately, including `ai-pve` from restored Rotom.

## Evidence and limitations

On 2026-12-20, the complete unmodified candidate ran on a fresh nested PVE 9.2 target with a private bridge and synthetic NAS, credentials, Restic repository, and VM archive. External synthetic SSH passed for all four accounts; the script verified and restored the synthetic archive stopped and disconnected, staged host files, checked the synthetic repository, and completed the activation checkpoint. A later repeat found an empty fresh PVE root authorization, so the helper was corrected and the complete unmodified flow repeated successfully from a fresh installation. On that repeat, the test PVE web proxy initially failed to start, then systemd restarted it successfully. The nested host had no CPU frequency policies, so the governor was deferred. The synthetic guest has no operating system or guest agent and cannot establish real Rotom health or passthrough. Production PVE and Rotom remained online; production backups and jobs were unchanged. The isolated reuse of production IPs was explicitly authorized and had no production uplink.

A later combined online-preparation and bootstrap rehearsal restored and activated a synthetic VM on an isolated PVE test installation. The bootstrap itself was unchanged, but the fixture substituted synthetic vault items and services, a test-only host-helper data pin and snapshot, locally staged downloads, and an automated shell handoff. Synthetic SSH for four accounts passed from a separate network namespace on the same test PVE. The guest had no operating system or guest agent, and the CPU governor was deferred. Live Bitwarden login, fresh-PVE internet downloads, the real NAS and real Rotom health and passthrough remain outside this test.

The 2026-12-18 synthetic test used a disconnected nested PVE 9.2 VM, a test-only local NFS export and a 64 MiB synthetic VMA. It checked account IDs, permissions and ACLs, local SSH logins, offline sudo installation, stop conditions, storage registration, archive verification, and a stopped/disconnected synthetic restore. Its independent-client confirmation and test mount client address were simulated.

A separate rehearsal fully verified the real NAS archive `vzdump-qemu-100-2026_12_18-11_42_46.vma.zst`, extracted it to temporary USB storage, and booted its restored Rotom disk into a minimal shell on a network isolated from production. The real recovery bundle installed the existing PVE host keys in a nested test PVE; from the restored Rotom copy, the existing `former-ai-pve` client key and host trust authenticated as `former-ai` to that test host. This used a test-only copy of the bootstrap with the former-host-offline confirmation removed; the real archive was extracted separately, not restored by the script. The later complete unmodified run used synthetic inputs as described above. A normal Rotom service boot, real NAS access by the isolated PVE, and replacement hardware remain unverified. The source archive and backup jobs were unchanged.

After exact-target checks, the temporary PVE and restored Rotom VMs, their test disks, isolated bridge and temporary storage definition were removed. The 128 GB USB was reformatted as ext4 `PVE_RECOVERY` and its original 13-file unencrypted recovery bundle restored and verified; reformatting is not secure erasure. Later on 2026-12-18, current PVE Restic snapshot `c5476883` was restored with `--verify` into isolated memory; all 118 recovered regular files matched current local staging. The resulting staging archive and a verified copy of the existing PVE Restic password were added separately to `pve-host-snapshot/` on the USB. All live regular files in `/usr/local/sbin`, `/usr/local/bin`, and `/etc/systemd/system` were represented in the staging tree, and the staged files in those trees matched live. Restore only to a new empty review directory and reconcile hardware-specific files; do not overlay `/` or `/etc/pve`. The snapshot and password copies become stale when their sources change. This USB holds recovery files and is not a PVE installer. The full real-archive flow on replacement hardware remains unverified.

On 2026-12-22, the current PVE host snapshot archive on the recovery USB passed the local-source checker while mounted read-only. A separate T-FORCE test SSD held a synthetic 64 MiB VMA; the local-source validation and restore path created temporary VMID 101 on that SSD. The VM was confirmed stopped, disconnected, and without autostart, then removed; the temporary storage entry and test files were removed. Production VM 100 remained running. This verifies local archive handling on the current PVE, not a fresh PVE installation, restoration of the real Rotom archive, or the full Bitwarden online flow.

Later on 2026-12-22, the real Rotom archive `vzdump-qemu-100-2026_12_22-16_35_45.vma.zst` was copied from the NAS to the T-FORCE test SSD while its source size and timestamp remained unchanged. Zstandard and VMA integrity checks passed. Direct `qmrestore` restored it as VMID 101 with disks on the T-FORCE; the test copy's PCI and USB passthrough were removed, autostart was disabled, and its NIC was attached only to an ephemeral private bridge with no physical uplink. With the test copy limited to 2 GiB, Rotom authenticated to the current PVE SSH service using its existing `former-ai-pve` key and the trusted PVE host key. The VM, copied archive, temporary storage definition, bridge, and mount were removed; production VM 100 remained running. This verifies direct real-archive restore and key access on current PVE, not the bootstrap's local-source prompts, the full bootstrap on a fresh replacement, or the current complete Online Recovery flow.

## Maintenance and Revalidation Triggers

This supplementary guide describes the candidate bootstrap; the numbered runbooks own operational facts and procedures. When updating it:

1. **Choose the right home.** Update the owning runbook when its facts or procedures change. Keep the start path concise and link to detailed steps and the [RS maintenance contract](../runbook/00-Rotom-Change-Log.md#current-documentation-maintenance-rules).
2. **Revalidate affected inputs.** Review after changes to the PVE version or hardware; network identity, VM hardware or passthrough; NAS exports or backup sources; user accounts, SSH keys, authorizations or credential locations; selected host files, packages, scripts, schedules, retention, prompts or recovery gates.
3. **Preserve safeguards and evidence.** Keep the independent client, offline instructions, source preservation, stopped/disconnected restore, manual fallback, activation gates, backup boundaries, and dated rehearsal limits clear. Do not claim real hardware recovery based on synthetic tests.
4. **Validate the update.** Follow [required RS validation](../runbook/00-Rotom-Change-Log.md#required-rs-validation), test changed tooling appropriately, and verify affected links and site preview.
5. **Refresh the USB.** Rebuild or update and verify the recovery USB and its offline RS copy when affected; preserve the previous material until the replacement is verified. Repository changes alone do not update the USB.
