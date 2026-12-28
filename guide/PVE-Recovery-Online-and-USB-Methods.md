# PVE Recovery: Online and USB Methods

<a id="pve-recovery-usb-and-online-methods"></a>

**Artifact class:** Supplementary RS guide; outside the Core Numbered Reference Set

<a id="start-here"></a>

## Recover PVE step by step

Jared runs this procedure at the replacement PVE console. The current Online and USB methods still need a full rehearsal on fresh replacement hardware. Keep the manual procedure available.

1. **Keep the recovery instructions offline.** Save the [shared checklist](../internals/tooling/pve-recovery/START-HERE.txt) and both recovery guides before an outage. Save the full online command and [prepare and verify the recovery USB](#usb-recovery-prepare-the-usb-while-rotom-and-secrets-are-available) while Rotom and Secrets are available. The AI assistant is unavailable while Rotom is down.
2. **Choose a recovery method.** Use [Online Recovery](#online-recovery) when the replacement host has internet access and you can sign in to Bitwarden privately. Otherwise, use the [verified USB offline](#usb-recovery-fallback). If neither method is available, follow the [manual total-loss procedure](PVE-and-Rotom-Total-Loss-Recovery.md#emergency-recovery-path).
3. **Check the replacement host and launch from its console.** Follow the [console procedure](#run-the-recovery-bootstrap-at-the-replacement-pve-console) to verify the clean installation, replacement disk, and network. Confirm the old PVE and Rotom cannot come back online with conflicting identities. Keep the console open and the original SSD and backup sources intact. If you see the old combined `START-AND-ACTIVATE` prompt, stop before confirming.
4. **Verify SSH and review the restored VM while it’s stopped.** [Test SSH from separate trusted clients](#verify-recovery-ssh), then [choose the VM archive source](#choose-the-vm-archive-source) and verify the exact archive and destination before restoring. [Review the stopped VM and staged host files](#review-the-stopped-vm-and-staged-host-files) with the NIC disconnected and autostart disabled. If a check fails, keep the console open and inspect partial state before retrying.
5. **Complete the isolation checks before starting Rotom.** Follow the [isolation and activation gate](PVE-and-Rotom-Total-Loss-Recovery.md#isolation-and-activation-gate) through Phase 15. Defer startup if any check still requires isolated inspection. [`START-ROTOM`](#start-restored-rotom) connects the guest to the production network and starts it.
6. **Verify services before deciding whether to enable schedules.** Complete the application checks and test Rotom’s existing `ai-pve` SSH access. Then review [`ENABLE-SCHEDULES`](#enable-reviewed-schedules) as a separate confirmation, or press Enter to defer. Persistent timers can run immediately. Finish the linked acceptance and applicable fresh-backup checks.

## Scope and rehearsal status

**Status:** Candidate operator-run recovery aid. On 2026-12-18 its synthetic archive restore path and a separate real-archive restore plus isolated Rotom-to-PVE SSH connection were rehearsed. The unmodified expanded script completed one isolated synthetic first run on 2026-12-20. Direct real-archive restore and SSH were rehearsed separately on 2026-12-22. On 2026-12-27 the recovery source's synthetic tests passed for pinned Zsh and Oh My Zsh provisioning for all four PVE administrator accounts, including the `username@pve` terminal title hook. Neither the current Online Recovery flow nor the USB bootstrap has completed a full first run on fresh replacement hardware, so this setup remains untested on a fresh PVE install. The canonical backup and identity boundaries remain in [05](../runbook/05-Backup-and-Restore.md#backup-preservation-rule) and [07](../runbook/07-Users-and-Permissions.md#personal-ssh-file-recovery); the [total-loss guide](PVE-and-Rotom-Total-Loss-Recovery.md#emergency-recovery-path) owns recovery orchestration. This aid does not replace its incident gates.

**Candidate scope:** The bootstrap restores selected SSH identity and trust, stages 15 host files, verifies access to the PVE Restic repository and restores Rotom VM 100. It starts Rotom after the isolation and hardware gates and offers a separate confirmation for backup and maintenance schedules after Rotom services are verified. Pinned Zsh and Oh My Zsh setup for PVE administrators is optional afterward. System SSH configuration and PVE node trust remain review material. Verify the saved [ONLINE-COMMAND.txt](../internals/tooling/pve-recovery/ONLINE-COMMAND.txt) and the USB's offline copy against the reviewed revision before use. Publishing RS does not refresh saved copies. If either route shows the old combined `START-AND-ACTIVATE` prompt, stop before confirming and use the refreshed materials or the manual procedure.

Both recovery methods run the same bootstrap and share the same checkpoints.

## Recovery checklist

Keep the [shared checklist](../internals/tooling/pve-recovery/START-HERE.txt) alongside the [console procedure](#run-the-recovery-bootstrap-at-the-replacement-pve-console) and the [total-loss isolation and activation gate](PVE-and-Rotom-Total-Loss-Recovery.md#isolation-and-activation-gate). Record any failed or deferred checks before continuing.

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

The builder includes the shared [START-HERE.txt](../internals/tooling/pve-recovery/START-HERE.txt) inside the bundle. It also attempts to include pinned offline Zsh assets. If those are unavailable, it reports the omission and still prepares the core recovery bundle.

Layout:

```text
pve-recovery/
├── pve-bootstrap
├── pve-ssh-recovery               # Candidate guarded root SSH helper
├── pve-host-recovery              # Reviewed host and backup reconstruction
├── README.md
├── START-HERE.txt
├── rotom-support.tar
├── packages/                      # Pinned sudo and Restic, optional offline Zsh assets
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

Use this route when internet or private Bitwarden access is unavailable. Identify the verified recovery USB partition and filesystem with `lsblk -f` and the device's model and serial. Mount it read-only under `/media` so it does not obscure PVE's storage mountpoints. For the documented FAT media, use `mount -t vfat -o ro,nosuid,nodev,noexec /dev/disk/by-id/EXACT-USB-PARTITION /media/EXACT-USB-MOUNT` after creating that empty mountpoint. For a separately verified ext4 USB, use `-t ext4` and add `noload`. Confirm the mount with `findmnt`. Keep the physical console open and launch the bundle:

```bash
bash /media/EXACT-USB-MOUNT/pve-recovery/pve-bootstrap /media/EXACT-USB-MOUNT/pve-recovery
```

### REBUILD — create accounts and restore SSH identity

The script checks the empty-host condition, backed-up key pairs, account and SSH-policy conflicts, and pinned offline packages. After `REBUILD`, it creates or verifies `jared`, `fran`, and `ai`, sets missing passwords interactively, restores their public-key authorizations and existing PVE host identity, and creates the documented sudo and PVE Administrator grants for Jared and Fran. For `ai`, it creates `/home/ai/rollback/` as `ai:ai` mode `0700` when absent, or verifies an existing real directory without changing its contents; a symlink, other file type, or unexpected owner or mode stops recovery before account and SSH changes. Verify it after `REBUILD` with `stat -c '%U:%G %a %n' /home/ai/rollback`. This creates the local directory only; it does not restore rollback bundles onto the PVE host or copy them to the USB. See the canonical [local change rollback policy](../runbook/05-Backup-and-Restore.md#local-change-rollback-bundles). The helper refuses a cluster, preserves the fresh root authorization, and restores selected root identity and trust files. It saves original files and a metadata manifest in the root-only host-key rollback directory under `root-ssh/`. It attempts rollback if its own write fails. An interruption or later bootstrap failure can leave partial changes: keep the console open and inspect that backup and the PVE-managed files before retrying. It stages selected host and backup files after the VM restore and offers separate confirmations for guest startup and schedules.

<a id="verify-recovery-ssh"></a>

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

<a id="start-and-activate--start-rotom-and-activate-reviewed-schedules"></a>
<a id="start-restored-rotom"></a>

### START-ROTOM — start the reviewed guest

Complete the [isolation and activation gate](PVE-and-Rotom-Total-Loss-Recovery.md#isolation-and-activation-gate) and [Phase 15 checks](PVE-and-Rotom-Total-Loss-Recovery.md#phase-15---adapt-hardware-specific-configuration). Confirm the old PVE and Rotom remain offline and the NAS sources are correct. `START-ROTOM` reconnects VM 100 to the production network, enables its autostart, and starts it. The bootstrap checks VM readiness and starts the reviewed PVE status services and supported CPU governor. Backup and maintenance schedules require the next confirmation.

<a id="enable-reviewed-schedules"></a>

### ENABLE-SCHEDULES — verify services before enabling schedules

Keep the PVE console open and complete [Phase 17](PVE-and-Rotom-Total-Loss-Recovery.md#phase-17---validate-databases-applications-proxying-dns-and-tls) from a trusted client. Check actual Rotom guest and application health, then test the existing `ai-pve` connection from Rotom. VM inventory and a guest-agent response are readiness checks. Enter `ENABLE-SCHEDULES` only after service and SSH verification passes. This enables the reviewed daily 04:00 PVE Restic timer, daily 05:00 VM backup job with 7 daily, 4 weekly and 6 monthly retention, and weekly maintenance timer. Persistent timers can run immediately, with retention pruning or package upgrades. Jared executes this limited operator-run exception before the ordinary Phase 20 gate.

Press Enter to leave the schedules deferred and Rotom running. If the console is interrupted or activation fails, inspect partial state and follow the manual [Phase 18](PVE-and-Rotom-Total-Loss-Recovery.md#phase-18---restore-backup-and-maintenance-automation) and [Phase 20](PVE-and-Rotom-Total-Loss-Recovery.md#phase-20---create-and-verify-fresh-backups) procedures. Complete [Phase 19 acceptance](PVE-and-Rotom-Total-Loss-Recovery.md#phase-19---final-reboot-and-acceptance) and applicable Phase 20 checks.

### Optional Zsh setup after service verification

At the final prompt, enter `SETUP-ZSH` to use the USB's pinned assets when included, or `DOWNLOAD-ZSH` to fetch and verify pinned assets at this point. Press Enter to skip. A setup failure stops the optional shell step. If you defer it, use the verified USB's `python3 /media/EXACT-USB-MOUNT/pve-recovery/pve-zsh-setup --configure /media/EXACT-USB-MOUNT/pve-recovery`, or use `python3 internals/tooling/pve-recovery/setup-zsh.py --download-and-configure .` from the verified recovery source at the PVE root console.

The optional step configures `root`, `jared`, `fran`, and `ai` with the pinned Oh My Zsh source, `robbyrussell`, the `git` plugin, automatic updates disabled, and a `username@pve` terminal title. It stops for review on existing custom profiles or mismatched managed trees and checks interactive startup before switching login shells.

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
