# 06 - Rotom Operations, Monitoring, and Automation

<a id="06---maintenance-and-automation"></a>
<a id="8-outstanding--needs-verification"></a>

**Documentation set:** Rotom Support
**Document role:** RS reference for verified automation state, recovery/rollback, publication history, and RS maintenance tooling
**Hosts:** PVE hypervisor `pve` and Debian VM `rotom`  
**Baseline verified:** Current state reconciled through 2026-10-17; Fran's PVE SSH access verified 2026-10-24; see outstanding items for remaining verification
**Documentation updated:** 2026-12-30 — Route routine procedures to HIS
**Related canonical sources:** `01-Rotom-Server-Inventory.md`, `02-Docker-Services.md`, `04-NAS-and-Storage.md`, `05-Backup-and-Restore.md`, `07-Users-and-Permissions.md`
**Index:** [01-Rotom-Server-Inventory.md](01-Rotom-Server-Inventory.md)  
**Maintenance rules:** [00 — RS maintenance contract](00-Rotom-Change-Log.md#current-documentation-maintenance-rules)

**Protected dated history:** [09 — RS change history](09-RS-Change-History.md#change-history)

## Navigation and Authority

- This file retains RS evidence for schedules, automation, monitoring, Homepage, publication, and RS maintenance tooling. HIS owns routine procedures for Rotom, Gateway, NAS, and PVE; use its current procedure when performing those tasks. Backup scope, retention, assurance, and preservation remain documented in [document 05](05-Backup-and-Restore.md); storage references in [04](04-NAS-and-Storage.md); deployment in [02](02-Docker-Services.md); network access in [03](03-Network-and-Domains.md); and identities in [07](07-Users-and-Permissions.md).
- Use this RS task router for recovery/rollback and supporting state references. The [Homepage Card Standard](#homepage-card-standard) and [publication recovery](#verify-or-recover-repository-publication) sections retain the RS evidence; HIS owns current routine procedures.
- Follow [document 00](00-Rotom-Change-Log.md#current-documentation-maintenance-rules) for RS maintenance and required validation. This document describes the installed helper and publication service without creating a second maintenance contract.
- Treat retired automation and preserved historical evidence as context, not as active scheduling or execution instructions. Review **Outstanding / Needs Verification** before relying on an unverified behavior.
- AI assistants must leave all Restic and VM backups and their settings alone. Preserve the [Backup Preservation Rule](05-Backup-and-Restore.md#backup-preservation-rule), existing schedules, and the action-point safeguards below.

**Replacement PVE exception:** The operator-run [PVE Recovery bootstrap](../guide/PVE-Recovery-Online-and-USB-Methods.md#run-the-recovery-bootstrap-at-the-replacement-pve-console) may start reviewed PVE status services and the supported CPU governor after Rotom starts. The backup and maintenance schedules require the authorized operator to verify Rotom services and separately enter `ENABLE-SCHEDULES`. Persistent Restic and weekly maintenance timers can run immediately. This does not permit AI to change live production backup jobs; see [document 05](05-Backup-and-Restore.md#backup-preservation-rule).

## Start by Task or Symptom

- Failed timer, missed run, failed oneshot service, or automation drift: use [Investigate a Failed Timer or Automation](#investigate-a-failed-timer-or-automation).
- Review, arrange, or update any Homepage card: use the [Homepage Card Standard](#homepage-card-standard).
- Stale support site or failed repository synchronization: use [Verify or Recover Repository Publication](#verify-or-recover-repository-publication).
- Change RS documentation or choose its required checks: use [document 00](00-Rotom-Change-Log.md#current-documentation-maintenance-rules).
- Rotom Restic execution or repository behavior: use [document 05](05-Backup-and-Restore.md#start-by-task-or-symptom).
- NAS recovery-helper behavior: establish storage state in [document 04](04-NAS-and-Storage.md#diagnose-and-recover-a-configured-nas-mount), then use this document for service/timer scheduling.
- Container lifecycle or health: use [document 02](02-Docker-Services.md#start-by-task-or-symptom).

## Investigate a Failed Timer or Automation

### Outcome, entry conditions, exclusions

Identify whether a supported timer/worker failed because of schedule, dependency, storage, application, or policy state. AI agents must leave all Restic and VM backups and their settings alone: do not alter backups, change settings or schedules, enable/disable, or manually start/stop backup jobs. Existing scheduled jobs must keep running as configured; their retention may prune older backups automatically. Inspect read-only and report concerns to Jared. Exclude new automation, schedule changes, package-policy changes, retention/prune, and destructive cleanup.

### Risk, preflight, and Stop conditions

Inspection is read-only. Before any permitted retry, identify the exact timer/service pair, last/next trigger, current process state, dependencies, and documented owner. Stop if another run is active, the unit invokes an unreviewed script, required storage or credentials are unavailable, the desired outcome is unclear, or logs show protected-data/repository damage. Backup jobs and workers are not eligible for AI start, stop, or retry; see document 05. Do not disable a scheduled backup when investigating a failure.

**Read-only**

```bash
systemctl list-timers --all --no-pager
systemctl --failed --no-pager
systemctl status UNIT.timer UNIT.service --no-pager
sudo journalctl -u UNIT.timer -u UNIT.service -n 160 --no-pager
systemctl cat UNIT.timer UNIT.service
```

Replace `UNIT` only with the exact documented unit name.

### Smallest targeted action and immediate result

Correct the owning dependency first: document 04 for NFS, document 05 for Restic/repository issues, document 02 for application state, or document 07 for identity/permission state. When current policy clearly supports a retry and no concurrent work exists:

**Changes Rotom**

```bash
sudo systemctl start UNIT.service
```

For backup units, AI must not take this action. Existing backup schedules remain enabled and running under their configured policy.

### Verification, safe stop, branches, and evidence

Verify the exact service result, journal, dependency state, downstream application outcome, next timer trigger, and `systemctl --failed`. Do not repeatedly retry a deterministic failure. A failed oneshot normally needs no rollback; preserve logs, leave the timer policy unchanged, and stop safely. If a partial action changed state, use the owning document's rollback guidance.

Retain the unit name, trigger time, exit result, sanitized journal error, dependency finding, retry authorization, downstream check, and next trigger. Revalidate after any service, timer, schedule, worker, dependency, update process, monitoring behavior, or automation-policy change.

## Homepage Card Standard

This standard covers every Homepage card, including application links and monitoring, backup, and storage widgets. Review all existing cards during a requested one-time audit, and apply the standard to every new or revised card.

The live card configuration is `/srv/rotom/appdata/platform/homepage/config/services.yaml`, bind-mounted into Homepage as `/app/config/services.yaml`. This file is appdata and is outside the tracked Rotom Compose allowlist. Preserve unrelated entries and widget behavior when making a targeted card change.

1. **Place the card.** Put application cards in the existing section that best matches their purpose: Platform, Smart Home, Libraries, Game Servers, or Hosted Websites. Keep related services together and show companion containers through their parent application's card. Keep monitoring, backup, and storage widgets in the existing section for that function.
2. **Order the cards.** Group related cards and order them by workflow when that makes the section easier to scan. Put frequently used cards first when it improves navigation. Keep distinct services separate when grouping would blur their roles. Preserve existing order unless a clear improvement justifies a change; do not create a section for one card.
3. **Write the title.** Use the familiar service name for applications and a clear metric or purpose name for widgets. Keep titles short and capitalization consistent. Add a person's name only when it distinguishes separate application instances, such as **Palworld Server – Jared** and **Palworld Server – Fran**.
4. **Write the description.** Use a concise, specific noun phrase, not a sentence. State the service's purpose or the information the card displays. Include a useful detail when it clarifies the function. Avoid vague or repeated wording and unsupported claims.
5. **Add card details.** Choose an appropriate icon. Add a link only when an operator-facing page exists. Each independently operated application card must have exactly one supported availability indicator when one is available: use `siteMonitor` for an authorized, supported operator-facing HTTP(S) endpoint, otherwise use Docker status for a Docker application. Preserve documented service-specific choices between supported indicators, including Seerr's Docker-only check below. For a non-Docker application without a supported HTTP(S) endpoint, document the exception with that card's configuration and omit the indicator; do not imply that the service is healthy. Never configure both indicators or invent an endpoint. Purpose-built monitoring widgets retain their widget behavior.
6. **Review the result.** For a one-time audit, check every card against the placement, ordering, title, description, icon, link, and applicable availability rules. For a new or revised card, verify those details in the rendered Homepage and confirm unrelated cards and sections remain unchanged. A Homepage card change does not itself authorize a service deployment, lifecycle action, listener, route, DNS, certificate, or firewall change.

**Semaphore UI, verified 2026-12-30:** The Platform card is named `Semaphore UI`, uses icon `mdi-console`, links to `https://ansible.rotom.casa`, and describes the Ansible task runner. Its single `my-docker` indicator tracks container `ansible-semaphore-1` only; it does not establish task success, authentication, or target reachability. The retained `ansible-offline` status remains a separate CLI container indicator. The Homepage `/api/services` response returned HTTP `200` and contained the new card title and href. Use document 02 for the [Semaphore task procedure](02-Docker-Services.md#use-semaphore-ui-for-the-ansible-information-check) and [CLI procedure](02-Docker-Services.md#run-the-ansible-information-check).

## Verify or Recover Repository Publication

**Outcome and entry conditions:** Use this procedure when the site is stale or a scheduled synchronization fails. Preserve the site, deployment clone, and recovery copies. Do not reset, clean, or force a divergent clone.

**Read-only**

Check `systemctl status rotom-support-sync.timer rotom-support-sync.service`, the service journal, the deployed commit in `/srv/rotom/appdata/platform/mkdocs-rr/site/.repository-commit`, and the root-owned deployment clone's branch, status, and upstream. Compare with GitHub `main` and check loopback HTTP on `127.0.0.1:8082`. Do not display credentials.

**Stop conditions:** Stop and investigate a dirty or divergent clone, an unexpected remote, unavailable GitHub, failed validation, an unexpected site path, or a failed container. Preserve the current site and backup directories; do not delete or replace data to make a check pass.

**Changes Rotom**

After resolving the cause and confirming the expected remote and clean clone, run `sudo /usr/local/sbin/rotom-support-sync --validate-only`; if it passes, run `sudo /usr/local/sbin/rotom-support-sync`. Validation-only builds do not create or remove a site rollback copy. A publish keeps the previous site until the new container passes its readiness check, then removes only the temporary copy created for that run. Confirm the deployed commit matches GitHub, representative pages and raw files return successfully, the timer is active, and the service log reports success. Record the revision and validation outcome.

If publication or recreation fails, the updater retains or attempts to restore the previous site. Inspect its log and the exact `site.before-mirror.*` candidates before any manual recovery; do not overwrite a candidate or perform cleanup without verifying the target and impact. After the new site passes its readiness check, the updater removes only the temporary previous-site copy created for that run. Existing retained copies are unaffected. Revalidate this workflow when the publisher, repository structure, timer, access boundary, build image, or deployment paths change.

<a id="1-current-maintenance-and-automation"></a>

## Current Maintenance and Automation

### Rotom guest

| Function | Current implementation |
|---|---|
| NAS-backed Docker recovery | `rotom-nas-docker-recovery.service`; validates the Libraries NFS source and conditionally recovers Caddy and eligible Libraries consumers after recorded NAS mount startup failures; retries failed boot checks after 30 seconds |
| Seafile server startup | `rotom-seafile.service`; activates the existing Cloud automount through a read-only preflight, validates its fail-closed NAS guard, and retries guarded boot startup every 30 seconds for up to 15 minutes |
| Rotom Restic Backup | `rotom-restic-backup.timer`; around `03:00`, persistent, randomized delay up to ten minutes |
| Seafile MariaDB dump | `rotom-seafile-mariadb-dump.timer`; daily `02:30`, persistent, randomized delay up to five minutes; writes application-only dump under Platform appdata before Restic |
| Seafile client for Jared | `seafile-client-jared.service`; boot-enabled system-level unit, runs as `jared` and synchronizes only `/home/jared/seafile/shared-folder`; AI account access is through targeted ACLs and a home-directory symlink, not a second client |
| qBittorrent mount guard | `rotom-qbittorrent-media-guard.timer`; validates Libraries NFS/sentinel and stops qBittorrentVPN if unsafe |
| Weekly maintenance | `rotom-weekly-maintenance.timer`; Sunday `01:15`; ordinary package upgrades without automatic reboot |
| Backup status | `rotom-restic-backup-status-api.service`; read-only port `8787` |

### NAS appliance

Jared's 2026-12-08 UniFi Drive settings screenshots show Cloud, Libraries, `PVE_Restic_Backup`, `Rotom_Restic_Backup`, and `Rotom_VM_Backup` enabled for daily snapshots at `12:00 AM` in UNAS 2 local time. The UI listed the next run for December 9, and NAS shell output identified December 8 Cloud and Libraries recovery points. These are dated schedule and recovery-point observations, not a guarantee of later runs. [Document 05](05-Backup-and-Restore.md#5-nas-resident-application-data) owns snapshot-count limits and restore evidence.

### PVE host

| Function | Current implementation |
|---|---|
| PVE Restic Backup | Daily `04:00` service/timer |
| Rotom VM Backup | Native Proxmox job `rotom-vm-daily` at `05:00` |
| Weekly maintenance | `pve-weekly-maintenance.timer`; Sunday `00:30` |
| CPU-temperature status | Read-only API at `192.168.1.68:8788` |
| Backup status | Read-only API at `192.168.1.68:8789` |
| NIC stability / Wake-on-LAN | Interface hooks retain WOL and the documented TSO/GSO workaround |

PVE actions remain Jared-executed where labelled.

### Cloudflare DDNS

Cloudflare DDNS checks the external address every minute. Its explicit router-DNS configuration and the successful 2026-10-17 resolver correction are owned by [document 03](03-Network-and-Domains.md#5-dns-ddns-and-tls); that correction restored resolution and the updater reported the existing A record already current.

### Seafile client for Jared

The Seafile CLI client runs through the enabled system-level `seafile-client-jared.service` unit as `jared` and synchronizes only the `shared-folder` library to `/home/jared/seafile/shared-folder`. Its state is under `/home/jared/.ccnet`; it does not use `/mnt/nas-cloud`. On 2026-12-07, the client was linked to the library at the lowercase path and `seaf-cli status` reported it synchronized. On 2026-12-17, the then-`former-ai` account was granted read/traverse access throughout `/home/jared/seafile/` and write access only to the shared-folder tree through POSIX ACLs. After the 2026-12-23 Rotom account rename, the symlink is `/home/ai/seafile/shared-folder`; live ACLs resolve to `ai` and preserve the same UID. On 2026-12-24, the renamed account passed read, traversal, and write-permission checks without changing content. The ACLs preserve Jared's ownership and the existing client remains the sole Seafile sync client. Document 07 owns the exact permission contract. Treat client version `9.0.13` as a separately reviewable maintenance item, not a current failure. The related Seahub authentication setting and its verification limits belong to [document 02](02-Docker-Services.md#2-current-service-contracts).

### Native services and hardware dependencies

#### Bluetooth adapter

PVE VM 100 passes the Intel Bluetooth adapter (`8087:0aaa`) to Rotom as `usb1`; the existing ConBee II uses `usb0`. Rotom has the Debian `bluez` and `firmware-iwlwifi` packages, and `bluetooth.service` is enabled. After Jared rebooted PVE on 2026-10-16, Rotom detected the adapter, the service was active, and the powered controller was discovering nearby devices. The current boot's kernel firmware log was not accessible during that check; pairing and data exchange with a specific device remain unverified. PVE passthrough is host-specific and must be revalidated when the host or adapter changes.

<a id="2-libraries-recovery-automation"></a>

## Libraries Recovery Automation

The NAS recovery helper handles the boot-time race in which Docker requests Libraries before the NAS is reachable. Its exact-source, directory-layout, sentinel, generated-unit, and fail-closed mount checks are owned by the [Libraries Storage Contract](04-NAS-and-Storage.md#2-libraries-storage-contract) and [mount-recovery procedure](04-NAS-and-Storage.md#diagnose-and-recover-a-configured-nas-mount).

The helper can recover only supported containers with an eligible restart policy and a recorded NAS/mount startup-failure signature. Audiobookshelf is eligible only when it meets that existing guard. The helper leaves running and intentionally stopped containers untouched. Its earlier verified reboot path required the configured retry about thirty seconds after the first pre-NAS attempt. The 2026-10-20 Libraries-layout reboot completed successfully with exit zero; the dated export and generated-unit evidence remains in document 04.

<a id="3-arcane-automation"></a>

## Arcane Automation

On 2026-10-17 Jared accepted the following Arcane settings as the intended baseline: automatic update enabled daily at midnight (`0 0 0 * * *`) with an empty container-exclusion list; automatic healing enabled every five minutes (`0 */5 * * * *`) with an empty exclusion list; no more than five healing restarts in a 30-minute window; scheduled pruning disabled; and project-symlink following enabled. Arcane project polling remains enabled hourly.

The final Docker reset intentionally removed Arcane's stored database and settings. Afterward, Jared restored the account credentials independently and confirmed the UI controls with Auto Update, Image Update Watcher, and Auto Heal enabled; Scheduled Prune, Image Auto Patch, and Vulnerability Scan disabled. No credential value is recorded. The same UI screenshot showed the most recent Analytics Heartbeat run failed, while Image Update Watcher, Docker Client Refresh, and Environment Health showed successful runs. Sanitized logs attributed the heartbeat failure to a `429 Too Many Requests` response from Arcane's analytics endpoint; Arcane scheduled an automatic retry after one hour, and no configuration change or repeated manual run is needed.

On 2026-12-08, a read-only database inspection found zero Projects; auto-update enabled at `0 0 0 * * *`, auto-heal enabled at `0 */5 * * * *`, no more than five healing restarts per 30 minutes, hourly project polling, and empty exclusion lists. Both the authenticated Arcane settings API and the database reported `followProjectSymlinks=false` and `imageEventWatcherEnabled=false`. These are confirmed current settings, not a demonstrated functional failure. They differ from the 2026-10-17 intended symlink baseline and the post-reset screenshot's enabled watcher. Confirm the desired state and actual behavior before changing settings. Neither readback exercised automation.

Arcane now uses `https://arcane.rotom.casa` and deliberately has zero registered Projects. Its Compose definition has neither `PROJECTS_DIRECTORY` nor a host Compose-directory bind, so the Projects UI cannot directly edit the host Compose trees. Arcane retains writable appdata and Docker socket access plus read-only Platform secrets. Docker-socket access remains root-equivalent and is not a security boundary.

Arcane automatic activity has recreated or updated containers in the past. Empty exclusion lists mean every otherwise eligible container is in scope for those functions; they do not authorize image, named-volume, stale-project-row, or intentionally stopped-service cleanup.

<a id="4-monitoring-and-retired-alerting"></a>

<a id="4-current-monitoring"></a>

## Current Monitoring

Homepage, Glances, the Rotom/PVE backup-status APIs, and the PVE CPU-temperature API are current read-only monitoring surfaces. Homepage’s **NAS Storage** card uses Glances filesystem capacity for `/mnt/host-root/mnt/nas-libraries`; the NFS mounts report capacity for the shared underlying NAS volume, not the Libraries folder alone. Homepage no longer has a separate UNAS Reachability ping card.

Homepage has one Platform Infisical card with `https://secrets.rotom.casa` as its sole site monitor; the Homepage container reached the endpoint on 2026-12-07. Homepage's Libraries card for Seerr uses its Docker health only. Jared explicitly chose this service-specific exception to the usual endpoint-monitor preference; it deliberately has no `siteMonitor`, so it renders exactly one availability indicator.

On 2026-12-16, Homepage's Infisical and PVE cards showed failed site monitors while both HTTPS routes returned `200` from Rotom. Homepage logs showed `EAI_AGAIN` for `secrets.rotom.casa` and `pve.rotom.casa`; querying the LAN resolver `192.168.1.1` from inside the container returned DNS answers, while its default Docker DNS lookup failed. Restarting Homepage cleared the symptom temporarily. The reviewed Compose definition now explicitly sets container DNS to `192.168.1.1`. After recreating only Homepage, repeated in-container lookups resolved both names and HTTPS requests returned `200`; Homepage was healthy. For a recurrence, inspect Homepage's own logs and container-side DNS before concluding an application is down. The actual cause inside Docker's default DNS forwarding path was not further isolated.

Caddy manages certificate renewal through Cloudflare DNS-01. Verify the currently served certificate and Caddy logs without exposing protected inputs; [document 03](03-Network-and-Domains.md#5-dns-ddns-and-tls) owns TLS and certificate behavior. The legacy proxy is retired and its live appdata is removed; the pre-cutover Restic snapshot is the recovery copy.

<a id="5-command-line-safety-and-administration"></a>

## Command-Line Safety and Administration

Rotom and PVE display visual-only ASCII login headers through `/etc/update-motd.d/00-rotom` and `/etc/update-motd.d/00-pve`, respectively. These hooks identify the host after login and do not replace the normal kernel or last-login information.

On both hosts, `/etc/pam.d/sshd` uses `pam_mail.so standard noenv nopen` (verified 2026-12-16). The `nopen` option suppresses the SSH login mail notice; local mail remains available. The setting applies to new SSH sessions and does not require an SSH service reload.

- Use small, reviewable command blocks.
- Read before writing.
- Do not expose secrets, protected environment files, repository passwords, private keys, cookies, or tokens.
- Do not use `chmod 777`.
- Keep PVE commands separate and clearly labelled for Jared when required.
- Stop if a command would delete, recursively rewrite, remount, prune, overwrite protected state, or affect more than the approved target.

<a id="6-documentation-and-synchronization-workflow"></a>

## Documentation and Synchronization Workflow

### RS helper and checkouts

Resolve the active checkout with `rs path`. On Rotom, `/usr/local/bin/rs` is the canonical implementation and `/usr/local/bin/rr` delegates to it for compatibility. The Mac `rs` helper and `rr` wrapper were independently installed and verified, as recorded in [09 — RS change history](09-RS-Change-History.md#change-history). Other compatibility dependencies require separate verification. A 2026-10-16 history entry identifies a Mac `rr` recovery copy at `/usr/local/bin/rr.pre-rs-20261016`; its current availability has not been rechecked. Repository `AGENTS.md` and [document 00](00-Rotom-Change-Log.md#current-documentation-maintenance-rules) govern RS changes.

**Verified 2026-12-13:** The installed Rotom `rs` helper matches the tracked `internals/tooling/repository/rs` implementation and checks the complete `00`–`09` Core Numbered Reference Set. Jared's Mac Terminal output shows its checkout fast-forwarded cleanly to `d553193`, the tracked helper installed at `/usr/local/bin/rs`, no reported `cmp` difference, and the installed helper's `rs check` passing with all `00`–`09` files tracked and `main` matching `origin/main`.

Supported helper commands are `path`, `status`, `check`, `lint`, `pull`, `diff`, `log`, `commit`, `push`, and `help`. Do not bypass a helper safety failure with reset, clean, merge, rebase, force-push, or ad-hoc publication.

The active Rotom RS checkout is `/home/ai/projects/rotom-support`; `/home/ai/.config/rs/repository` points to it. On Rotom, its origin is `https://github.com/jaredwines/rotom-support.git` and the local Git credential helper uses the AI Rotom GitHub App. `rs` accepts only this exact HTTPS URL or the existing exact SSH URL for the same repository, preserving Jared's independent Mac checkout. The former Rotom RS deploy key remains an independent recovery credential; do not switch to it automatically. The source-membership and authority model is owned by [document 01](01-Rotom-Server-Inventory.md#7-rotom-support-model).

For App authentication failures, stop and inspect the exact checkout, helper configuration, App installation and key access without displaying credentials; do not bypass `rs` checks or silently fall back. If restoration of the former SSH path is separately authorized, verify its existing identity and host trust, restore the exact SSH origin and recheck with `rs check`. Preserve intervening work. Revalidate after changes to the App, key, helper, remote or installed `rs`.

**Verified 2026-12-16:** The existing checkout was moved into `/home/former-ai/projects/rotom-support` without changing repository bytes, ownership or modes. At that time the `rs` resolver and AI assistant trusted-project entry used that path. The temporary compatibility symlink at `/home/former-ai/rotom-support` was removed at Jared's request. The RC shortcut then at `/home/former-ai/projects/rotom-compose` resolved to `/srv/rotom/stacks` and granted no additional access; use the repository-owner context prescribed in [document 02](02-Docker-Services.md#update-rotom-compose-configuration) for RC Git operations. Backup configuration, service paths and the independent Mac checkout were unchanged.

**Verified 2026-12-24 after the account rename:** `rs path` resolves `/home/ai/projects/rotom-support`; the root-owned `/usr/local/bin/rs` matches the tracked helper and accepts `ai`. The App credential helper path and Rotom Compose navigation symlink use the `ai` home. The installed root-owned `/usr/local/sbin/ai-rotom-rc-credential` matches its tracked source, and the RC Git credential request passed through it with output suppressed. The isolated rendered-site preview passed without publishing. The former Rotom home is absent; no separate Available Sources copy is needed.

### Published site and source selection

The public Rotom Support site currently publishes from the separate root-owned deployment clone `/srv/rotom/appdata/platform/mkdocs-rr/repository` using `https://github.com/jaredwines/home-infrastructure-support.git`, branch `main`. HIS `main` is both the site-content source and the accepted routine-procedure authority for Rotom, Gateway, NAS, and PVE. RS remains available for recovery and rollback while HIA recovery packaging, recovery-media verification, and fresh-hardware rehearsal remain incomplete. Active publisher code is tracked under HIS [`scripts/publisher/`](https://github.com/jaredwines/home-infrastructure-support/tree/main/scripts/publisher/). RS [`internals/publisher/`](../internals/publisher/README.md) is the pre-cutover implementation snapshot and is not the source for the active scheduled publisher.

**Verified 2026-12-14:** The installed `/usr/local/lib/rotom-support/build-input.py` matches its tracked source after removal of unused mappings for retired `internals/website/` files. The installed publisher passed `--validate-only` against RS revision `5cb3e66` without replacing the live site.

**Verified 2026-12-27:** The installed root-owned `/usr/local/sbin/rotom-support-sync` was updated to remove its per-run previous-site copy only after the new site passed readiness. It was patched in place to preserve two existing PVE Bootstrap redirect differences from the tracked source; the rest of the publisher comparison showed no other difference. `--validate-only` and a full publish of RS revision `377c0feac4cebadae0063a5b676cdfbccdb3de2e` passed. The publish logged successful copy removal; the site returned HTTP 200, the timer remained active, the oneshot service returned to inactive, and the `site.before-mirror.*` count remained two. The two pre-existing copies were not changed.

**Verified later 2026-12-27:** Under Jared's explicit instruction, the two legacy publisher directories were removed after verifying they were separate from the live site. No `site.before-mirror.*` directories remained; the live site stayed at RS revision `60706da654453bb7960f2a1f5e3a577956558b42` and returned HTTP 200, with the synchronization timer active and service inactive.

**Verified 2026-12-30 — HIS site-source cutover:** HIS `main` at `95fbbe101addb8d39cf9064da3090a046582d6b3` now supplies the public site. The root-owned deployment clone is clean on `main` with the expected HIS origin. The installed sync script, builder, and systemd unit files match the HIS sources. The host `--validate-only` build passed before publication; the full publish completed and the site marker matches the HIS revision. Local `127.0.0.1:8082` and public `https://support.rotom.casa/` returned HTTP 200. The new HIS Docker and PVE recovery pages, preserved RS runbook and PVE Bootstrap page aliases, archived agent-page alias, `/AGENTS/`, and `/raw/AGENTS.md` returned HTTP 200 with expected content. The old and new RS Docker runbook raw paths are byte-identical (SHA-256 `c74c1aa9d998172d97d86451b6726d327bbba8e69e8c78b55fe85012eaf4d065`); the old and new PVE `ONLINE-COMMAND.txt` raw paths are byte-identical (SHA-256 `8f231b653d8eb9c3753e7fe66ed0ebcce6d1e22e3b0bae4f49fa27529861e0bb`). The timer is enabled and active; a systemd one-shot check completed successfully. The prior RS deployment clone is retained at `/srv/rotom/appdata/platform/mkdocs-rr/repository.rs-before-his-20261230`. A root-only rollback directory at `/root/rollback/his-publisher-cutover-20261230` retains byte-verified copies of the previous site, publisher, builder, and units. The publisher's isolated tests checked its rollback ordering; no failure was injected into the live service and no live rollback was needed. No Caddy route or Compose definition changed. The site-source change does not transfer operational authority from RS.

`/usr/local/sbin/rotom-support-sync` verifies a clean deployment checkout and fast-forward-only upstream, builds with the pinned MkDocs image in isolated staging directories, and replaces the site only after validation. It excludes paths with any component beginning with `.git`, source-code and systemd unit extensions, files whose Git index mode is executable, and files with a script shebang from navigation and raw downloads. It validates every remaining tracked file against its raw copy and navigation entry. Using the Git-tracked executable mode prevents POSIX ACL masks on the deployment clone from reclassifying ordinary documents. Symlinks and unsupported filenames stop publication rather than being followed.

### Rendering and navigation

Markdown and Mermaid diagrams are rendered, with an expand control for each diagram; other text is displayed as source. Published original bytes are available under `/raw/`. The HIS README supplies the home page. Markdown navigation labels use each file's level-one title, falling back to its filename if no title is present; repository filenames and raw copies remain unchanged. Tabs organize files into Home, Governance, Architecture, Devices, Runbooks, History, Skills, Scripts, and Repository. Nested folder labels capitalize their first letter without changing paths, and the contents panel follows document headings. The HIS publisher preserves previous RS page and raw paths for moved content and the two PVE Bootstrap aliases. Publication preserves each area's defined authority and does not change RS membership.

### Synchronization and transaction rollback

The `rotom-support-sync.timer` starts the updater at boot and checks again five minutes after each run. An unchanged revision does not rebuild or restart the site. Failed fetch, validation, or build leaves the published site intact. During publication, the updater keeps the previous site as a transaction rollback copy until the new site passes its readiness check; if readiness fails, it attempts to restore the previous site. After readiness passes, it removes only that run's temporary copy. The existing `scripts/publish-source` entry point delegates to this updater; `MKDOCS_RR_VALIDATE_ONLY=1` performs a non-publishing build.

Site recovery candidates named `site.before-mirror.*` were present on the guest on 2026-12-08. The named publisher copy `publish-source.before-repository-mirror-20261017` was absent from a guest-wide exact-name search and all 12 then-listed Rotom Restic snapshots; an external copy remains unverified. Use [Verify or Recover Repository Publication](#verify-or-recover-repository-publication) for supported diagnosis and recovery.

**Verified 2026-12-27:** A 289-path Rotom backup-candidate set staged under `/tmp` included 218 then-present `site.before-mirror.*` directories. Jared later cleared `/tmp`, removing those staged copies; four additional rollback copies staged there afterward were also cleared. The original publisher directories had been removed during staging after copy verification. Before this updater change, read-only inspection found two legacy copies, `site.before-mirror.gWhBiV` (commit `0355056a9d5177c2969e69fbb47747870882a2c3`) and `site.before-mirror.x62E0W` (commit `b60cc2299cbafc64b74c1fbe9cc77cd9518ddd7f`); the live site was at `48392d1be1601d83017dd825c9d2fa5b11f8b32c`. This change leaves copies created by earlier versions untouched; existing copies remain subject to separate human-reviewed cleanup. Publishing revision `377c0feac4cebadae0063a5b676cdfbccdb3de2e` kept the count at two, logged successful removal of its new temporary copy, and left HTTP 200. Jared later explicitly authorized removal of the two legacy copies; after verifying each exact directory was separate from the live site, both were removed. No `site.before-mirror.*` directories remained, the live site at `60706da654453bb7960f2a1f5e3a577956558b42` returned HTTP 200, and the timer remained active. No attempt was made to recover removed older publisher copies from Restic; their recoverability remains unverified. Follow the recovery procedure above for any failed publication.

Use the checkout resolved by `rs path` as the working source for Rotom Support. Push through `rs`; the public portal follows the GitHub `main` revision automatically.

<a id="7-rs-validation"></a>

## RS Validation

The tracked `internals/tooling/repository/rs` owns offline lint. The legacy test filename `test-rr-runbooks` remains in use; `test-rr-cli` delegates to `test-rs-cli`. Follow the sole required-validation checklist in the [RS maintenance contract](00-Rotom-Change-Log.md#required-rs-validation); the [tooling overview](../internals/tooling/README.md) explains the available checks.

`rs check` performs a network comparison and requires explicit authorization when the task withholds it.

<a id="8-outstanding-needs-verification"></a>

## Outstanding / Needs Verification

- Root-only rollback archive retention.
- PVE iGPU option-ROM warning and historical reset/NIC stability only if symptoms recur.
- Incident-specific recovery-point selection.
- Fran's separate Rotom SSH-key authorization and key-only verification; her PVE key-only access is verified in [07 — Users and Permissions](07-Users-and-Permissions.md#frans-mac-ssh-access).
- Bluetooth pairing and data exchange with a specific device; post-reboot kernel firmware log verification.

## Retired Automation and Alerting

The older reboot-capable `weekly-linux-update` script exists, but its cron schedule is intentionally absent. Do not reinstall that schedule merely because the script remains.

Uptime Kuma and the Rotom/PVE alert-delivery layer are retired. No worker, service, timer, script, Homepage mapping, or delivery input remains. The root-only `/var/lib/rotom-alerting` directory contains six retained state files (metadata verified 2026-12-08); it is not active state and is not authorized for deletion by documentation cleanup.

<a id="9-related-documentation"></a>

## Related Documentation

- [02 — Docker Services](02-Docker-Services.md)
- [04 — NAS and Storage](04-NAS-and-Storage.md)
- [05 — Backup and Restore](05-Backup-and-Restore.md)
- [07 — Users and Permissions](07-Users-and-Permissions.md)

## Maintenance and Revalidation Triggers

Follow the canonical [Runbook-First Maintenance Standard](00-Rotom-Change-Log.md#runbook-first-maintenance-standard). Revalidate after a service, timer, schedule, worker, update policy, monitoring endpoint, Homepage card configuration path or section structure, maintenance procedure, RS tool, checkout path, RS membership/publisher source selection, automation dependency, Seafile client identity/path/ACL, Bluetooth adapter, firmware, or PVE passthrough changes. Revalidate the supplementary total-loss guide when a recovery dependency changes.
