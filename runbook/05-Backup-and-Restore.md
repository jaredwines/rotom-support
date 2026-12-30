# 05 - Backup and Restore

**Documentation set:** Rotom Support
**Document role:** Canonical source for Restic backup architecture, scope, retention, verification, restore evidence, and recovery boundaries
**Recovery scope:** current Rotom guest, PVE host, whole-VM backups, and NAS protection boundaries; dated pre-migration evidence
**Baseline verified:** Mixed evidence dates; see section-level evidence notes  
**Documentation updated:** 2026-12-29 — Record Semaphore SQLite recovery limits
**Related canonical sources:** `01-Rotom-Server-Inventory.md`, `04-NAS-and-Storage.md`, `06-Maintenance-and-Automation.md`, `07-Users-and-Permissions.md`
**Index:** [01-Rotom-Server-Inventory.md](01-Rotom-Server-Inventory.md)  
**Maintenance rules:** [00 — RS maintenance contract](00-Rotom-Change-Log.md#current-documentation-maintenance-rules)

**Protected dated history:** [09 — RS change history](09-RS-Change-History.md#change-history)

## Backup Preservation Rule

Manual backup execution, repository changes, backup-system reconstruction, and backup job or schedule changes require a human operator authorized for the specific action. Follow the applicable procedure, approval gates, and credential boundaries.

AI agents must leave all Rotom and PVE Restic and VM backups and their settings alone. Never delete, edit, overwrite, move, forget, prune, or otherwise alter backups; change backup settings, retention, or schedules; or enable, disable, start, or stop backup jobs. There are no standing AI exceptions. A narrowly scoped one-time exception is recorded below; all other restrictions remain in force. Read-only inspection and isolated restores that leave the backup source unchanged are allowed.

**One-time AI exception, 2026-12-27:** Jared authorized updating the existing PVE Restic worker's source scope to include PVE's validated `/home/ai/rollback/` tree. This permitted the worker source change and its deployment only. It did not authorize manually launching the production worker, changing the repository, snapshots, credentials, retention, schedule or job state, or changing Rotom Restic. The first scheduled snapshot after deployment remains pending verification.

**Limited operator-run exception, 2026-12-20:** Jared authorized the candidate [PVE recovery bootstrap](../guide/PVE-Recovery-Online-and-USB-Methods.md#run-the-recovery-bootstrap-at-the-replacement-pve-console) to reconstruct and activate the reviewed replacement PVE Restic and VM backup schedules before the ordinary Phase 20 gate. The authorized operator verifies Rotom services, reviews the schedules, and separately enters `ENABLE-SCHEDULES`; persistent timers may run immediately and retention may prune backups. This does not authorize AI to operate or change production backup jobs, repositories, credentials, or settings. Isolated synthetic fixtures may exercise the script without production sources.

Existing scheduled jobs must keep running as configured to provide current backups. Their retention settings can automatically prune older backups: Rotom Restic runs `forget --prune`, PVE Restic applies repository retention, and the Proxmox VM job has retention configured. AI agents must not manually launch, stop, or change these jobs. Report schedule or retention concerns to Jared; do not change the backup system.

## Local Change Rollback Bundles

**Agreed policy, rollout incomplete (2026-12-27):** Rotom and PVE use the same local path and bundle rules independently. Each host's path is `/home/ai/rollback/`; there is no host-named subdirectory and no cross-host copy or synchronization. A local bundle is a convenience for restoring the exact nonsecret files changed by one approved task. It is not a system backup, an independent recovery copy, or authorization to change either host.

The standard bundle layout is:

```text
/home/ai/rollback/
└── YYYY-MM-DD-short-change/
    ├── manifest.txt
    ├── before/
    │   └── <pre-change file copies in a path-preserving layout>
    └── SHA256SUMS
```

Use one unique date-and-change directory per task. Never overwrite or reuse an existing bundle; if the proposed path already exists, stop and choose a unique task suffix. Store only exact pre-change copies needed for that task's rollback, including nonsecret text or binary files when required. Keep each copy under `before/` using the original absolute path below that directory, without the leading `/`. `manifest.txt` records the host, date and change, original paths, original owner/group/mode, any ACL or extended metadata required for restoration, the hash-verification result, the expected restore owner, and the safe restore steps. `SHA256SUMS` covers the manifest and every copy; regenerate it after any bundle edit. If required ownership, ACLs, xattrs, capabilities, symlink targets, or other file semantics cannot be captured and restored safely, do not treat the bundle as sufficient rollback.

The rollback root, every bundle directory, and every nested directory are `ai:ai` mode `0700`; files inside are `ai:ai` mode `0600`. Restore original ownership, permissions, and other recorded metadata only as part of the separately authorized task recovery. Keep secrets and credentials out: no passwords, tokens, private keys, vault/session material, secret-bearing configuration, databases, application or user data, Restic data, VM archives, or NAS backups. Do not stage broad directory trees when exact files are sufficient. Cleanup is manual and exact-target only after a separate review; do not rely on `/tmp` for retention or add age-based cleanup.

This local path does not change VM, NAS, or USB backup scope, jobs, retention, or recovery claims. On 2026-12-27, Jared granted a one-time exception to add PVE's validated `/home/ai/rollback/` tree to the existing PVE Restic staging scope. This exception changes the worker's captured source only; it does not authorize manually running the worker, changing the repository, snapshots, credentials, retention or schedule, or changing Rotom Restic. Rotom's rollback root remains outside that separate PVE scope. Existing rollback files are not moved or reorganized by this policy.

**PVE — authorized operator**

During `REBUILD`, the guarded bootstrap creates `/home/ai/rollback/` as UID:GID `1002:1002`, mode `0700`, if it is absent. Before changing accounts or SSH files, it rejects an existing symlink, non-directory, or directory with unexpected owner or mode. After account reconstruction it verifies the result and does not change contents of a correct existing directory. A focused synthetic test covers create, preserve, wrong owner/mode, non-directory and symlink cases. Bootstrap creates the root only; it does not restore bundles or manage the PVE Restic scope described below.

**Host status, checked 2026-12-27:** Rotom's `/home/ai/rollback/` remains `ai:ai` mode `0700` and contains the existing updater copy `rotom-support-sync.before-transaction-copy-cleanup-20261227` as `ai:ai` mode `0600`; it is outside PVE's Restic scope. PVE's rollback root was empty before this change. Before modifying the worker, its exact root-owned mode-`0700` copy was saved in `/home/ai/rollback/2026-12-27-pve-restic-rollback-scope/`, owned by `ai:ai`; `SHA256SUMS` passed and the manifest records the original worker hash and restore metadata. The worker source now validates that the rollback tree is a real AI-owned directory tree containing only AI-owned directories at `0700` and regular files at `0600`, stages it with metadata preserved at `/var/backups/pve-restic-recovery/files/home/ai/rollback`, and fails before repository backup/retention if validation fails. The installed PVE worker matches the tracked RS source by SHA-256 and remains `root:root 0700`; `bash -n` and isolated synthetic validation, staging, Restic backup, and restore checks passed. The service was inactive and timer active at verification; the next scheduled run is 2026-12-28 04:00 PST. No production Restic job ran after the worker change, so no current snapshot yet proves the new scope; verify the first scheduled run and restore the selected rollback bundle into an isolated temporary path before relying on this protection. The repository, existing snapshots, credentials, retention, and schedule were not changed. The USB remains unprepared and was not changed; the recovery bootstrap does not restore these bundles. This is the only one-time exception to the human-operator requirement for PVE backup changes in this task.

## Navigation and Authority

- Start with the task router and applicable procedure below. Check its current-state inputs and the preservation rule before acting.
- Use **Restore Procedure** for recovery planning, while verifying the selected recovery point and current target paths before action.
- Treat **Recovery-Critical Historical Evidence** as evidence; it does not prove that a snapshot, local artifact, mount, or credential path still exists.
- Review **Recovery Limitations and Outstanding Work** before relying on a protection domain.
- For complete loss of the PVE computer, use the supplementary RS [PVE and Rotom Total-Loss Recovery guide](../guide/PVE-and-Rotom-Total-Loss-Recovery.md#emergency-recovery-path). When AI assistance is available, its [AI-Assisted Recovery Bootstrap](../guide/PVE-and-Rotom-Total-Loss-Recovery.md#ai-assisted-recovery-bootstrap) provides a copy-ready coordination prompt with the same authority and stop boundaries. The guide orchestrates recovery but is not a canonical operational fact owner; this document retains ownership of backup architecture and ordinary restores.
- This file owns backup and restore claims; storage locations, automation schedules, and privilege boundaries remain canonical in documents 04, 06, and 07.

## Start by Task or Symptom

| Task | Procedure |
|---|---|
| Inspect Rotom Restic status or prepare a manual run for the authorized operator | [Run and Verify Rotom Restic Backup](#run-and-verify-rotom-restic-backup); AI inspection only, manual execution by the authorized operator |
| Prove a complete Rotom Restic snapshot can be restored and its databases opened | [Rehearse a Complete Rotom Restic Restore in Isolation](#rehearse-a-complete-rotom-restic-restore-in-isolation) |
| Plan or verify recovery of everything hosted at `secrets.rotom.casa` | [Complete Infisical Recovery Plan](#complete-infisical-recovery-plan) |
| Investigate a failed scheduled backup | Perform the runbook preflight, then inspect the owning timer/service in [document 06](06-Maintenance-and-Automation.md#investigate-a-failed-timer-or-automation) |
| Verify repository structure or full pack readability | [Repository Assurance Procedure Status](#repository-assurance-procedure-status); the current bounded procedure remains **Needs Verification** |
| Restore data | Select a known recovery point and restore to an isolated restricted staging location before planning live replacement |
| PVE Restic or Rotom VM VZDump work | Use the PVE sections in this document. **PVE — authorized operator** applies to backup actions. |
| Rebuild from blank replacement hardware | Use the supplementary [PVE and Rotom Total-Loss Recovery guide](../guide/PVE-and-Rotom-Total-Loss-Recovery.md#emergency-recovery-path) |
| Prepare or use PVE Recovery online or by USB | [PVE Recovery start path](../guide/PVE-Recovery-Online-and-USB-Methods.md#start-here); synthetic bootstrap rehearsal and separate real archive/SSH checks; neither current Online nor USB flow has completed a full first run on replacement hardware; PVE operator executes |
| Coordinate blank-hardware recovery with AI | Use the guide's optional [AI-Assisted Recovery Bootstrap](../guide/PVE-and-Rotom-Total-Loss-Recovery.md#ai-assisted-recovery-bootstrap); AI does not replace RS, credentials, human approval, or the manual fallback |

## Complete Infisical Recovery Plan

**Proposed, 2026-12-14 — plan only; no complete recovery is claimed.** The target is the entire self-hosted Infisical service at `secrets.rotom.casa`, including its organizations and users, projects, environments, folders, secret values and versions, audit history to the selected recovery point, access policies and memberships, machine identities and integrations, and the protected inputs needed to decrypt and operate it. Include any Infisical data that the live installation stores outside PostgreSQL only after identifying it. A secret copied from Infisical to a downstream service is a separate runtime input; restoring the vault alone does not update that service. This plan does not inventory or escrow unrelated secrets that are not in Infisical or required to bootstrap its recovery.

**Starting architecture and boundary.** [Document 02's current Infisical service contract](02-Docker-Services.md#2-current-service-contracts) records the reviewed Compose file at `/srv/rotom/stacks/platform/infisical/compose.yaml`, pinned application/PostgreSQL/Redis images, appdata under `/srv/rotom/appdata/platform/infisical`, protected backend/bootstrap inputs under `/srv/rotom/secrets/platform/infisical`, and loopback port `127.0.0.1:8871`. [Document 03](03-Network-and-Domains.md#2-current-access-paths) owns the Caddy HTTPS route. Rotom Restic's configured `/srv` selection includes these roots, but snapshot creation and application health do not prove that all current vault contents can be decrypted and retrieved after restore. The December 8 isolated restore proved file recovery, PostgreSQL/Redis startup, database checks, and Infisical health `200`; authenticated sign-in and secret retrieval from that recovered instance were not tested. The latest documented snapshot on December 14 preceded that day's 50-entry personal recovery expansion. Verify the selected snapshot at execution time. The [Backup Preservation Rule](#backup-preservation-rule) forbids AI from starting, stopping, changing, or pruning backup jobs or repositories.

**Separate personal recovery copy, 2026-12-20:** Jared chose personal Bitwarden as the first retrieval path for individual copied recovery files and Infisical as their source of record. Exact-ID readback comparisons passed for the 148 listed project entries; Jared reported independent Bitwarden/MFA access and a representative independent-device public-key recovery test. [Document 07](07-Users-and-Permissions.md#personal-ssh-file-recovery) owns the inventory, procedures and limits. This copy is not a complete Infisical restore: it does not preserve versions, policies, identities or integrations, and inaccessible scopes remain unverified. The PVE USB is a separate offline copy only of its included PVE materials and was not changed in this work.

### Prepare a provable recovery source

1. **Inventory the live service without exposing values.** With authorized access, enumerate every organization, project, environment, folder, secret, version/history needed for recovery, import, user and service identity, role, policy, integration, and external dependency. Record non-secret identifiers and counts by scope, the authoritative source and consumer, and the last verified time. Use exact lookups where a broad listing or export is incomplete. Record which fields are actually persisted in PostgreSQL versus an external provider or protected file; do not assume the database alone is complete. Keep credentials, secret values, value hashes, cookies, and private keys out of RS, terminal transcripts, and Linear. Reconcile discrepancies before calling the inventory complete.
2. **Prove independent bootstrap.** From a device that does not depend on Rotom or Infisical, identify and test the approved retrieval path for the Rotom Restic password, NAS/repository access, PVE/Rotom administrator access, Infisical sign-in and MFA recovery, and the exact protected encryption/bootstrap inputs. Store only custodian and locator metadata for these Infisical recovery inputs in RS or its offline recovery record; never store the only decryption credential inside the vault or backup it unlocks. Separately, Jared authorized the USB Recovery drive to carry unencrypted copies of the existing PVE SSH host keys; see the [PVE Recovery guide's USB preparation section](../guide/PVE-Recovery-Online-and-USB-Methods.md#usb-recovery-prepare-the-usb-while-rotom-and-secrets-are-available). This does not authorize placing Infisical decryption inputs on that USB. If any prerequisite is unavailable, record the recovery branch it blocks rather than inventing a value or resetting the service.
3. **Select and verify a current recovery point.** After the scheduled job creates a recovery point newer than the latest required vault change, inspect the exact snapshot identity/time and its file list for Compose, appdata, PostgreSQL, Redis, and protected inputs. Check repository readability under the existing read-only assurance procedure. Respect the backup source and retention policy; AI may not trigger the worker or change the repository. For loss of the NAS/site, a NAS-hosted Restic snapshot is in the same failure domain. A whole-site recovery claim requires an independently surviving protected copy of all Infisical data and bootstrap material, with a separately approved storage and backup-policy decision. The accepted on-site backup scope does not provide that claim today.
4. **Rehearse an isolated full-service restore.** Restore the selected snapshot with verification into a unique restricted staging tree, without touching production files. Use the recorded pinned images and reviewed Compose/runtime inputs on an isolated network with no published production identity, routes, automatic jobs, or external integrations that could write to live systems. Validate PostgreSQL consistency and a logical dump, Redis/application startup, and health. Then authenticate as an authorized human and a representative machine identity, prove intended project access and denial across the personal/project boundary, enumerate every inventoried scope, and compare every required current secret value and recoverable version with the selected live or pre-loss source in memory where safe. Verify organization, membership, identity, integration, and audit-history metadata against the inventory. Record pass/fail and scope counts only; if an item cannot be retrieved or compared, mark it unverified. A health `200` or database table count alone is insufficient. Safely remove only the exact disposable test resources after evidence and separate cleanup authorization.
5. **Resolve gaps and maintain the proof.** Investigate absent scopes, stale values, incomplete listings, missing encryption inputs, authorization failures, version loss, and external integrations before relying on this recovery path. Update the inventory and rehearse affected classes after a vault upgrade, key rotation, project or identity change, backup-scope change, or restore procedure change. Keep a separate offline RS copy and a tested manual path so recovery does not require this AI assistant or the failed vault.

### During an actual loss

1. **Preserve and choose sources.** Fence the old host or prove it cannot return; record the incident, surviving systems, exact repository/snapshot identity, expected data-loss window, and whether compromise is suspected. Preserve original backups and surviving vault state. A compromised identity needs its owning revocation/rotation procedure; do not revive it blindly from an older snapshot. If no suitable surviving source or required bootstrap credential exists, stop and record the unavailable contents.
2. **Restore infrastructure before exposing Infisical.** If PVE/Rotom are lost but the NAS survives, follow the [PVE and Rotom Total-Loss Recovery guide](../guide/PVE-and-Rotom-Total-Loss-Recovery.md#emergency-recovery-path) through its source, isolation, consistency, and activation gates. Stage only the selected Infisical paths and protected inputs under the [Restore Procedure](#restore-procedure), reconcile VM/Restic timestamps, and keep production DNS, Caddy route, listeners, jobs, and external integrations inactive until the recovered instance is verified. If the NAS is also lost, use only a verified independent recovery source; without one, the original vault contents cannot be recovered from Rotom Restic.
3. **Verify the whole restored vault before promotion.** Repeat database and application checks, authenticated human sign-in and MFA, machine identity access, project/environment/folder/secret inventory, exact retrieval across all required scopes and history, and positive and negative access checks. Compare with the pre-loss metadata register and an approved surviving source; label any post-snapshot changes as an explicit loss window. Test the `secrets.rotom.casa` TLS route only after the isolated instance passes and production identity reuse is approved. Preserve the previous target and rollback source until the replacement is accepted.
4. **Close with evidence, not an assumption.** Record the snapshot and restored component versions, sanitized completeness matrix, access results, missing or irrecoverable items, and operator acceptance. Update RS from verified state. Replenish approved independent recovery material only through its custodian. Fresh backup creation and backup-system reconstruction require an authorized operator under this document’s preservation rule.

**Current readiness gaps:** A complete live inventory of every Infisical organization, project, scope, identity, version, and integration has not been captured. The 2026-12-14 read-only personal-project audit found 104 accessible names, but the two Blastoise `UNASSIGNED_ID_ED25519_ROTOM_WINDOWS_{PRIVATE,PUBLIC}` values were not valid Base64 file copies; four of 54 Rotom/Gateway/NAS file copies differed from their live sources. These are contents-quality findings, not evidence that the vault database is corrupt or authorization to remove entries. A post-expansion recovery point, independent bootstrap retrieval, restored-instance authenticated lookup, and independent whole-site source remain unverified. Do not mark this plan or full vault recovery as tested until its gates pass.

## Run and Verify Rotom Restic Backup

### 1. Outcome

The existing scheduled Rotom Restic job continues to run under its configured policy. AI agents may inspect the timer, service, and repository read-only, but must not launch or stop the worker because it applies retention and prune. Source data, existing snapshots, and repository internals must not be edited.

### 2. Use this runbook when

- the authorized operator needs the documented manual Rotom host backup instructions; AI must not execute them;
- the scheduled Rotom Restic Backup must be verified;
- the backup timer or service reports failure;
- a backup must be checked before maintenance.

Do **not** use this runbook for:

- PVE Restic Backup;
- Rotom VM VZDump backup;
- NAS-side snapshots;
- restoring over live application data;
- changing include/exclude files, credentials, retention, or repository location;
- deleting, moving, or reorganizing Restic repository internals.

### 3. Impact and authorization

The backup reads configured Rotom paths, refreshes restricted system-information files under `/var/backups/system-info`, creates transactionally consistent copies of the configured CaddyUI, Command Center, Sambee, Home Assistant, and Audiobookshelf SQLite databases, writes a tagged Restic snapshot, then runs `forget --prune` under the installed retention policy. This removes existing snapshots outside the configured retention set. AI agents must leave this worker and its settings alone. It can use significant disk, CPU, NAS I/O, and time.

The latest documented worker correction and successful manual run are retained in [Recovery-Critical Historical Evidence](#6-recovery-critical-historical-evidence). The next timer-triggered run completed on 2026-12-08 03:07 PST with snapshot `7be18512` and retention/prune success. A complete isolated restore and database-layer rehearsal, followed by a scoped Infisical app/database restore, passed against that snapshot later on 2026-12-08; see the [dated evidence](#6-recovery-critical-historical-evidence). These tests do not prove NAS-resident payload recovery or future snapshot availability.

On 2026-12-09, Jared's personal SSH recovery files were imported into a separate Infisical project after that day's scheduled Rotom Restic run. Live Infisical retrieval and byte-level reconstruction passed, but no later Restic snapshot has yet been verified to contain the imported project. The next enabled timer run was scheduled for 2026-12-10 03:05 PST when checked on 2026-12-09. Jared accepted the existing schedule without a new backup check for this task. Leave the backup job unchanged under the preservation rule; verify a later snapshot before claiming this new project is protected by a current Restic recovery point. [Document 07](07-Users-and-Permissions.md#personal-ssh-file-recovery) owns the key inventory, access, and staged-copy cleanup state.

On 2026-12-14, the authorized Rotom, Gateway, and NAS expansion added 50 Base64 recovery entries to the separate personal Infisical project. The backup worker selects `/srv`, which contains Infisical's database and application data; its current exclusions do not target that data. The Restic timer was enabled and active, its service inactive with last result `success`, and its next activation scheduled for 2026-12-15 03:01 PST. The latest listed snapshot, `370e8edc`, was created on 2026-12-14 at 03:07 PST, before the expansion. Neither the configured source selection nor that earlier snapshot proves subsequent recovery of the new entries. Leave the backup job unchanged under the preservation rule; after a later scheduled run, verify a newer recovery point includes the protected Infisical data before claiming coverage of this expansion. [Document 07](07-Users-and-Permissions.md#personal-ssh-file-recovery) owns the entry inventory and exact-byte checks.

On 2026-12-17, the personal recovery project was recreated and live retrieval verified the rebuilt SSH inventory and the separately stored GitHub App PEM. An evening inventory check on 2026-12-17 found that the newest Rotom Restic snapshot, `69dbc388` at 03:01:54 PST, preceded the rebuild. The last service result was success and the next scheduled run was 2026-12-18 at 03:07:11 PST. At the time of the check, no post-rebuild recovery point or outage restoration had been verified. Jared closed the SSH recovery work without requiring a follow-up snapshot check. The recorded verification covers live recovery copies. Earlier backup evidence is historical and does not establish coverage for this replacement project. See [document 07](07-Users-and-Permissions.md#personal-ssh-file-recovery) for current scope and restore locators.

**Personal Bitwarden recovery, verified 2026-12-20:** `Rotom Recovery / Restic` contains the personal-vault item `Restic repository password — Rotom and PVE`. Exact-ID readback matched the Rotom password file privately. Jared reported that PVE uses the same password; the PVE source was not independently compared. Keep independent Bitwarden and MFA access and recheck the copy after an authorized credential change. This evidence does not prove repository readability or authorize backup operations.

The repository password file is `/etc/restic/restic-repository-password`. Do not change or rotate this password as part of routine backup work; changing it can make the existing repository inaccessible. An authorized copy is in the dedicated Rotom Infisical project. Keep the local file root-only, and never print the value, place it in chat, logs, or documentation, or expose snapshot contents in routine evidence.

### 4. Canonical current-state inputs

| Item | Current contract |
|---|---|
| Manual launcher | `/usr/local/bin/backup-restic-to-nas` |
| systemd service | `rotom-restic-backup.service` |
| timer | `rotom-restic-backup.timer`; [schedule and activation owner: document 06](06-Maintenance-and-Automation.md#1-current-maintenance-and-automation) |
| worker | `/usr/local/sbin/rotom-restic-backup` |
| mount | `/mnt/nas-rotom-restic-backup` |
| repository | `/mnt/nas-rotom-restic-backup/rotom-restic-backup` |
| retention | automatic snapshots: 7 daily, 4 weekly, 12 monthly, followed by prune |

Rotom Restic Backup protects configured VM-local host/application state. `/mnt` is excluded; NAS-resident Libraries/Paperless media and the repository itself are separate protection domains.

### 5. Read-only preflight

**Read-only**

```bash
systemctl is-enabled rotom-restic-backup.timer
systemctl is-active rotom-restic-backup.timer \
  rotom-restic-backup.service
systemctl list-timers rotom-restic-backup.timer --all --no-pager
systemctl status rotom-restic-backup.service --no-pager
sudo journalctl -u rotom-restic-backup.service -n 120 --no-pager
findmnt -M /mnt/nas-rotom-restic-backup -t nfs,nfs4 \
  -o TARGET,SOURCE,FSTYPE,OPTIONS
df -h / /var /mnt/nas-rotom-restic-backup
pgrep -af '(^|/)(restic|rotom-restic-backup)( |$)' || true
sudo stat -c '%U:%G %a %n' \
  /usr/local/bin/backup-restic-to-nas \
  /usr/local/sbin/rotom-restic-backup \
  /etc/restic/include.txt \
  /etc/restic/exclude.txt \
  /etc/restic/restic-repository-password
```

List snapshot metadata without printing secret contents:

**Read-only**

**Credential-sensitive**

```bash
sudo env \
  RESTIC_REPOSITORY=/mnt/nas-rotom-restic-backup/rotom-restic-backup \
  RESTIC_PASSWORD_FILE=/etc/restic/restic-repository-password \
  restic snapshots --host rotom --tag automatic --latest 3
```

Expected result is an enabled/active timer, inactive oneshot service between runs, exact active NFS mount, no concurrent Restic process, protected control files, and readable snapshot metadata.

### 6. Stop conditions

The authorized operator must stop before a manual backup if any condition below applies. AI uses these checks only for inspection and must not start a backup even when they pass:

- another Restic process or `rotom-restic-backup.service` is active;
- the mount is absent, read-only, or from an unexpected source;
- the repository path or credential-file path differs from the current contract;
- `/`, `/var`, the NAS, or repository lacks safe working capacity;
- required SQLite source databases are missing or report integrity problems;
- include/exclude configuration or worker content differs unexpectedly;
- the repository reports corruption, an unexplained lock, missing packs, or another writer;
- the requested task is actually PVE, VZDump, NAS snapshot, or restore work.

Do not use `restic unlock`, `repair`, `forget`, `prune`, or repository-file deletion as an automatic preflight fix.

### 7. Procedure

**The authorized operator executes this entire subsection. AI agents may explain it and inspect the result, but must not run either launch method, even with operator approval.** The canonical interactive launcher executes the protected worker through `sudo`.

**Changes Rotom and protected storage/repository state**

```bash
/usr/local/bin/backup-restic-to-nas
```

Keep the session attached until the command exits. A successful run must complete both snapshot creation and the installed retention/prune phase with exit status zero.

For a disconnect-safe manually initiated run, use the existing systemd service instead of wrapping the worker in an ad hoc background process:

**Changes Rotom and protected storage/repository state**

```bash
sudo systemctl start rotom-restic-backup.service
```

Use only one launch method for a run. Never start the service while the launcher or another Restic process is active.

### 8. Verification

**Read-only**

```bash
systemctl status rotom-restic-backup.service --no-pager
sudo journalctl -u rotom-restic-backup.service -n 160 --no-pager
findmnt -M /mnt/nas-rotom-restic-backup -t nfs,nfs4 \
  -o TARGET,SOURCE,FSTYPE,OPTIONS
sudo env \
  RESTIC_REPOSITORY=/mnt/nas-rotom-restic-backup/rotom-restic-backup \
  RESTIC_PASSWORD_FILE=/etc/restic/restic-repository-password \
  restic snapshots --host rotom --tag automatic --latest 3
systemctl --failed --no-pager
```

Success requires:

- the command or service exited successfully;
- the backup output contains a completed snapshot rather than only a scan;
- the retention/prune phase completed without error;
- the newest automatic snapshot timestamp corresponds to the run;
- the repository remains reachable through the exact NFS mount;
- no new failed systemd unit or application failure appears.

Snapshot existence proves that Restic committed a snapshot; it does not by itself prove full-pack readability or end-to-end restoration. Use the isolated-restore procedure below for restore proof. A current bounded repository-check procedure is not yet documented; follow [Repository Assurance Procedure Status](#repository-assurance-procedure-status).

### 9. Rollback or recovery

A completed backup is not rolled back. AI agents must not delete or alter any snapshot or repository data, or run the worker, retention, or prune commands. The existing schedule applies retention and prune automatically.

If a run fails before committing a snapshot, source data should remain unchanged. Preserve the error and inspect the repository using supported Restic commands. Do not manually delete files from `data`, `index`, `keys`, `snapshots`, `locks`, or `config`.

If Restic reports a stale lock, first prove that no Restic process and no backup service is active. `restic unlock` changes repository metadata. AI must stop after read-only diagnosis and report the condition to Jared; operator approval does not permit AI to unlock or repair the repository. Repository recovery by an authorized operator requires a separately reviewed exact-target procedure. Never remove a lock file manually.

### 10. Troubleshooting branches

- **Backup mount absent:** follow the NAS mount runbook for `/mnt/nas-rotom-restic-backup`; do not run the Libraries container helper.
- **Service already active:** monitor it; do not start a second run.
- **Required SQLite database missing or invalid:** stop and repair the application/state discrepancy before backup.
- **Repository locked:** identify the holder read-only. If none exists, report the unexplained lock to Jared; AI must not unlock, repair, or delete lock files.
- **Snapshot succeeds but prune fails:** treat the run as incomplete, preserve logs, and inspect repository health/capacity before any retry.
- **No new snapshot:** confirm the exact exit status and full error. Do not infer success from an inactive oneshot service.
- **Repository check requested:** follow [Repository Assurance Procedure Status](#repository-assurance-procedure-status). Full-data reads are long, NAS-intensive operations; the historical successful checks below are evidence, not an executable current procedure.
- **Restore requested:** select and inspect a recovery point, restore into an isolated restricted staging location, verify it, and only then plan any live replacement.

### 11. Evidence to retain

Record the run time in `America/Los_Angeles`, launch method, mount source, service/command result, newest snapshot short ID and timestamp, retention/prune result, and outstanding errors. Do not record passwords, environment values containing secrets, private application data, or restored file contents.

### 12. Related documentation

- [05-Backup and Restore](05-Backup-and-Restore.md)
- [04-NAS and Storage](04-NAS-and-Storage.md)
- [06-Maintenance and Automation](06-Maintenance-and-Automation.md)
- [NAS mount recovery](04-NAS-and-Storage.md#diagnose-and-recover-a-configured-nas-mount)

### 13. Maintenance notes

Revalidate this runbook whenever the service/timer, launcher, worker, repository, mount, password-file path, include/exclude policy, SQLite staging set, retention, or backup scope changes.

## Repository Assurance Procedure Status

**Needs Verification:** RS records successful repository-structure checks, full-data reads, and isolated restores, but does not yet contain a current bounded execution procedure for repository-structure or full-pack checks. Do not reconstruct one from the historical results below or treat the task-router entry as permission to run it.

These assurance levels answer different questions: snapshot creation records a completed backup; a repository-structure check assesses repository consistency; a full-data read checks stored pack readability; an isolated restore verifies the selected recovered files and tested application/database behavior. None proves every other layer or current availability of a previously tested recovery point.

Until a separately reviewed procedure establishes exact repository/source identity, writer and lock handling, source-preservation behavior, resource/time limits, expected results, and evidence, AI should inspect existing status and logs read-only and report the missing procedure. Never add repair, unlock, retention, or backup-job actions as an implied prerequisite. The isolated restore procedure below remains separately supported within its stated scope.

## Rehearse a Complete Rotom Restic Restore in Isolation

### 1. Outcome and scope

Restore one exact Rotom snapshot into a new root-only staging tree, make Restic verify every restored file, run offline SQLite checks, and prove that restored Paperless PostgreSQL and RomM MariaDB state can recover, pass native checks, and produce logical dumps without exposing a network or touching production data.

Use this after important persistence, database-image, backup-scope, or Restic changes and whenever current end-to-end Rotom Restic evidence is required. It does not promote data, test NAS-resident `/mnt` payload, change repository policy, repair a repository, or replace VZDump, PVE, NAS snapshot, credential-retrieval, or authenticated application testing.

### 2. Impact and current inputs

The rehearsal reads the complete selected snapshot and creates a large temporary tree under `/var/backups`. It can consume substantial root-disk space, NAS I/O, CPU, and time. Database containers start only against the restored copy with `--network none`, no published ports, and restart disabled. Database crash recovery and integrity tooling may modify only that disposable copy.

The restored tree contains credentials, keys, personal data, databases, and application state. Keep it owned by root with mode `0700`, never copy contents into evidence, and remove it promptly after validation.

Current database inputs are:

- PostgreSQL data at `/srv/rotom/appdata/libraries/paperless/database`, image from `paperless-db`, and the non-secret `POSTGRES_USER` locator in restored `postgres.env`;
- MariaDB data at `/srv/rotom/appdata/libraries/romm/database`, image from `romm-db`, and restored `mariadb.env`, whose values must never be printed;
- transactionally consistent SQLite copies under restored `/var/backups/system-info/sqlite`.

The currently available SQLite sources are `command-center-library.db` from `/srv/rotom/appdata/platform/command-center/library.db`, `sambee.db` from `/srv/rotom/appdata/platform/sambee/data/sambee.db`, `audiobookshelf-absdatabase.sqlite` from `/srv/rotom/appdata/libraries/audiobookshelf/config/absdatabase.sqlite`, `caddyui.db` from `/srv/rotom/appdata/platform/caddyui/data/caddyui.db`, `home-assistant_v2.db` from `/srv/rotom/appdata/smart-home/home-assistant/home-assistant_v2.db`, and `zigbee.db` from `/srv/rotom/appdata/smart-home/home-assistant/zigbee.db`. The worker uses SQLite's online-backup API and verifies `PRAGMA quick_check` before atomic replacement. Use staged copies for application recovery; raw WAL-mode files under restored appdata are additional crash-consistency evidence, not the preferred database sources.

### 3. Read-only preflight and stop conditions

**Read-only**

```bash
systemctl is-active rotom-restic-backup.service
systemctl list-timers rotom-restic-backup.timer --all --no-pager
pgrep -a -x restic || true
findmnt -M /mnt/nas-rotom-restic-backup -t nfs,nfs4 \
  -o TARGET,SOURCE,FSTYPE,OPTIONS
df -h / /var/backups
sudo docker ps -a --format '{{.Names}}' | \
  rg '^recovery-(paperless|romm)-restore$' || true
for db_container in paperless-db romm-db; do
  image_id="$(sudo docker inspect "$db_container" --format '{{.Image}}')"
  test -n "$image_id" || exit 1
  sudo docker image inspect "$image_id" >/dev/null || exit 1
  printf 'LOCAL_IMAGE_PASS %s %s\n' "$db_container" "$image_id"
done
sudo env \
  RESTIC_REPOSITORY=/mnt/nas-rotom-restic-backup/rotom-restic-backup \
  RESTIC_PASSWORD_FILE=/etc/restic/restic-repository-password \
  restic snapshots --host rotom --tag automatic --latest 3
```

Proceed only when the backup service is inactive, no Restic process exists, the exact repository export is mounted, the next timer run leaves a safe window, the selected snapshot is unambiguous, and free root space exceeds its logical size with safe operating margin. Both exact image IDs used by the running database containers must already exist locally; a configured image tag can be absent even while its running image is available.

Stop on an unexpected mount or repository, active writer/lock, insufficient capacity, existing recovery-container name, missing restored secret locator, unavailable current image, or target that is not a new exact child of `/var/backups`.

### 4. Restore and verify every file

Choose and record an exact new staging path. The example prefix is a safety contract; replace its date and snapshot suffix deliberately.

**Changes Rotom**

**Credential-sensitive**

```bash
read -r -p 'Exact selected snapshot ID: ' ROTOM_SNAPSHOT
read -r -p 'Exact new /var/backups/rotom-restic-rehearsal-* path: ' ROTOM_STAGE
case "$ROTOM_STAGE" in
  /var/backups/rotom-restic-rehearsal-*) ;;
  *) echo 'Unsafe staging path' >&2; exit 1 ;;
esac
sudo test ! -e "$ROTOM_STAGE"
sudo install -d -o root -g root -m 0700 "$ROTOM_STAGE"
sudo env \
  RESTIC_REPOSITORY=/mnt/nas-rotom-restic-backup/rotom-restic-backup \
  RESTIC_PASSWORD_FILE=/etc/restic/restic-repository-password \
  restic restore "$ROTOM_SNAPSHOT" \
  --target "$ROTOM_STAGE" \
  --verify
sudo stat -c '%u:%g %a %n' "$ROTOM_STAGE"
sudo du -sh "$ROTOM_STAGE"
```

Success requires restore exit zero and completed `--verify`. Record the snapshot ID/time/size, restored object count, verified file count, durations, target metadata, and remaining space without listing restored contents.

### 5. Check restored SQLite databases

Run full integrity checks against the consistent backup copies and every restored application SQLite file. Output only status and relative path.

**Read-only**

```bash
sudo bash -c 'rehearsal_root=$1
while IFS= read -r -d "" db_path; do
  db_result=$(sqlite3 -readonly "$db_path" "PRAGMA integrity_check;" 2>&1)
  db_status=$?
  db_relative=${db_path#"$rehearsal_root"}
  if [ "$db_status" -eq 0 ] && [ "$db_result" = ok ]; then
    printf "PASS\t%s\n" "$db_relative"
  else
    printf "FAIL(%s)\t%s\t%s\n" \
      "$db_status" "$db_relative" "$db_result"
  fi
done < <(find \
  "$rehearsal_root/var/backups/system-info/sqlite" \
  "$rehearsal_root/srv/rotom/appdata" \
  -type f \( -iname "*.db" -o -iname "*.sqlite" \) \
  -print0 | sort -z)' _ "$ROTOM_STAGE"
```

Every selected database must report `PASS`. Treat a failed live-copy database separately from a failed transactionally consistent copy; never promote a failed database.

### 6. Validate restored Paperless PostgreSQL

These commands use the exact local image ID of the running Paperless database container, restored data, and only the non-secret restored role name. They do not publish a port or join a Docker network.

**Changes Rotom**

**Credential-sensitive**

```bash
PAPERLESS_IMAGE="$(sudo docker inspect paperless-db \
  --format '{{.Image}}')"
PAPERLESS_DB_USER="$(sudo awk -F= \
  '$1 == "POSTGRES_USER" {print $2}' \
  "$ROTOM_STAGE/srv/rotom/secrets/libraries/paperless/postgres.env")"
test -n "$PAPERLESS_DB_USER"
sudo docker image inspect "$PAPERLESS_IMAGE" >/dev/null
sudo docker run -d \
  --name recovery-paperless-restore \
  --network none \
  --restart no \
  --mount \
  type=bind,src="$ROTOM_STAGE/srv/rotom/appdata/libraries/paperless/database",dst=/var/lib/postgresql \
  "$PAPERLESS_IMAGE"
for readiness_try in $(seq 1 60); do
  if sudo docker exec -u postgres recovery-paperless-restore \
    pg_isready -q -U "$PAPERLESS_DB_USER"; then
    break
  fi
  sudo docker inspect -f '{{.State.Running}}' \
    recovery-paperless-restore | rg -qx true || exit 1
  sleep 1
done
sudo docker exec -u postgres recovery-paperless-restore \
  pg_isready -q -U "$PAPERLESS_DB_USER"
sudo docker exec -e PGUSER="$PAPERLESS_DB_USER" -u postgres \
  recovery-paperless-restore sh -c '
set -e
set -o pipefail
for restored_db in paperless postgres; do
  pg_dump --format=custom "$restored_db" | sha256sum >/dev/null
  printf "PG_DUMP_PASS %s\n" "$restored_db"
done
pg_amcheck --all --install-missing --on-error-stop
printf "PG_AMCHECK_PASS all\n"'
sudo docker inspect recovery-paperless-restore \
  --format 'STATUS={{.State.Status}} NETWORK={{.HostConfig.NetworkMode}} RESTART={{.HostConfig.RestartPolicy.Name}} PORTS={{json .NetworkSettings.Ports}}'
```

If readiness is not immediate, wait only while the container remains running and inspect sanitized logs. Success requires expected crash recovery if the backup captured a running database, logical dump passes for `paperless` and `postgres`, `pg_amcheck` success, `NETWORK=none`, `RESTART=no`, and no published ports.

### 7. Validate restored RomM MariaDB

The restored environment file is passed directly to the disposable container and must never be printed or included in evidence.

**Changes Rotom**

**Credential-sensitive**

```bash
ROMM_DB_IMAGE="$(sudo docker inspect romm-db \
  --format '{{.Image}}')"
sudo docker image inspect "$ROMM_DB_IMAGE" >/dev/null
sudo docker run -d \
  --name recovery-romm-restore \
  --network none \
  --restart no \
  --env-file \
  "$ROTOM_STAGE/srv/rotom/secrets/libraries/romm/mariadb.env" \
  --mount \
  type=bind,src="$ROTOM_STAGE/srv/rotom/appdata/libraries/romm/database",dst=/var/lib/mysql \
  "$ROMM_DB_IMAGE"
for readiness_try in $(seq 1 60); do
  if sudo docker exec recovery-romm-restore \
    healthcheck.sh --connect --innodb_initialized >/dev/null 2>&1; then
    break
  fi
  sudo docker inspect -f '{{.State.Running}}' \
    recovery-romm-restore | rg -qx true || exit 1
  sleep 1
done
sudo docker exec recovery-romm-restore \
  healthcheck.sh --connect --innodb_initialized
sudo docker exec recovery-romm-restore bash -c '
set -euo pipefail
if ! MYSQL_PWD="$MARIADB_ROOT_PASSWORD" \
  mariadb-check --all-databases --check --extended --user=root \
  >/tmp/recovery-mariadb-check.log 2>&1; then
  tail -200 /tmp/recovery-mariadb-check.log
  exit 1
fi
printf "MARIADB_CHECK_PASS all\n"
MYSQL_PWD="$MARIADB_ROOT_PASSWORD" \
  mariadb-dump --all-databases --single-transaction \
  --routines --events --triggers \
  --user=root |
  sha256sum >/dev/null
printf "MARIADB_DUMP_PASS all\n"'
sudo docker inspect recovery-romm-restore \
  --format 'STATUS={{.State.Status}} NETWORK={{.HostConfig.NetworkMode}} RESTART={{.HostConfig.RestartPolicy.Name}} PORTS={{json .NetworkSettings.Ports}}'
```

Success requires expected crash recovery, native readiness, extended table checks, a complete streamed logical dump, `NETWORK=none`, `RESTART=no`, and no published ports.

### 8. Safe stop, cleanup, and evidence

On failure, preserve sanitized logs and keep production untouched. Stop and remove only the exact disposable container names after retaining evidence.

**Changes Rotom**

```bash
for recovery_container in \
  recovery-paperless-restore recovery-romm-restore
do
  if sudo docker inspect "$recovery_container" >/dev/null 2>&1; then
    sudo docker stop -t 30 "$recovery_container"
    sudo docker rm "$recovery_container"
  fi
done
```

Review the exact staging path, confirm it is the disposable root-only tree created by this rehearsal, and obtain explicit approval before removing it. Type the complete literal path; do not use a variable, glob, shell substitution, or broad parent directory.

**Destructive — explicit approval required**

```bash
sudo rm -r --one-file-system -- /var/backups/rotom-restic-rehearsal-EXACT-DATE-AND-SNAPSHOT
```

Confirm the exact tree and containers are absent, root capacity returned, the backup timer remains active, the repository mount remains exact, and no unit failed.

Retain snapshot ID/time/size, repository identity, restore and verify counts/durations, target metadata, SQLite relative-path results, database image IDs/versions, PostgreSQL and MariaDB recovery/readiness/check/dump results, isolation proof, cleanup result, and outstanding application/NAS gaps. Never retain restored contents, environment values, passwords, private keys, cookies, or protected application data.

Rehearse again after Restic, PostgreSQL, MariaDB, Paperless, RomM, persistence paths, roles, images, backup scope, or repository behavior changes. A database-layer pass does not close NAS-media consistency, authenticated application, PVE, VZDump, credential-retrieval, or blank-hardware gates; it also does not change the accepted on-site failure-domain limit below.

<a id="7-restore-procedure"></a>

## Restore Procedure

1. Identify the failure domain and the authoritative source before changing anything.
2. Stop writers only when the selected application or restore method requires it.
3. Verify the selected Restic snapshot, VZDump archive, NAS snapshot, or raw image exists and matches the intended system and date.
4. Restore into an isolated target whenever practical. Never overwrite current production data merely to test recoverability.
5. Preserve numeric ownership, modes, ACLs, service identity, Compose paths, and non-creating NAS-bind protections.
6. Validate files and databases before promotion. Use application-native integrity checks where available.
7. Promote only the reviewed target, then verify the application, storage, network, proxy, and backup state.
8. Retain the command results, selected recovery identifier, checksums, and validation evidence.

Stop if the repository is locked by active work, credentials are unavailable, the target contains current data, the expected source is not the documented filesystem, or the requested action would require AI to change a backup setting, run or stop a backup job, alter repository state, or delete a recovery point. Those actions have no AI authorization exception. Any live application-data promotion requires its separately reviewed exact-target authorization and rollback plan.

<a id="1-current-recovery-architecture"></a>

## Current Recovery Architecture

Rotom recovery is layered. No single layer replaces another:

1. Rotom Restic Backup protects selected guest-local configuration and application state.
2. PVE Restic Backup protects PVE host configuration and recovery material.
3. Rotom VM Backup creates whole-VM Proxmox VZDump archives.
4. NAS snapshot/restore protects authoritative NAS payload excluded from guest Restic.
5. Historical application-aware artifacts and the pre-virtualization raw image provide additional dated recovery evidence.
6. The public `jaredwines/home-infrastructure-compose` repository preserves reviewed non-secret Compose configuration history and an off-site copy; it is supplementary only and cannot restore secrets, application state, Docker state, NAS payload, or a complete VM.

Select and verify an incident-appropriate recovery point before use. A successful scheduled job, repository check, archive decompression, or file listing is not by itself a complete restore rehearsal.

<a id="2-rotom-restic-backup"></a>

## Rotom Restic Backup

| Control | Current value |
|---|---|
| Repository | `/mnt/nas-rotom-restic-backup/rotom-restic-backup` |
| NAS export | `192.168.1.70:/Rotom_Restic_Backup` |
| Manual launcher | `/usr/local/bin/backup-restic-to-nas` |
| Worker | `/usr/local/sbin/rotom-restic-backup` |
| Service / timer | `rotom-restic-backup.service` / `rotom-restic-backup.timer` |
| Schedule / activation | [Document 06 — Current Maintenance and Automation](06-Maintenance-and-Automation.md#1-current-maintenance-and-automation) |
| Retention | 7 daily / 4 weekly / 12 monthly |
| Credential path | `/etc/restic/restic-repository-password`; contents never document |

The current source scope includes `/etc`, `/home`, `/root`, `/opt`, `/srv`, `/usr/local`, `/var/lib/docker/volumes`, and `/var/backups/system-info`, subject to the installed include/exclude files. `/mnt` remains excluded.

Seafile creates a root/platform-protected, gzip-compressed application-only dump of `ccnet_db`, `seafile_db`, and `seahub_db` under `/srv/rotom/appdata/platform/seafile/backups` through `rotom-seafile-mariadb-dump.timer`; [document 06](06-Maintenance-and-Automation.md#1-current-maintenance-and-automation) owns its schedule. That VM-local path is covered by the existing Restic source scope. The Seafile library payload remains on `/mnt/nas-cloud` and depends on the separate NAS snapshot policy in [NAS-Resident Application Data](#nas-resident-application-data). MariaDB, Redis, configuration, logs, and secrets remain VM-local.

The Seafile CLI client synchronizes only `shared-folder` to `/home/jared/seafile/shared-folder`; its private state is `/home/jared/.ccnet`. Both paths are within the existing `/home` Restic source scope. They are a local synchronized copy and client-recovery state, not the authoritative Seafile library payload or a substitute for the NAS snapshot layer.

Command Center's appdata and exact password file fall under `/srv`, while the worker also creates `/var/backups/system-info/sqlite/command-center-library.db` as the preferred transactionally consistent database copy.

Sambee's appdata and protected credential files fall under `/srv`; the worker creates `/var/backups/system-info/sqlite/sambee.db` as the preferred transactionally consistent database copy. This scope excludes the UniFi NAS payload and SMB appliance recovery.

Seerr's protected local application configuration, including its settings and SQLite database, is under `/srv/rotom/appdata/libraries/seerr/config` and is therefore included by the existing `/srv` source scope. No Seerr-consistent staging or isolated Seerr restore is documented; the user-facing request flow remains intentionally deferred.

Semaphore's persistent SQLite data is under `/srv/rotom/appdata/platform/ansible/semaphore`, and its protected application config is under `/srv/rotom/secrets/platform/ansible/semaphore-config`; both are within the `/srv` include, subject to the installed exclude file. The current worker stages the CaddyUI database and other listed SQLite databases, but not Semaphore's database. No Semaphore-consistent staging, isolated restore, or application recovery test is verified. Do not infer that broad `/srv` inclusion proves a transactionally consistent or usable Semaphore recovery point. The Backup Preservation Rule remains in force; any worker, schedule, or production-job change needs its separately authorized operator process.

The VM-local `/srv/rotom/backup-staging` path is absent. Historical references to local fast-rollback archives below that root do not establish current availability.

<a id="3-pve-restic-backup"></a>

## PVE Restic Backup

AI agents may inspect the PVE Restic repository read-only, but must not alter the repository, snapshots, credentials, retention, schedule, or job state, or manually launch or stop the worker. The existing schedule applies retention automatically and must keep running as configured. Jared granted a one-time exception on 2026-12-27 to update only the worker's source scope to include the validated PVE rollback tree. No manual backup, restore, forget, or prune was authorized or performed.

| Control | Current value |
|---|---|
| Repository | `/mnt/nas-pve-restic-backup/pve-restic-backup` |
| NAS export | `192.168.1.70:/PVE_Restic_Backup` |
| Worker | `/usr/local/sbin/pve-restic-backup` |
| Tracked worker source | `internals/tooling/pve-recovery/pve-restic-backup.sh` |
| Service / timer | `pve-restic-backup.service` / `pve-restic-backup.timer` |
| Schedule / activation | [Document 06 — Current Maintenance and Automation](06-Maintenance-and-Automation.md#1-current-maintenance-and-automation) |
| Staging | `/var/backups/pve-restic-recovery` |
| Rollback source and staged path | `/home/ai/rollback/` → `files/home/ai/rollback/` |
| Credential path | `/etc/restic/restic-repository-password` on PVE; prior owner-authorized USB copy verified 2026-12-18, but the drive was later formatted and remains unprepared as of 2026-12-27 |

Before rebuilding the staging directory, the worker checks `/home/ai/rollback/` is a non-symlink directory owned by `ai` at mode `0700`. Its descendants must be `ai`-owned regular files at mode `0600` or directories at mode `0700`; links and other file types stop the run. `cp -a` preserves the validated tree in staging. To recover a rollback bundle, restore a selected Restic snapshot into a private temporary directory, verify that bundle's `SHA256SUMS` and `manifest.txt`, and restore only the exact recorded pre-change files with their recorded metadata. Do not recursively overlay the restored rollback tree onto a live host. The USB/Online Recovery bootstrap does not restore these bundles.

The worker checks the exact NFS source before opening the repository. After the NFSv4.1 cutover, update the expected source when restoring the worker alongside the mount configuration. This one-time scope exception did not change the worker schedule or run the production job. Verify the first scheduled snapshot before relying on the new scope. Other PVE backup changes follow the [Backup Preservation Rule](#backup-preservation-rule).

<a id="4-rotom-vm-backup"></a>

## Rotom VM Backup

AI agents may inspect VM backup status and archives read-only, but must not delete or alter archives, or change, start, or stop the job, schedule, or retention settings. The existing schedule must keep running as configured; its retention can remove older archives automatically.

Proxmox job `rotom-vm-daily` protects VMID `100` on storage `nas-rotom-vm-backup`:

- Schedule and activation are owned by [document 06](06-Maintenance-and-Automation.md#1-current-maintenance-and-automation).
- Snapshot mode with zstd compression.
- `repeat-missed=0`.
- Retention: 7 daily / 4 weekly / 6 monthly.

Manual execution uses `/usr/local/bin/backup-rotom-vm-to-nas`, `rotom-vm-vzdump-manual.service`, worker `/usr/local/sbin/rotom-vm-vzdump-manual`, and lock `/run/lock/rotom-vm-vzdump-manual.lock`. Systemd owns the long-running job so it survives SSH disconnect.

<a id="5-nas-resident-application-data"></a>

## NAS-Resident Application Data

Seafile library payload is NAS-resident under `/mnt/nas-cloud/seafile-data`; MariaDB, Redis, configuration, logs, and secrets remain VM-local. The VM-local application-only MariaDB dump falls under Restic protection and its isolated restore passed on 2026-11-08. On 2026-12-08, Jared's UniFi Drive screenshots showed Cloud at 30/128 snapshots with a 128-snapshot count limit; [document 06](06-Maintenance-and-Automation.md#current-maintenance-and-automation) owns the daily schedule. NAS shell output identified the December 8 Cloud recovery point `ecf6685a-61f0-4342-81db-56a98464e091` and its `.data/seafile-data` tree. A Windows client copied that snapshot's small `seafile-data/current_version` file to a unique temporary location, matched its SHA-256 hash to the NAS source, and removed the temporary copy. This verifies one isolated NAS-file restore, not Seafile library-object recovery or compatibility with a VM-local database point.

Rotom Restic excludes `/mnt`. Authoritative Libraries data, including Paperless media, therefore depends on NAS-side protection.
Audiobookshelf media in `/mnt/nas-libraries/audiobooks` follows that NAS-side protection boundary. Its VM-local `/config` and `/metadata` are within the existing `/srv` Restic scope, and the worker stages its SQLite database consistently. NAS shell output identified the December 8 Libraries recovery point `12e5f7e4-67eb-4b2e-bbe4-bdd6d6ce0e22` and its `.data/audiobooks` directory. This verifies directory inclusion, not recovery of an audiobook file or playback; the live directory contained no regular file at the 2026-12-08 inspection.

Paperless VM-local database, broker, configuration, search data, consume/export paths, and protected inputs are under `/srv/rotom/{appdata,secrets}/libraries/paperless`. Authoritative media is `/mnt/nas-libraries/documents/paperless`. The earlier restored five-file media set matched its retained manifest before the 2026-10-20 layout migration. Two checksum-matched repair files and two controlled-import outputs then intentionally increased the live media set to nine files; that nine-file result is dated 2026-10-20 history, not a current count or replacement restore manifest. On 2026-12-08, read-only inspection found 13 Paperless document rows and 13 matching originals plus 13 thumbnails on the NAS; a separate zero-byte lock file is not a document. No file contents or document titles were read. Jared previously confirmed Libraries snapshot retention and an isolated restore outcome, but waived a fresh migration-specific snapshot. His December 8 UniFi Drive screenshots showed Libraries at 47/128 with a 128-snapshot count limit, and a NAS-side check found at least one nonempty file under the selected recovery point's `.data/documents/paperless`. This newer check did not copy a Paperless file or reconcile its contents with the VM-local database.

The Cloud and Libraries limits above are snapshot counts, not guaranteed days of retention. Screenshots also showed the three named backup shares at 47/128 with a 128-snapshot count limit; their content was not restored by this NAS check. Select a still-available, application-compatible recovery point before an incident restore.

On 2026-10-17 Jared declined a repeat NAS snapshot rehearsal because the existing workflow is accepted as working. Treat this as an owner acceptance decision, not as a new retained snapshot identifier, isolated-restore transcript, or application/NAS consistency proof.

The former Game Servers, Smart Home, and Hosted Websites NAS shares were retired on 2026-10-20 after Jared reported deleting those NAS drives. Their application state remains VM-local and depends on Rotom Restic and, at a broader layer, whole-VM backup.

<a id="8-recovery-limitations-and-outstanding-work"></a>

## Recovery Limitations and Outstanding Work

**Scoped recovery audit accepted 2026-12-09:** Jared closed the selected on-site checklist after the PVE Restic full-data read and isolated restore, the current VM archive's disposable restore extraction, live application health/database checks and authenticated sign-in, and his client-side SSH recovery check. The supplied application command reported Cloud and Libraries mounts present; Paperless, RomM, Seafile, Audiobookshelf, and Infisical local HTTP responses; a Paperless check with no issues; and a Seafile filesystem check with no reported errors. Jared reported that he could sign in. No transcript showed opening a restored Paperless document or Seafile library object, media playback, or authenticated use of a *restored* Infisical instance. This closeout is for Jared's selected checklist, not a complete claim-by-claim RS or blank-hardware recovery audit. Jared removed the extra USB recovery-kit copy, printed runbooks, PVE installer USB, separate Restic-password/MFA inventory checks, physical USB connector labels/photos, and spare-hardware rehearsal from this checklist. The accepted off-site exclusion is recorded below. Removing an item from this checklist does not verify that capability.

- The current bounded repository-structure/full-pack check procedure remains [Needs Verification](#repository-assurance-procedure-status).
- Snapshot `7be18512` passed a complete isolated restore with file verification and database-layer checks on 2026-12-08. The result is specific to that recovery point and does not prove all retained repository packs or future recoverability.
- The restored staged CaddyUI SQLite database passed full integrity checking, but no isolated CaddyUI application boot or Seerr application restore was performed.
- Snapshot `7be18512` contains a retained `npm-database.sqlite` staging file dated 2026-12-07 even though the current backup worker no longer stages that retired proxy database. Its source remains root-only; review whether to retain that local historical artifact separately. Do not alter existing snapshots.
- **Accepted scope, 2026-12-08:** Jared chose not to pursue an off-site backup. Rotom Restic, PVE Restic, VM Backup, and NAS snapshots remain at the local site and share substantial failure domains. Do not carry off-site backup as an open checklist action; a site-wide loss remains outside the accepted recovery coverage.
- The raw NVMe image has not been restored to bare metal.
- Detailed transcripts for the older owner-confirmed Restic full-data-read, VMA/disposable-restore, and Libraries NAS restore exercises were not supplied. The fresh 2026-12-08 guest Restic restore is recorded below.
- Cloud and Libraries daily schedules and 128-snapshot count limits were observed on 2026-12-08. Revalidate the current policy and selected recovery point before incident reliance; full NAS payload and application/database consistency remain untested by the small-file check.
- The October 15 root-only pre-change NAS-recovery helper and matching shared-bridge archives were not found on the guest root filesystem in the December 9 read-only audit. Do not treat their historical creation records as current recovery sources. External media and older backup snapshots were not searched; verify the exact source and recovery point before an incident restore.
- AI must not alter Restic/VM backup credentials, repositories, settings, schedules, retention, or job state. Any necessary backup-system intervention requires an authorized operator; a separate authorization does not waive the AI prohibition. NAS snapshot administration and live application-data promotion retain their own reviewed operator boundaries.

<a id="6-recovery-critical-historical-evidence"></a>

## Recovery-Critical Historical Evidence

These records preserve what was demonstrated on their stated dates. They do not establish that a tested snapshot, archive, file, or policy still exists. The 2026-10-20 resets explicitly removed the earlier Rotom/PVE Restic snapshots and retained VM archives; those earlier checks remain evidence of the exercised methods, not usable recovery points. Select and inspect an incident-appropriate source every time.

<a id="nfsv41-backup-verification"></a>

### NFSv4.1 backup verification — 2026-12-18

- **Rotom Restic:** manual snapshot `563083a6` saved at 02:33:03 PST. Retention and prune completed with 12 snapshots retained.
- **PVE Restic:** manual snapshot `218ae65c` saved at 02:36:12 PST after the exact-source guard correction. Retention and prune completed at 02:36:15 PST with 12 snapshots retained.
- **VM 100:** PVE finalized `vzdump-qemu-100-2026_12_18-02_36_38.vma.zst` at 02:45:21 PST in 8 minutes 43 seconds. The task ended with `OK` and exit status zero. The finalized archive was confirmed on the NFSv4.1 mount at 39,991,507,470 bytes.

These runs verify snapshot and archive creation after migration. The VM archive has not been restore-tested, and these manual results do not verify the next scheduled runs.

### Rotom Restic and application recovery

**Verified, 2026-12-08:** automatic snapshot `7be18512` from 03:06:34 PST (15.426 GiB logical) was selected after a read-only preflight found the backup service inactive, no Restic process or existing recovery container, the expected NFSv3 repository mount active, both running database image IDs present locally, 33.8 GB root space free, and more than five hours before the next timer run. A new root-owned mode `0700` staging tree received a complete `restic restore --verify`: 54,230 files/directories restored in 1 minute 55 seconds; all 41,426 restored files verified in 38.273 seconds. Full `PRAGMA integrity_check` passed all 25 discovered SQLite databases, including the six current worker-staged copies, one retained retired-proxy staging file, and restored CaddyUI and Audiobookshelf copies. Read-only follow-up found the retired-proxy source file root-owned, mode `0600`, and dated 2026-12-07; the current worker contains no proxy staging reference.

The Paperless PostgreSQL copy used local image ID `sha256:74935e72241653ca55e0414067e6d8763aceb8a810eb51b452253ec3dcfc4336`, passed readiness, logical dumps of `paperless` and `postgres`, and `pg_amcheck`. The RomM MariaDB copy used local image ID `sha256:79d59758afc91b89b120b0a8904d637f5a3b3e1c4900f29b740d6d46c72fef68`, passed readiness, extended table checks, and a full logical dump. Both disposable containers reported `NETWORK=none`, `RESTART=no`, and no published ports.

They and the exact staging tree were removed after validation. Final checks found 33.8 GB root space free, the backup timer enabled and active, service inactive, the exact repository mount present, snapshot `7be18512` still listed, production database containers running, no recovery containers or staging tree, and zero failed systemd units. That full-guest rehearsal proved the selected snapshot's file and database-layer recovery on that date; alone it did not prove Infisical application startup, authenticated application behavior, NAS-resident data, PVE recovery, a full repository-pack scan, off-site recovery, or blank-hardware recovery.

**Verified, 2026-12-08, scoped Infisical rehearsal:** a separate `restic restore --verify` of Infisical appdata and protected service inputs from the same snapshot `7be18512` restored about 203.7 MiB and verified 7,569 files in a new root-only mode `0700` tree. Disposable PostgreSQL 14.20 and Redis 7.4.6 containers started from the recovered data on a Docker-internal network with no published ports or restart policy. PostgreSQL exposed 801 public tables and passed a complete logical dump plus `pg_amcheck --install-missing`; Redis returned `PONG`. A disposable Infisical v0.167.23 container used the restored backend inputs and returned HTTP `200` from `/api/status`. The exact test containers and network were removed. After Jared explicitly approved cleanup, the verified 205 MiB staging tree was removed. Production Infisical still returned HTTP `200`, the backup timer was enabled and active, its service was inactive between runs, the NAS repository remained mounted, and zero systemd units failed. This proves bounded recovery of the selected Infisical files and application startup against recovered PostgreSQL/Redis; it does not prove authenticated sign-in or credential retrieval from the recovered app, every retained repository pack, or future snapshot availability. No production service or backup source was changed.

**Verified, 2026-12-07:** the installed worker's SQLite map no longer includes the retired proxy database. Jared supplied the worker contents showing the six remaining required SQLite sources and their checks unchanged. He then supplied output showing `bash -n` completed without error, Restic saved automatic snapshot `685317f7` at `2026-12-07 14:25:39` for host `rotom`, and the configured retention and prune phases completed with `done`. At that date, the next timer-triggered run remained unverified; timer activation alone is not proof of a completed scheduled backup.

On 2026-12-07, automatic snapshot `d25d01a8` completed with retention/prune success and contains the staged Audiobookshelf database; that staged copy passed `PRAGMA quick_check`. The CaddyUI database is WAL-mode and passed a live `PRAGMA quick_check` before being added to the staging set; at that date, no isolated restore of its staged copy had yet been performed. Pre-cutover Restic snapshot `2f3ade86` from 2026-12-07 12:51 PDT contains staged proxy and CaddyUI databases and retained wildcard certificate files; both staged databases passed `PRAGMA quick_check`.

On 2026-11-08, a manual dump and subsequent Restic run succeeded; a disposable MariaDB 10.11 container with no network restored and checked all three databases successfully.

On 2026-10-24, the application-generated backup passed `quick_check` and booted healthy in an isolated temporary container with the harmless recovery record present. Updated worker run `3c5ea6b7` completed snapshot, retention, and prune successfully; an exact `restic restore --verify` of its staged Command Center database verified one file, passed `quick_check`, and contained both harmless acceptance records. This proves the tested application and Restic-staged SQLite paths, not recovery of a future optional AI assistant login or any external AI credential.

On 2026-11-09, Sambee's live database passed `quick_check`; manual Restic snapshot `5c11d86d` completed successfully; and an exact verified restore of the staged database passed `quick_check`. This verifies the VM-local Sambee application state and its Restic-staged SQLite recovery path, not recovery of the UniFi NAS data or SMB appliance credentials.

Before Master Interview was retired on 2026-12-07, its VM-local appdata, release archive, and read-only résumé input fell under the existing `/srv` source. On 2026-12-04, automatic snapshot `dec72abb` completed with retention/prune success. A root-only, Interview-scoped `restic restore --verify` recovered the current Compose, archive, résumé, and appdata lock; the first three matched the live files byte-for-byte. The temporary restore was removed. This proves the selected historical snapshot and those former files, not later interview records or a complete repository read. An isolated app test separately retained a saved story, walkthrough, and both PDF editions across app-only recreation; it did not modify the production workspace. Retirement removed the local Interview files; existing Restic snapshots and VM backups remain under their normal retention policies.

Manual snapshot `eeb209e6` completed on 2026-11-10 at 19:53 PST after retention and prune; a sanitized file listing confirmed the Seerr configuration paths were captured. This proves snapshot presence only: no Seerr-consistent staging or isolated Seerr restore was performed, and it does not verify the intentionally deferred user-facing request flow.

The automatic observation on 2026-10-17 was snapshot `aad4a52e` at 03:05 PDT, approximately 18.600 GiB. The service exited successfully after retention and prune. A same-day read-only preflight found the timer enabled and active, the exact NAS export mounted read/write, no concurrent Restic process, protected control-file permissions, readable snapshot metadata, and no failed systemd units. A standard `restic check` completed across all 22 snapshots with no errors. A separate `restic check --read-data` then read all 1,077 packs in 4 minutes 15 seconds and found no errors.

During the 2026-10-20 Docker/Arcane reset, `/mnt/nas-rotom-restic-backup` was active but read-only. Jared explicitly authorized the reset to proceed without a fresh snapshot. Later same-day Restic operations completed successfully during the authorized backup reset, but every snapshot was then intentionally removed; verify current writable repository access and select a newly created snapshot before any backup, restore, retention, or repository operation.

A complete isolated restore of `aad4a52e` recovered 39,398 files/directories totaling 18.600 GiB in two minutes, and Restic `--verify` then verified all 27,581 restored files without error. Full SQLite integrity checks passed all 17 discovered restored databases, including the transactionally consistent legacy proxy, Home Assistant, and Zigbee copies. The restored Paperless PostgreSQL 18 cluster completed crash recovery with no network or published ports; logical dumps of `paperless` and `postgres` succeeded, and `pg_amcheck` passed all relations and indexes. The restored RomM MariaDB 11.8.9 cluster completed InnoDB crash recovery with no network or published ports; extended native checks and a complete logical dump succeeded. Both disposable containers and the root-only 19 GiB rehearsal tree were removed after evidence retention.

Manual post-credential-path snapshot `333c87b3` also completed successfully. That 2026-10-17 database-layer rehearsal did not prove NAS-resident media consistency or authenticated application behavior; those remain separate acceptance gates.

On 2026-10-20, Jared explicitly cleared all 22 snapshots in this repository and completed Restic prune, removing 16.462 GiB. The final `restic snapshots` check returned no snapshots. Jared then ran the retained backup launcher and verified two new automatic snapshots: `7998f4f6` at 18:52:11 PDT (14.167 GiB) and `f6cae3c8` at 18:59:58 PDT (14.165 GiB). The repository, worker, credential path, and timer remain configured; the reset did not retire the Rotom backup service. The preceding snapshot and restore results remain historical evidence only and must not be treated as a currently available recovery point.

### PVE Restic recovery

On 2026-12-09, Jared's PVE output confirmed the repository on the expected NAS NFS export and listed automatic snapshot `89432d02` from 04:00:08 PST. A subsequent `restic check --read-data` reported `FULL_REPOSITORY_READ=PASS`, and an isolated restore of that snapshot reported `ISOLATED_RESTORE=PASS files=118`. The command used a temporary PVE directory and removed it on exit; no repository change was requested. The supplied output did not include a file-by-file content review, reconstruction of PVE on replacement hardware, or a captured post-cleanup filesystem listing. This test applies to the selected snapshot and repository state on that date.

On 2026-10-17 the timer was enabled and active, the exact repository mount was read/write, and no failed systemd units were present. Snapshot `19ed0226` from 04:00:21 PDT was selected from ten retained snapshots. A full-data-read check read both repository packs without error. A root-only `0700` staging restore recovered 307 files/directories totaling 231.557 KiB, and Restic `--verify` verified all 116 restored files. The reviewed inventory contained the expected boot, network, package, public PVE configuration, VM configuration, service, worker, and reconstruction evidence; its private-material path scan was empty. Public `/root/.ssh/authorized_keys` data is reconstruction evidence, not a private key. Exact-target cleanup removed the 920 KiB staging tree; PVE root retained 56 GiB free, the timer remained enabled and active, the service was correctly inactive between runs, and zero failed units were present.

On 2026-10-20, Jared explicitly cleared all 11 PVE Restic snapshots and completed prune, removing 572.228 KiB. The final `restic snapshots` check returned no snapshots. Jared then ran the retained PVE backup launcher and verified two new automatic snapshots: `75c4b19a` at 18:57:48 PDT (232.046 KiB) and `00600860` at 19:00:15 PDT (232.049 KiB). The PVE repository, worker, credential path, and timer remain configured; earlier PVE verification and restore results remain historical evidence, not current recovery points. The normal worker's local `/var/backups/pve-restic-recovery` staging tree was present at the same day's 04:00 run, with a `files/` recovery tree, inventory files, and `RESTORE-NOTES.txt`; it is local recovery material, not an additional Restic snapshot.

### Whole-VM recovery

On 2026-12-09, Jared supplied a successful `qmrestore` task log for `vzdump-qemu-100-2026_12_09-05_00_09.vma.zst`. PVE streamed the zstd archive through `vma extract` into disposable VMID `991` and ended with `TASK OK`. A subsequent `qm status 991` reported that its configuration file did not exist. This establishes successful archive extraction; the supplied evidence does not establish isolated boot, application behavior, independent disk-cleanup inspection, or a separate full VMA verification. Normal retention can later remove the archive.

On 2026-10-17 eight retained VMID 100 archives were present. The newest archive, `vzdump-qemu-100-2026_10_17-05_00_07.vma.zst` (40,777,108,083 bytes), passed a complete zstd stream test producing 75,669,850,112 decompressed bytes. Full streamed VMA verification reached 100 percent with pipeline status zero, found the expected VM configuration, 540,672-byte EFI disk, and 107,374,182,400-byte `scsi0`, and reported 107,374,772,224 total bytes with 29.5 percent sparse data.

The same archive then completed a disposable restore on 2026-10-17 into VMID `101` on temporary directory storage backed by the exact VM-backup NFS export, avoiding local thin-pool overcommit. Before boot, the test VM was set to `onboot=0`, reduced to 1 GiB and two cores, and stripped of its NIC, iGPU, ConBee, and Bluetooth attachments. It booted without network or host-device access; the guest agent responded on the fifth three-second poll and reported hostname `rotom`, Debian 13, and kernel `6.12.107+deb13-amd64`. PVE remained healthy with zero failed units and at least 1.6 GiB memory available during the test. Graceful shutdown timed out, so the disposable guest was stopped; this does not prove graceful application shutdown. Exact-target cleanup removed VMID `101`, its two NFS-backed disks, the temporary storage definition, and the test path. Production VMID `100` remained running and guest-agent responsive, the archive remained present, the PVE Restic timer remained enabled/active, and NFS available-space accounting returned to the pre-test `3,794,723,328 KiB`. This proved restoration of that archive and isolated OS boot on 2026-10-17, not authenticated application behavior or a full production-size boot under replacement-hardware conditions. Archive availability changes under normal retention.

An earlier 2026-09-29 disposable restore remains useful historical portability evidence; the later 2026-10-17 exercise superseded it for archive-specific restore and isolated-boot readiness.

Jared's 2026-10-20 read-only PVE check confirmed that `rotom-vm-daily` remains enabled with the recorded VMID 100, snapshot, zstd, `05:00`, and `7 daily / 4 weekly / 6 monthly` policy. The storage listed three VMID 100 archives from October 18, 19, and 20; PVE reported zero failed units. This confirmed scheduled-archive availability at that inspection, while the separate 2026-10-17 VMA verification and isolated restore remain the applicable restoration evidence.

Later on 2026-10-20, Jared explicitly removed those three retained VMID 100 archives. A final `pvesm list nas-rotom-vm-backup --content backup --vmid 100` listing was empty. Jared then ran the retained manual VZDump worker successfully: `vzdump-qemu-100-2026_10_20-19_01_20.vma.zst` is the single listed archive, 34,853,099,624 bytes (32.46 GiB), after a 100 GiB guest stream completed at 19:09:16 PDT. `rotom-vm-daily` remains enabled; earlier VMA verification and restore results remain historical evidence only.

### Final pre-virtualization Restic baseline

Snapshot `fbe1838e` at 2026-09-25 18:14:22 PDT is the final documented pre-virtualization guest recovery point. Standard `restic check` and full `restic check --read-data` passed, reading all 971 packs without error. A representative isolated restore recovered both Palworld saves, the preserved audit artifacts, and staged Home Assistant, Zigbee, and legacy proxy databases; restored SQLite quick checks passed.

Related audit paths are:

- `/home/jared/audits/jar-22-2026-09-22`
- `/home/jared/audits/jar-23-2026-09-23`
- `/home/jared/audits/jar-24-2026-09-25`

Verify that the selected snapshot still exists before relying on these paths.

### Raw NVMe rollback image

The historical raw image is:

`/mnt/nas-shared-drive/rotom-bare-metal/jar-25-2026-09-25/rotom-nvme-live-pre-proxmox-2026-09-25.img`

Recorded logical size: `250059350016` bytes. Recorded SHA-256:

`b62b2c8210bb2a6446abc29c5767c7d8531f547dfd2ec3f0259dbee8d74c5e90`

The acquisition-stream and complete stored-image reread hashes matched, and partition inspection found EFI and Linux filesystem partitions. The image is **best-effort live / crash-consistent** because the source root filesystem remained mounted. An actual bare-metal restore has not been rehearsed.

The guest Shared Drive mount is retired. Accessing, retaining, or restoring this NAS-resident image requires a separately authorized NAS path and exact target verification. The image and Restic repository are on different shares of the same physical UNAS appliance and therefore share that failure domain.

<a id="9-related-documentation"></a>

## Related Documentation

- [02 — Docker Services](02-Docker-Services.md)
- [04 — NAS and Storage](04-NAS-and-Storage.md)
- [06 — Maintenance and Automation](06-Maintenance-and-Automation.md)
- [07 — Users and Permissions](07-Users-and-Permissions.md)

## Maintenance and Revalidation Triggers

Follow the canonical [Runbook-First Maintenance Standard](00-Rotom-Change-Log.md#runbook-first-maintenance-standard). Revalidate this document after a source path, exclusion, repository, credential path, timer, schedule, retention rule, archive destination, NAS snapshot policy, restore result, application persistence path, or recovery procedure changes. Revalidate the supplementary total-loss guide when one of its RS-owned dependencies changes.
