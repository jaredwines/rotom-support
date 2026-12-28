# PVE Recovery: Online and USB Methods

<a id="pve-recovery-usb-and-online-methods"></a>

**Artifact class:** Supplementary RS guide; outside the Core Numbered Reference Set

<a id="start-here"></a>

## Recover PVE step by step

At the replacement PVE host, sign in at the physical console as `root` with the password set during installation. Jared uses this local session to enable SSH and launch recovery. The bootstrap creates or verifies `jared`, `fran`, and `ai` later, at `REBUILD`. Keep the console open.

Run the code blocks in the shell on the machine named above them. When a step says **At the prompt**, type that word into the running bootstrap. If a command fails or the bootstrap prints `STOP`, leave the next confirmation unanswered and inspect the failure.

### 1. Gather the recovery materials

Before an outage, save the [offline checklist](../internals/tooling/pve-recovery/START-HERE.txt), both recovery guides, and the complete [ONLINE-COMMAND.txt](../internals/tooling/pve-recovery/ONLINE-COMMAND.txt) on a trusted device. [Prepare and verify the USB](#usb-recovery-prepare-the-usb-while-rotom-and-secrets-are-available) while Rotom and Secrets are available. The AI assistant is unavailable while Rotom is down, and the full fresh-hardware rehearsal remains outstanding. Keep the [manual recovery procedure](PVE-and-Rotom-Total-Loss-Recovery.md#emergency-recovery-path) available.

### 2. Check the fresh PVE host and SSH

Keep the original SSD and backup sources intact. Confirm the old PVE and Rotom cannot return with conflicting identities. Complete the [replacement-host checks](#check-the-replacement-host-before-launching), then run the SSH checks and enablement below as `root` at the physical console.

**Read-only**

```bash
systemctl is-active ssh.service
systemctl is-enabled ssh.service
systemctl is-active ssh.socket
systemctl is-enabled ssh.socket
ss -ltnp '( sport = :22 )'
```

If the installed service is merely inactive or disabled, `ssh.socket` is inactive and disabled, and there is no unexpected listener, start SSH on the trusted management network. If SSH is already active and enabled and those checks pass, go to verification. Stop on a missing, masked, or failed service, socket activation, or an unexpected listener. [Fresh-install SSH procedure](#check-or-enable-ssh-on-the-fresh-pve-install).

**PVE — Jared executes**

```bash
systemctl enable --now ssh.service
```

Recheck that `ssh.service` is active and enabled. Verify the configuration and listener.

**Read-only**

```bash
/usr/sbin/sshd -t
ss -ltnp '( sport = :22 )'
```

### 3. Launch Online or USB Recovery

**Online.** With internet and private Bitwarden access, run the complete checksum-pinned command from the saved [ONLINE-COMMAND.txt](../internals/tooling/pve-recovery/ONLINE-COMMAND.txt) at the root console. Follow the [online source checks](#online-recovery-preferred). For NAS Restic, confirm no repository writer can run before typing `NO-BACKUP-WRITERS`. **At the prompt**, type `RUN-BOOTSTRAP` after the source and bundle checks pass and the original systems are confirmed offline.

**USB.** Follow the [USB mount checks](#usb-recovery-fallback) to identify the exact partition, mount it read-only, and verify the bundle. Replace `EXACT-USB-MOUNT` in both paths below with your verified mount directory name under `/media`.

**PVE — Jared executes**

```bash
bash /media/EXACT-USB-MOUNT/pve-recovery/pve-bootstrap /media/EXACT-USB-MOUNT/pve-recovery
```

Use the manual procedure if neither route is available. Stop before confirming if an old bundle shows `START-AND-ACTIVATE`.

### 4. Restore the PVE accounts and test SSH

Check the hostname and addresses displayed by the bootstrap. **At the prompt**, type `REBUILD` only on the verified empty replacement host. Enter missing passwords privately. Review the [account and rollback checks](#rebuild-pve-accounts).

At the PVE shell, use these checks from an approved session while the bootstrap waits.

**Read-only**

```bash
stat -c '%U:%G %a %n' /home/ai/rollback
ssh-keygen -lf /etc/ssh/ssh_host_ed25519_key.pub
```

Expect `ai:ai 700 /home/ai/rollback` for a real directory. Compare the restored fingerprint against the trusted pre-incident record. Test Jared, Fran, `ai`, and intended root access from separate trusted clients. **At the prompt**, type `SSH-VERIFIED` after all four logins pass. Stop if a login fails or the fingerprint differs. [SSH verification and rollback](#verify-recovery-ssh).

### 5. Restore Rotom with its network disconnected

**At the prompts**, enter `NAS` or `LOCAL` for the [VM archive source](#choose-the-vm-archive-source). For NAS, enter `ADD-STORAGE` only if requested and the storage definition matches, then enter the exact listed volume ID. For LOCAL, enter the full archive path on the verified read-only data drive. Confirm the archive timestamp and destination capacity before typing `RESTORE`. [Archive and destination checks](#select-the-archive-and-destination-confirm-restore).

From an approved PVE shell while the bootstrap waits, check the restored VM.

**Read-only**

```bash
qm status 100
qm config 100
```

Expect `status: stopped`, `onboot: 0`, and `link_down=1` on its NIC. [Review the stopped VM and staged host files](#review-the-stopped-vm-and-staged-host-files). If a check fails, preserve partial state for inspection.

### 6. Start Rotom after the isolation checks

Complete the [isolation and activation gate](PVE-and-Rotom-Total-Loss-Recovery.md#isolation-and-activation-gate) through Phase 15 and confirm production identity reuse is approved. Defer startup if any check still needs isolated inspection. **At the prompt**, type `START-ROTOM` only after those checks pass. This reconnects VM 100 to the production network, enables autostart, and starts it. [Startup checks](#start-restored-rotom).

### 7. Check services, then decide whether to enable schedules

From a separate trusted client, complete the [Phase 17 guest and application checks](PVE-and-Rotom-Total-Loss-Recovery.md#phase-17---validate-databases-applications-proxying-dns-and-tls). From the recovered **Rotom shell as `ai`**, test the existing verified PVE alias.

**Read-only**

```bash
ssh -o BatchMode=yes -o StrictHostKeyChecking=yes ai-pve 'id -un && hostname -s'
```

Expect `ai` and the verified PVE hostname, `pve`. Recheck the NAS and confirm the original hosts are still offline. **At the PVE prompt**, type `ENABLE-SCHEDULES` separately after the service and SSH checks pass and you are ready for jobs to run, or press Enter to defer. Persistent timers can run immediately. [Schedule checks](#enable-reviewed-schedules).

After service verification, use `SETUP-ZSH` or `DOWNLOAD-ZSH` at the optional shell setup prompt, or press Enter to skip. [Finish recovery](#finish-recovery) with Phase 19 acceptance and the applicable Phase 20 fresh-backup checks.

## Scope and rehearsal status

**Status:** Candidate operator-run recovery aid. On 2026-12-18 its synthetic archive restore path and a separate real-archive restore plus isolated Rotom-to-PVE SSH connection were rehearsed. The unmodified expanded script completed one isolated synthetic first run on 2026-12-20. Direct real-archive restore and SSH were rehearsed separately on 2026-12-22. On 2026-12-27 the recovery source's synthetic tests passed for pinned Zsh and Oh My Zsh provisioning for all four PVE administrator accounts, including the `username@pve` terminal title hook. Neither the current Online Recovery flow nor the USB bootstrap has completed a full first run on fresh replacement hardware, so this setup remains untested on a fresh PVE install. The canonical backup and identity boundaries remain in [05](../runbook/05-Backup-and-Restore.md#backup-preservation-rule) and [07](../runbook/07-Users-and-Permissions.md#personal-ssh-file-recovery); the [total-loss guide](PVE-and-Rotom-Total-Loss-Recovery.md#emergency-recovery-path) owns recovery orchestration. This aid does not replace its incident gates.

**Candidate scope:** The bootstrap restores selected SSH identity and trust, stages 15 host files, verifies access to the PVE Restic repository and restores Rotom VM 100. It starts Rotom after the isolation and hardware gates and offers a separate confirmation for backup and maintenance schedules after Rotom services are verified. Pinned Zsh and Oh My Zsh setup for PVE administrators is optional afterward. System SSH configuration and PVE node trust remain review material. Verify the saved [ONLINE-COMMAND.txt](../internals/tooling/pve-recovery/ONLINE-COMMAND.txt) and the USB's offline copy against the reviewed revision before use. Publishing RS does not refresh saved copies. If either route shows the old combined `START-AND-ACTIVATE` prompt, stop before confirming and use the refreshed materials or the manual procedure.

Both recovery methods run the same bootstrap and share the same checkpoints.

## Recovery checklist

Keep the [shared checklist](../internals/tooling/pve-recovery/START-HERE.txt) alongside the [console procedure](#run-the-recovery-bootstrap-at-the-replacement-pve-console) and the [total-loss isolation and activation gate](PVE-and-Rotom-Total-Loss-Recovery.md#isolation-and-activation-gate). Record any failed or deferred checks before continuing.

## Online Recovery

**Preferred when internet and private Bitwarden access are available.** The offline RS copy contains a short checksum-pinned command in [ONLINE-COMMAND.txt](../internals/tooling/pve-recovery/ONLINE-COMMAND.txt). Save that complete file on a separate trusted device before the outage. It checks the launcher's independently saved SHA-256 before running it; the launcher then checks its pinned recovery-source archive before setup. Keep the recovery USB as the offline fallback.

At the replacement host, start with the [console preflight](#check-the-replacement-host-before-launching), then follow the [online launch steps](#online-recovery-preferred). They cover private Bitwarden sign-in and the separate choices for the PVE host snapshot and Rotom VM archive.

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

Keep the physical root console open all the way through recovery. If a command fails or the bootstrap prints `STOP`, leave the next confirmation unanswered. Record the failed check and inspect partial state before retrying. Keep passwords and private keys out of the record.

### Check the replacement host before launching

- **Do.** Confirm the original PVE and Rotom are offline and cannot return. Keep the original SSD disconnected. Install PVE 9.2 amd64 from an independently verified installer on the selected blank disk. Use `America/Los_Angeles` for the timezone. Configure `vmbr0` with `192.168.1.68/24`, gateway `192.168.1.1`, and DNS `192.168.1.1` after ruling out conflicts.
- **Verify.** Check the PVE version, timezone, bridge and physical NIC, and confirm the documented NAS network and exports for the sources you will use. Confirm the host is standalone and has no VMs or containers. The bootstrap checks the address and NAS but does **not** configure the bridge or select a NIC.
- **Stop if** the install disk, host identity, bridge, or relevant NAS source differs from the plan, the old systems could return, or the host already has guests. Use [the replacement-host checks](PVE-and-Rotom-Total-Loss-Recovery.md#critical-stop-conditions) to resolve the discrepancy.

### Check or enable SSH on the fresh PVE install

Sign in locally as `root` at the physical console with the password set during the PVE install, then check whether `ssh.service` is active and enabled. The bootstrap creates or verifies `jared`, `fran`, and `ai` later, at `REBUILD`. Run the service command only on the verified replacement host on the trusted management network. Use the [SSH runbook procedure](../runbook/07-Users-and-Permissions.md#enable-ssh-on-a-fresh-pve-install) for the preflight, troubleshooting, and rollback.

**PVE — Jared executes**

```bash
systemctl is-active ssh.service
systemctl is-enabled ssh.service
systemctl is-active ssh.socket
systemctl is-enabled ssh.socket
ss -ltnp '( sport = :22 )'
```

If the service is missing, masked, or failed, `ssh.socket` is active or enabled, or another process is listening on port 22, stop and use the runbook. If the service is already active and enabled, go to verification. If the installed service is merely inactive or disabled, start and enable it.

**PVE — Jared executes**

```bash
systemctl enable --now ssh.service
```

- **Verify.** Recheck for `active` and `enabled`. Run `/usr/sbin/sshd -t` and `ss -ltnp '( sport = :22 )'`. Expect a clean configuration check and an SSH listener on port 22. You’ll verify reachability, restored identity, and client logins after `REBUILD`.
- **Stop if** startup or verification fails. Keep the console open and use the runbook. Preserve the fresh authentication settings and trusted host-key records. Keep SSH off the public internet.

### Online Recovery (preferred)

- **Do.** With internet access and a private Bitwarden login available, run the full saved [ONLINE-COMMAND.txt](../internals/tooling/pve-recovery/ONLINE-COMMAND.txt) from the root console. The launcher prompts for Bitwarden sign-in without displaying the session key. Select a PVE **host** snapshot source. This is a separate choice from the Rotom VM archive later.
  - **NAS Restic.** Confirm that no backup, prune, or other repository writer can run before entering `NO-BACKUP-WRITERS`. The launcher reads the NAS repository without taking a Restic lock. The recovery USB is optional for this source.
  - **Local host snapshot.** Mount the verified drive read-only and select the exact prepared `pve-restic-staging-c5476883.tar` on the recovery USB or a separate read-only local Linux drive. Online Recovery still needs internet for the pinned source and packages.
- **Verify.** Confirm the saved launcher and source checks pass, the intended snapshot source was used, and the console reports that the candidate bundle was prepared. Type `RUN-BOOTSTRAP` only after checking that the original systems remain offline.
- **Stop if** a checksum fails, Bitwarden or the selected input is unavailable, the repository has locks or could have a writer, or the resulting source is uncertain. Use the verified USB or [manual recovery](PVE-and-Rotom-Total-Loss-Recovery.md#emergency-recovery-path) if the online route is unavailable.

### USB Recovery fallback

- **Do.** Identify the verified USB by model, serial, partition, and filesystem using `lsblk -f` and the device details. Create an empty mountpoint under `/media` so it won’t obscure PVE storage. Replace the placeholders with the verified paths. For FAT, use the command below. For a separately verified ext4 USB, use `-t ext4` and add `noload` to the options.

**PVE — Jared executes**

```bash
mount -t vfat -o ro,nosuid,nodev,noexec /dev/disk/by-id/EXACT-USB-PARTITION /media/EXACT-USB-MOUNT
findmnt -M /media/EXACT-USB-MOUNT -o TARGET,SOURCE,FSTYPE,OPTIONS
```

- **Verify.** Check that `findmnt` shows the exact USB partition, the expected filesystem, and `ro`. Confirm the bundle is the reviewed version.
- **Stop if** the source, mount, or bundle can’t be verified. Use [manual recovery](PVE-and-Rotom-Total-Loss-Recovery.md#emergency-recovery-path) if a verified USB is unavailable.

Launch only after those checks. Both routes now follow the same prompts. Stop before confirming if either route shows the old combined `START-AND-ACTIVATE` prompt.

**PVE — Jared executes**

```bash
bash /media/EXACT-USB-MOUNT/pve-recovery/pve-bootstrap /media/EXACT-USB-MOUNT/pve-recovery
```

<a id="rebuild-pve-accounts"></a>

### REBUILD — create accounts and restore SSH identity

- **Do.** Review the displayed hostname and addresses. On the verified empty replacement host, type `REBUILD` and enter any missing account passwords privately. The helper checks the saved keys, account and SSH policy, and pinned packages. It creates or verifies `jared`, `fran`, and `ai`, restores the saved PVE host identity and public-key authorizations, preserves the fresh root authorization, and restores selected root identity and trust files. Jared and Fran receive their documented sudo and PVE Administrator grants.
- **Verify.** Look for the root-only backup locations and metadata manifest in the console output. Run `stat -c '%U:%G %a %n' /home/ai/rollback` and expect `ai:ai 700 /home/ai/rollback` for a real directory. The bootstrap creates or checks the directory without restoring rollback bundles. [Local change rollback policy](../runbook/05-Backup-and-Restore.md#local-change-rollback-bundles).
- **Stop if** a cluster, account or key conflict, unexpected rollback path, or write failure is reported. Keep the console open. The helper attempts rollback on a write failure. Inspect the printed host-key backup, the `root-ssh/` backup and manifest, and the PVE-managed files before retrying after any interruption.

<a id="verify-recovery-ssh"></a>

### SSH-VERIFIED — test access from separate clients

- **Do.** From separate trusted clients, test Jared, Fran, `ai`, and the intended root access using their approved credentials. Check the restored host fingerprint against the trusted pre-incident record. For the Ed25519 fingerprint, read it at the console with `ssh-keygen -lf /etc/ssh/ssh_host_ed25519_key.pub`.
- **Verify.** Confirm each client reaches the replacement PVE, trusts the expected host key, and lands in the intended account. Type `SSH-VERIFIED` after all four checks pass.
- **Stop if** a login fails or a fingerprint is unexpected. Keep the console open and the existing client trust records intact. If the host-key restore needs rolling back, use the exact saved files in the printed backup, validate with `sshd -t`, and reload SSH. Inspect the separate `root-ssh/` backup and manifest before continuing. Root SSH changes require their own rollback review.

### Choose the VM archive source

- **Do.** Enter `NAS` for the documented NFS export, or `LOCAL` for a VM 100 archive on a separate, read-only local Linux data drive. For NAS, confirm `ADD-STORAGE` only if prompted and after matching the exact definition. Enter the listed storage volume ID for the selected archive. For LOCAL, use the full absolute path from the drive check below.
- **Verify.** For NAS, confirm the mount is the expected export, uses NFSv4.1 and the expected PVE client address, and lists the exact VM 100 archive. For LOCAL, verify the mounted partition and full `.vma.zst` path before entering it.
- **Stop if** the export, source, archive, or recovery point is uncertain. The bootstrap rejects writable, network, symlinked, LVM, or unexpected local sources. Keep the original PVE SSD and the credential-bearing USB out of the guest backup drive selection.

#### Prepare a local VM backup drive

Use an already prepared ext4 data partition. Keep the original PVE SSD disconnected and match the external drive by model, serial, size, and partition. Never select a device by its `/dev/sdX` name alone or use a PVE LVM volume.

**PVE — Jared executes**

```bash
lsblk -e7 -o NAME,PATH,SIZE,MODEL,SERIAL,TRAN,TYPE,FSTYPE,LABEL,RO,MOUNTPOINTS
```

Substitute the exact `/dev/disk/by-id/...-partN` path below. Stop and inspect if the mountpoint already exists. Mount read-only with journal loading disabled.

**PVE — Jared executes**

```bash
mkdir -m 0755 /mnt/pve-recovery-source
mount -t ext4 -o ro,noload,nosuid,nodev,noexec /dev/disk/by-id/EXACT-DRIVE-PARTITION /mnt/pve-recovery-source
findmnt -M /mnt/pve-recovery-source -o TARGET,SOURCE,FSTYPE,OPTIONS
```

Verify the exact partition, `ext4` and `ro` before listing archives. Stop if any check fails.

**PVE — Jared executes**

```bash
find /mnt/pve-recovery-source -type f -name 'vzdump-qemu-100-*.vma.zst' -print
```

If no archive appears, stop and inspect the drive or use the verified NAS source. Enter the exact selected path and keep the drive connected until restore completes. The bootstrap verifies the archive and leaves mounting and unmounting to Jared.

### Select the archive and destination; confirm RESTORE

- **Do.** Review the archive and timestamp against the recovery point, then select the exact destination storage ID with enough capacity for the VM disks. Confirm `RESTORE` once those checks pass. The bootstrap verifies the full archive stream before restoring VM 100.
- **Verify.** At the next checkpoint, VM 100 must be stopped, with `onboot: 0` and `link_down=1` on its NIC. The bootstrap checks these settings. You can confirm them with `qm status 100` and `qm config 100` from an approved session.
- **Stop if** VMID 100 already exists, the archive or destination fails a check, the archived single NIC/MAC/bridge differs, or the restored VM is running or connected. Preserve partial volumes and VM state for inspection before any retry.

### Review the stopped VM and staged host files

- **Do.** Review VM disks and network identity, PCI/USB passthrough and IOMMU, the backup-source identity, staged host files, and PVE backup settings. The helper validates the pinned host files, installs the offline Restic package, configures the PVE Restic mount and password, and checks the repository read-only.
- **Verify.** Confirm the guest remains stopped and disconnected and the staged timers remain stopped. Complete the [isolation and activation gate](PVE-and-Rotom-Total-Loss-Recovery.md#isolation-and-activation-gate) and [Phase 15 hardware checks](PVE-and-Rotom-Total-Loss-Recovery.md#phase-15---adapt-hardware-specific-configuration).
- **Stop if** hardware, mounts, files, or identities differ, or isolated inspection is still needed. If a replacement-host reboot is required, inspect partial state first. The guarded `--resume` path requires only VM 100, stopped, and the documented NAS VM backup storage and mount. It repeats independent SSH and review checks. Use the manual phases if its prerequisites can’t be met.

<a id="start-and-activate--start-rotom-and-activate-reviewed-schedules"></a>
<a id="start-restored-rotom"></a>

### START-ROTOM — start the reviewed guest

- **Do.** Type `START-ROTOM` only after the isolation checks pass, production identity reuse is approved, the original PVE and Rotom remain offline, and the NAS sources are correct. This reconnects VM 100 to the production network, enables autostart, and starts it.
- **Verify.** Check that VM 100 is running and the bootstrap has completed its readiness checks, including the guest agent if configured. It starts the reviewed PVE status services and a supported CPU governor. Use the next checkpoint to check actual guest and application health.
- **Stop if** any pre-start check remains open or startup fails. Leave schedules deferred and inspect the reported hardware, guest, or service state before retrying.

<a id="enable-reviewed-schedules"></a>

### ENABLE-SCHEDULES — verify services before enabling schedules

- **Do.** From a separate trusted client, finish [Phase 17 guest and application checks](PVE-and-Rotom-Total-Loss-Recovery.md#phase-17---validate-databases-applications-proxying-dns-and-tls) and test existing `ai-pve` SSH access from Rotom. Recheck the NAS and the old hosts’ offline state. If these checks pass and you are ready for jobs to run, type `ENABLE-SCHEDULES`. Jared executes this limited operator-run exception before the ordinary Phase 20 gate.
- **Verify.** Check the reviewed daily 04:00 PVE Restic timer, daily 05:00 VM backup job with 7 daily, 4 weekly and 6 monthly retention, and weekly maintenance timer. Persistent timers can run immediately, with retention pruning or package upgrades.
- **Stop if** service or SSH checks fail, or schedule settings differ. Press Enter to defer schedules with Rotom running. If the console is interrupted or activation fails, inspect partial state before retrying. Use manual [Phase 18](PVE-and-Rotom-Total-Loss-Recovery.md#phase-18---restore-backup-and-maintenance-automation) and [Phase 20](PVE-and-Rotom-Total-Loss-Recovery.md#phase-20---create-and-verify-fresh-backups) to finish later.

### Optional Zsh setup after service verification

- **Do.** After service verification, enter `SETUP-ZSH` for the USB’s pinned assets if included, `DOWNLOAD-ZSH` to fetch the pinned assets, or press Enter to skip. For later setup, use `python3 /media/EXACT-USB-MOUNT/pve-recovery/pve-zsh-setup --configure /media/EXACT-USB-MOUNT/pve-recovery` with the verified USB, or `python3 internals/tooling/pve-recovery/setup-zsh.py --download-and-configure .` from the verified source at the PVE root console.
- **Verify.** The helper checks interactive startup for `root`, `jared`, `fran`, and `ai` before switching login shells. The reviewed profile uses pinned Oh My Zsh, `robbyrussell`, the `git` plugin, disabled automatic updates, and a `username@pve` terminal title.
- **Stop if** setup fails or reports custom profiles or mismatched managed trees. Inspect the reported state before retrying this optional step separately.

### Finish recovery

Complete [Phase 19 reboot and acceptance](PVE-and-Rotom-Total-Loss-Recovery.md#phase-19---final-reboot-and-acceptance) and the applicable [Phase 20 fresh-backup checks](PVE-and-Rotom-Total-Loss-Recovery.md#phase-20---create-and-verify-fresh-backups). Record deferred checks and leave the incident open until the acceptance criteria are met.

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
