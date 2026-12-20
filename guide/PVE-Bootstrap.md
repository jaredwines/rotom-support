# PVE Bootstrap from Recovery USB

**Artifact class:** Supplementary RS guide; outside the Core Numbered Reference Set

**Status:** Candidate operator-run recovery aid. On 2026-12-18 its synthetic archive restore path and a separate real-archive restore plus isolated Rotom-to-PVE SSH connection were rehearsed. The unmodified script has not completed a single first run against the real NAS archive on replacement hardware. The canonical backup and identity boundaries remain in [05](../runbook/05-Backup-and-Restore.md#backup-preservation-rule) and [07](../runbook/07-Users-and-Permissions.md#personal-ssh-file-recovery); the [total-loss guide](PVE-and-Rotom-Total-Loss-Recovery.md#emergency-recovery-path) owns recovery orchestration. This aid does not replace its incident gates.

**SSH expansion in progress, 2026-12-20:** The builder stages the saved root SSH key pair, authorization and client configuration, selected known-host files, and SSH system configuration under `ssh-recovery/`. These include an unencrypted root private key. The candidate bootstrap invokes a guarded helper to restore root's key and client configuration, merge saved root authorization with the fresh PVE authorization, and merge root's and Jared's known-host files. Saved SSH system configurations and PVE node trust records remain review material; they are not automatically installed. The resulting root authorization intentionally retains the fresh PVE key as well as the saved entries, so it may not be byte-identical to the old host. The physical USB has not been refreshed and still contains the older script. Do not describe either version as a full SSH reconstruction. Compare all recovery inputs with their current live sources before relying on them; do not overwrite `/etc/pve` from the staging tree.

## Prepare the USB while Rotom and Secrets are available

The prepared USB holds **unencrypted**, owner-authorized copies of the existing PVE SSH host private keys, their public keys, the three users' authorized public keys, and the PVE Restic repository password. A future bundle produced by the expanded builder also includes the PVE root SSH private key and additional SSH recovery files. Anyone able to read the USB can copy the private keys and password. Keep the USB under Jared's control. Never commit keys, passwords, or the USB bundle to RS. Rotom's client private key remains in its VM or independent recovery source; it is not installed on PVE.

On Rotom as the authorized account with access to **Rotom Personal Recovery** in Infisical, mount the intended USB and verify the exact mountpoint and device. The builder requires a clean RS checkout, a live authorized Infisical session, and the reviewed Debian 13 amd64 `sudo_1.9.16p2-3+deb13u5_amd64.deb`. By default it reads the package from the APT cache; an exact alternate package path may be passed as the second argument. Its pinned SHA-256 is checked before copying. If the package or personal recovery project is unavailable, stop and obtain the reviewed input; do not substitute a package or credentials silently.

**Credential-sensitive**

```bash
infisical login --interactive --domain https://secrets.rotom.casa
python3 "$(rs path)/internals/tooling/pve-recovery-bundle" /media/EXACT-USB-MOUNT
```

Replace the mountpoint with the verified USB directory. The builder displays the destination and filesystem and requires `COPY`; it refuses an existing `pve-recovery` directory and destinations inside the RS checkout. It fetches the exact key files without printing their contents, checks the host key pairs, copies the script, this guide, the pinned package, and a tar archive of the clean tracked RS revision, then compares each written file. It does not generate keys. Record the printed RS revision outside the secrets and safely eject the USB. FAT filesystems may not enforce Unix permissions; the USB is intentionally unencrypted.

The prepared physical USB also has a root-level `START-HERE.txt` with the console sequence.

Layout:

```text
pve-recovery/
├── pve-bootstrap
├── pve-ssh-recovery               # Candidate guarded root SSH helper
├── README.md
├── rotom-support.tar
├── packages/sudo_1.9.16p2-3+deb13u5_amd64.deb
├── keys/
│   ├── pve-host/                  # Existing three SSH host key pairs
│   └── authorized/{jared,fran,codex}/authorized_keys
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

Rebuild and reverify the USB after SSH key, authorization, script, PVE-version, package, or RS changes. Jared requested restoration of the current root authorization, including its previously flagged entry; identify and verify the intended clients during recovery. The builder creates the base bundle only; it does not automatically add or refresh `pve-host-snapshot/`. The prepared physical USB was separately supplemented with the verified PVE staging snapshot and PVE Restic password on 2026-12-18. Rotom Restic passwords, NAS administration credentials, Infisical decryption inputs, and other private inputs are not included by this preparation.

## Run at the replacement PVE console

**PVE — Jared executes**

Use a clean PVE 9.2 amd64 installation, a selected blank destination disk, and an independently verified installer. During the PVE installer, configure `vmbr0` with `192.168.1.68/24`, gateway `192.168.1.1`, and DNS `192.168.1.1` only after confirming the old PVE and Rotom cannot return with conflicting identities. Confirm the NAS export and network on the replacement hardware. The bootstrap checks the address and NAS but does **not** configure the bridge or select a NIC. It refuses a host containing any VM or container.

Mount the recovery USB at a verified location **other than `/mnt`**, so it does not obscure PVE's storage mountpoints. Keep the physical console open. The bundle itself is the directory containing `pve-bootstrap` and `keys/`:

```bash
bash /media/EXACT-USB-MOUNT/pve-recovery/pve-bootstrap /media/EXACT-USB-MOUNT/pve-recovery
```

The script checks the empty-host condition, backed-up key pairs, account and SSH-policy conflicts, and the pinned offline sudo package. After `REBUILD`, it creates or verifies `jared`, `fran`, and `codex`, sets missing passwords interactively, restores their public-key authorizations and existing PVE host identity, and creates the documented sudo and PVE Administrator grants for Jared and Fran. New accounts use Bash initially; restore the documented Zsh setup later through [07](../runbook/07-Users-and-Permissions.md#codex-interactive-shell-configuration). The helper refuses a cluster, preserves the fresh root authorization, and restores selected root identity and trust files. It saves original files and a metadata manifest in the root-only host-key rollback directory under `root-ssh/`. It attempts rollback if its own write fails. An interruption or later bootstrap failure can leave partial changes: keep the console open and inspect that backup and the PVE-managed files before retrying. It does not install or activate backup jobs.

Test Jared, Fran, `codex`, and intended root access from appropriate separate trusted clients and confirm the existing host fingerprint before entering `SSH-VERIFIED`. If access fails, keep the console open; restore the exact saved host-key files from the printed rollback directory, validate `sshd -t`, reload SSH, and investigate the `root-ssh/` backup and its manifest before continuing. The host-key rollback alone does not undo root SSH changes. Do not paste credentials or private keys into a chat or evidence log.

The next stage verifies the PVE address, adds or checks the exact NFS storage definition, checks the live NFS source, protocol and client address, and lists VM 100 archives. Select the exact archive and destination after checking capacity and the incident's recovery point. The script requires the documented single NIC/MAC/bridge; a different configuration stops for manual review. After `RESTORE`, it verifies the full archive stream, restores VM 100 stopped, disables its automatic startup, disconnects its NIC, and verifies those settings. If a restore fails, preserve any partial VM and volumes for inspection; do not rerun over them or delete them blindly.

Before starting Rotom, continue with [total-loss guide phases 8–10](PVE-and-Rotom-Total-Loss-Recovery.md#phase-8---restore-vmid-100-in-isolation): review the selected archive, VM hardware, passthrough and isolation, then verify the guest and network identity. After Codex on Rotom can reach PVE through its restored dedicated key, use the total-loss guide to reconstruct the existing PVE workers, backup jobs, maintenance, and monitoring. The backup preservation rule still reserves backup configuration and activation to Jared; the script does not start, stop, or change existing backup jobs.

## Evidence and limitations

On 2026-12-20, the candidate root SSH restoration logic was exercised with synthetic keys on a fresh disconnected PVE 9.2 VM. It updated the real PVE cluster filesystem and both the restored test key and the fresh PVE key authenticated to localhost, including after reboot. Isolated filesystem tests also exercised rollback and refusal conditions. The final standalone helper guard and rollback refinement were added after that VM test; the final unmodified bootstrap and external user SSH paths still need an end-to-end rehearsal. The temporary VM and storage were removed, and production VM 100 remained running.

The 2026-12-18 synthetic test used a disconnected nested PVE 9.2 VM, a test-only local NFS export and a 64 MiB synthetic VMA. It checked account IDs, permissions and ACLs, local SSH logins, offline sudo installation, stop conditions, storage registration, archive verification, and a stopped/disconnected synthetic restore. Its independent-client confirmation and test mount client address were simulated.

A separate rehearsal fully verified the real NAS archive `vzdump-qemu-100-2026_12_18-11_42_46.vma.zst`, extracted it to temporary USB storage, and booted its restored Rotom disk into a minimal shell on a network isolated from production. The real recovery bundle installed the existing PVE host keys in a nested test PVE; from the restored Rotom copy, the existing `codex-pve` client key and host trust authenticated as `codex` to that test host. This used a test-only copy of the bootstrap with the former-host-offline confirmation removed; the real archive was extracted separately, not restored by the script. Jared and Fran independent-client logins, a normal Rotom service boot, real NAS access by the isolated PVE, replacement hardware, and one complete unmodified script run remain unverified. The source archive and backup jobs were unchanged.

After exact-target checks, the temporary PVE and restored Rotom VMs, their test disks, isolated bridge and temporary storage definition were removed. The 128 GB USB was reformatted as ext4 `PVE_RECOVERY` and its original 13-file unencrypted recovery bundle restored and verified; reformatting is not secure erasure. Later on 2026-12-18, current PVE Restic snapshot `c5476883` was restored with `--verify` into isolated memory; all 118 recovered regular files matched current local staging. The resulting staging archive and a verified copy of the existing PVE Restic password were added separately to `pve-host-snapshot/` on the USB. All live regular files in `/usr/local/sbin`, `/usr/local/bin`, and `/etc/systemd/system` were represented in the staging tree, and the staged files in those trees matched live. Restore only to a new empty review directory and reconcile hardware-specific files; do not overlay `/` or `/etc/pve`. The snapshot and password copies become stale when their sources change. This USB holds recovery files and is not a PVE installer. Rehearse the full unmodified flow under the current recovery policy before relying on this candidate.
