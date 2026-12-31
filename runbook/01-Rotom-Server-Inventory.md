# 01 - Rotom Server Inventory

> **Deprecated — historical reference only.** This inventory and its recovery links are not current operating instructions. RS PVE recovery content is unverified source material for possible future HIA Ansible work. Use current HIS procedures and HIA automation under their own authorization and verification rules.

**Documentation set:** Rotom Support
**Document role:** Task-first starting page, symptom router, architecture overview, and source map
**Hosts:** PVE hypervisor `pve` and portable Debian VM `rotom`  
**Baseline verified:** Mixed evidence dates; see section-level evidence notes  
**Documentation updated:** 2026-12-30 — Accept HIS for routine server procedures; retain RS for recovery and rollback
**Related canonical sources:** `02-Docker-Services.md`, `03-Network-and-Domains.md`, `04-NAS-and-Storage.md`, `05-Backup-and-Restore.md`, `06-Maintenance-and-Automation.md`, `07-Users-and-Permissions.md`, `08-Rotom-Directory-Tree.txt`, `09-RS-Change-History.md`
**Maintenance rules:** [00 — RS maintenance contract](00-Rotom-Change-Log.md#current-documentation-maintenance-rules)

**Protected dated history:** [09 — RS change history](09-RS-Change-History.md#change-history)

## 1. Purpose and Scope

This is the starting page for RS recovery and rollback work and for locating retained as-built evidence. HIS owns routine procedures for Rotom, Gateway, NAS, and PVE. Use this inventory to choose an RS recovery/rollback reference, understand recorded system state, and identify uncertainty before acting.

This inventory routes work and summarizes cross-system state. The detailed account, container, network, mount, backup, automation, and filesystem registers remain in their numbered subject owners.

**RS state labels:** **Current** means the latest supported recorded state; **Historical** preserves dated evidence that may no longer apply; **Retired** means intentionally no longer active; **Proposed** is not implemented; **Needs Verification** means the RS lacks enough current evidence and should not be treated as settled.

## Start by Task or Symptom

This table routes to RS retained references. For routine work on Rotom, Gateway, NAS, or PVE, follow the applicable HIS procedure first; if it has a gap, record and resolve the gap in HIS from verified evidence. Use the RS destinations below for recovery/rollback or supporting as-built evidence. Read current-state inputs, read-only preflight, and stop conditions before using a procedure.

| Task or symptom | Canonical destination |
|---|---|
| Docker-backed website unavailable | [02 — scoped website diagnosis and recovery](02-Docker-Services.md#diagnose-and-recover-a-docker-backed-website) |
| Another container or application unavailable | [02 — application task router and service contracts](02-Docker-Services.md#start-by-task-or-symptom) |
| Inspect the offline Ansible CLI container | [02 — offline Ansible CLI inspection](02-Docker-Services.md#inspect-the-offline-ansible-cli) |
| Run the one-host Ansible information check on Gateway, NAS, or PVE | [02 — Ansible information check](02-Docker-Services.md#run-the-ansible-information-check) |
| Start the one-host Ansible information check from Semaphore UI | [02 — Semaphore information check](02-Docker-Services.md#use-semaphore-ui-for-the-ansible-information-check) |
| Add a new Docker application or its Homepage entry | [02 — Docker application placement and Homepage registration](02-Docker-Services.md#register-a-new-docker-application-and-homepage-entry) |
| Provision credentials for a new authenticated Docker or non-Docker Web UI | [07 — new Web UI credential gate](07-Users-and-Permissions.md#provision-a-new-authenticated-web-ui) |
| Review, arrange, or update Homepage cards of any type | [06 — Homepage Card Standard](06-Maintenance-and-Automation.md#homepage-card-standard) |
| Upload or play an audiobook | [02 — Audiobookshelf upload and playback](02-Docker-Services.md#audiobookshelf-upload-and-playback) |
| Completed movie or show missing from Jellyfin | [02 — completed media import contract](02-Docker-Services.md#completed-media-import-contract) |
| Cancel a Seerr request or its active delivery | [02 — cancel an active Seerr delivery](02-Docker-Services.md#cancel-an-active-seerr-delivery) |
| Proxy, listener, DNS, TLS, domain, routing, or external-access problem | [03 — end-to-end access-path diagnosis](03-Network-and-Domains.md#diagnose-a-proxy-listener-dns-tls-routing-or-external-access-failure); for Caddy stopped by a recorded Libraries NAS mount error, use [04 — configured NAS-mount recovery](04-NAS-and-Storage.md#diagnose-and-recover-a-configured-nas-mount) |
| After the CLI source transition, add a route from the Caddy CLI or review its public/private policy | [03 — Caddy CLI route procedure](03-Network-and-Domains.md#add-and-verify-a-web-route-from-the-caddy-cli) |
| NAS path, NFS mount, or storage dependency unavailable | [04 — configured NAS-mount diagnosis and recovery](04-NAS-and-Storage.md#diagnose-and-recover-a-configured-nas-mount) |
| RomM browser upload, ROM-library write boundary, or metadata-provider health | [02 — RomM upload and metadata-provider contract](02-Docker-Services.md#romm-upload-and-metadata-provider-contract) |
| Failed scheduled backup timer or service | Read the [05 — Backup Preservation Rule](05-Backup-and-Restore.md#backup-preservation-rule), then use [06 — failed timer diagnosis](06-Maintenance-and-Automation.md#investigate-a-failed-timer-or-automation) |
| Select backup recovery evidence or plan backup work for an authorized operator | [05 — backup and restore task router](05-Backup-and-Restore.md#start-by-task-or-symptom) |
| Store or restore an approved nonsecret local change rollback copy | [05 — local change rollback bundles](05-Backup-and-Restore.md#local-change-rollback-bundles) |
| Prepare or use PVE Recovery by USB or online | [05 — backup and restore task router](05-Backup-and-Restore.md#start-by-task-or-symptom); [Recover PVE step by step](../guide/PVE-Recovery-Online-and-USB-Methods.md#recover-pve-step-by-step); [07 — PVE SSH recovery boundary](07-Users-and-Permissions.md#personal-ssh-file-recovery) |
| Start the SSH service on a fresh replacement PVE host | [07 — Enable SSH on a fresh PVE install](07-Users-and-Permissions.md#enable-ssh-on-a-fresh-pve-install) |
| Rebuild PVE and Rotom after losing the original host | [05 — backup and restore task router](05-Backup-and-Restore.md#start-by-task-or-symptom); [Rebuild PVE and Rotom with a surviving NAS](../guide/PVE-and-Rotom-Total-Loss-Recovery.md#rebuild-pve-and-rotom-with-a-surviving-nas) |
| Timer, scheduled automation, update, or maintenance problem | [06 — automation and maintenance task router](06-Maintenance-and-Automation.md#start-by-task-or-symptom) |
| Permission, ownership, user, group, identity, or access problem | [07 — identity and access task router](07-Users-and-Permissions.md#start-by-task-or-symptom) |
| Use or repair Wartortle's or Blastoise's dedicated `ai-*` SSH aliases | [07 — Wartortle AI SSH administration](07-Users-and-Permissions.md#wartortle-ai-ssh-administration) and [Blastoise AI SSH administration](07-Users-and-Permissions.md#blastoise-ai-ssh-administration) |
| Look up Wartortle macOS SSH key filenames and live verification results | [07 — Wartortle macOS SSH key filenames](07-Users-and-Permissions.md#wartortle-macos-ssh-key-filenames) |
| Look up Blastoise Windows SSH key filenames or verify alias paths after a rename | [07 — Blastoise Windows SSH key filenames](07-Users-and-Permissions.md#blastoise-windows-ssh-key-filenames) |
| Use or repair Rotom `ai` SSH access to Gateway, NAS, or PVE | [07 — Rotom AI outbound SSH administration](07-Users-and-Permissions.md#rotom-ai-outbound-ssh-administration) |
| Add or verify Rotom AI's `ai-*` SSH client aliases to Gateway, NAS, and PVE | [07 — Rotom AI outbound SSH administration](07-Users-and-Permissions.md#rotom-ai-outbound-ssh-administration) |
| Review retired Desktop Commander diagnostics and remaining cleanup | [07 — retired Desktop Commander](07-Users-and-Permissions.md#remote-desktop-commander-restricted-ssh-diagnostics) |
| Configure or recover Rotom `ai` or PVE administrator login shells and Oh My Zsh (including PVE `root`) | [07 — AI identity and access](07-Users-and-Permissions.md#ai-interactive-shell-configuration) and the [PVE Recovery bootstrap](../internals/tooling/pve-recovery/README.md) |
| Choose Infisical or a local secret file; add or retrieve a Rotom credential | [07 — credential source decision and Infisical workflow](07-Users-and-Permissions.md#choose-infisical-or-a-local-secret-file) |
| Inspect or recover personal SSH files using Bitwarden or the separate Infisical project | [07 — personal SSH file recovery](07-Users-and-Permissions.md#personal-ssh-file-recovery) |
| Plan or verify recovery of everything hosted at `secrets.rotom.casa` | [05 — complete Infisical recovery plan](05-Backup-and-Restore.md#complete-infisical-recovery-plan); use the [total-loss guide](../guide/PVE-and-Rotom-Total-Loss-Recovery.md#emergency-recovery-path) if PVE and Rotom are lost |
| SSH alias, target account, authentication method, or access-policy lookup | [07 — current SSH client and access register](07-Users-and-Permissions.md#rotom-side-ssh-client-and-access-register) |
| Name a new SSH key managed under RS | [07 — new SSH key naming](07-Users-and-Permissions.md#new-ssh-key-naming) |
| Filesystem-path lookup | [08 — current and historical filesystem topology](08-Rotom-Directory-Tree.txt) |
| Public support site is stale or publisher synchronization failed | HIS owns the current publisher procedure; start from the [HIS repository](https://github.com/jaredwines/home-infrastructure-support) |
| Locate RS delivery, rollback, or recovery evidence for RC (Rotom Compose) | [02 — retained RC delivery and recovery reference](02-Docker-Services.md#update-rotom-compose-configuration); routine updates use the applicable HIS procedure from the [HIS repository](https://github.com/jaredwines/home-infrastructure-support) |
| Start or resume work from a Linear ticket | [00 — Linear Ticket Activation Contract](00-Rotom-Change-Log.md#linear-ticket-activation-contract) |
| RS maintenance or publication | [00 — documentation maintenance rules](00-Rotom-Change-Log.md#current-documentation-maintenance-rules) |
| Review dated RS changes | [09 — protected change history](09-RS-Change-History.md#change-history) |

Procedures answer **what to do**; current-state sections answer **what exists**. Reconstruction material supports disaster recovery. Historical and retired sections are evidence, not current instructions. Document `00` is the sole RS maintenance authority.

### Maintaining the RS Recovery and Rollback Reference

Follow the canonical [Runbook-First Maintenance Standard](00-Rotom-Change-Log.md#runbook-first-maintenance-standard) for the RS reference set. RS recovery and rollback references must remain reachable from this router within one or two links. Update this table whenever a retained RS reference, heading, filename, destination, or owner changes. Routine procedures belong to HIS; this document routes RS recovery/rollback work and supporting as-built references.

### Recommended reading path

1. Read **Current Rotom Summary** for a system-wide orientation.
2. For routine server work, use HIS. For recovery/rollback or RS source questions, use the task router above or **Choose by Subject** below.
3. In that document, read its navigation/authority block and current-state sections before any procedure.
4. Review **Outstanding and Needs Verification** for uncertainty that must not be guessed through.
5. Consult preserved history only for provenance, rollback context, or reconstruction, and reconcile it with current sections plus read-only live evidence first.

The inventory summarizes cross-system facts but does not replace the detailed subject owners listed below. HIS owns routine procedures; RS owns its retained recovery/rollback references and source maintenance. When a summary and a detailed owner appear inconsistent, preserve both, investigate the evidence dates, and record the discrepancy rather than silently choosing one.

### Jared-confirmed recovery follow-up closure — 2026-10-14

Jared confirmed completion and verification of the current Rotom Restic full-data-read plus restore rehearsal, current Rotom VM Backup VMA verification or disposable restore, Libraries/Paperless NAS snapshot retention plus isolated restore, NAS metadata persistence after a NAS/UniFi Drive event, controlled live Libraries-NFS-loss behavior, end-to-end Wake-on-LAN, VPN credential rotation, UniFi/router-policy review, full isolated Palworld disaster-recovery rehearsal, authenticated Paperless acceptance, Fran PVE browser login, legacy proxy-record review, certificate renewal, and dormant Docker-artifact review. Detailed transcripts, identifiers, and retain/remove decisions were not supplied in this chat; retain historical test evidence below as history, but do not present these items as current gaps.

### Choose by subject

Start here, then follow the canonical subject document instead of relying on duplicated detail:

| Need | Canonical source |
|---|---|
| Documentation governance and required checks | [00 — maintenance contract and history index](00-Rotom-Change-Log.md) |
| Dated documentation and system-change history | [09 — protected change history](09-RS-Change-History.md) |
| Containers, Compose, images, deployment, and application workflows | [02 — Docker service operations and current contracts](02-Docker-Services.md) |
| Addresses, DNS, ports, proxying, TLS, and exposure | [03 — network, domain, and access-path operations](03-Network-and-Domains.md) |
| NAS exports, NFS mounts, storage ownership, and automounts | [04 — NAS storage contracts and mount recovery](04-NAS-and-Storage.md) |
| Backup scope, repositories, verification, and restore | [05 — backup architecture, assurance, and restore procedures](05-Backup-and-Restore.md) |
| Timers, maintenance, monitoring, and administration workflow | [06 — maintenance, Homepage monitoring, automation, and publication](06-Maintenance-and-Automation.md) |
| Accounts, UID/GID contracts, ACLs, sudo, and access policy | [07 — identities, permissions, and administrative access](07-Users-and-Permissions.md) |
| Filesystem topology and important paths | [08 — current topology and retained historical paths](08-Rotom-Directory-Tree.txt) |

Within each subject document, choose the applicable procedure and read its current-state inputs first. Use historical or pre-migration evidence only for provenance, reconstruction, or recovery; do not replay it as current instruction without reconciling it against live read-only state.

## 2. Current Rotom Summary

**Evidence date:** 2026-11-10 unless a row states otherwise.

Rotom is Debian 13 VMID 100 on Proxmox VE host `pve`. The guest uses reserved address `192.168.1.69`; PVE uses `192.168.1.68`; the UniFi NAS uses `192.168.1.70`.

**Recovery rehearsal cleanup, 2026-12-18:** The temporary nested PVE test VMID `101` and its 24 GiB disk were removed after the isolated recovery rehearsal; temporary restored Rotom VMID `102`, its USB-backed test disks, test-only bridge and storage definition were also removed. Production Rotom VMID `100` remained running. The PVE 9.2 installer and synthetic fixture ISO remain on local ISO storage. The separately prepared `PVE_RECOVERY` USB contains the candidate recovery bundle, verified PVE host staging archive, and an unencrypted PVE Restic password copy; see the [PVE Recovery guide](../guide/PVE-Recovery-Online-and-USB-Methods.md#start-here) for its scope and remaining first-run limitation.

**Current memory (verified 2026-12-16):** PVE recognizes two installed 16 GB modules and reports 31.2 GiB usable memory. Rotom VMID 100 is configured for 22 GiB (`22528` MiB) with ballooning disabled. The previous VM allocation was 12 GiB (`12288` MiB). After the change and guest restart, PVE reported about 7.1 GiB `MemAvailable`, negligible swap use, and no current memory pressure; this is a point-in-time result, not a guaranteed reserve under future load. Jared subsequently reported that direct PVE sign-in from an independent client and authenticated sign-in to one Rotom application both passed after the restart; the exact client and application were not identified. The total-loss recovery guide uses this current VM allocation as its replacement-hardware sizing input.

On 2026-11-10, the reviewed deployment had 22 Compose definitions and the observed runtime had 29 containers total, 26 running, 22 networks including Docker defaults, 14 volumes, and 22 unique image IDs. Seerr was the newest Libraries container at that baseline; Audiobookshelf was added and Master Interview retired on 2026-12-07. The legacy proxy definition was replaced by Caddy, leaving 23 reviewed Compose definitions; Infisical raised the total to 24, and offline Ansible raised it to 25 on 2026-12-29. All three services were stopped at the 2026-10-20 observation. Palworld Jared later restarted and last exited on 2026-10-29 13:17 PDT; Palworld Fran and Jared Wines last exited on 2026-10-20 18:02 and 18:01 PDT respectively (Docker inspection, 2026-12-08). The two unused Arcane-created volumes date from 2026-10-21. The observed 14-volume inventory conflicts with the prior two-named-volume record and requires a separately authorized ownership/desired-state review; no volume was created, removed, or changed by the Seerr deployment. Those unrelated items remain unresolved rather than being restarted or removed by this task. The active definitions remain grouped under five local domains:

| Domain | Identity | Active roots | Current services |
|---|---:|---|---|
| Platform | `997:5002` | `/srv/rotom/{stacks,appdata,secrets}/platform` | Caddy with CaddyUI, Homepage with Glances, Arcane, Command Center, Cloudflare DDNS, Infisical, Rotom Support, Seafile, Sambee, Ansible CLI and Semaphore UI (separate non-root identity; one-host checks for Gateway, NAS, and PVE; Semaphore has a public HTTPS route through Caddy and a loopback-only direct listener) |
| Libraries | `127:5000` | `/srv/rotom/{stacks,appdata,secrets}/libraries` | Jellyfin, Radarr, Sonarr, Prowlarr, qBittorrentVPN, RomM, Paperless, Seerr, Audiobookshelf |
| Hosted Websites | `902:5004` | `/srv/rotom/{stacks,appdata}/hosted-websites` | Aloha Millworks, Jared Wines |
| Game Servers | `995:5001` | `/srv/rotom/{stacks,appdata,secrets}/game-servers` | Palworld Jared, Palworld Fran |
| Smart Home | `126:5003` | `/srv/rotom/{stacks,appdata}/smart-home` | Home Assistant, Homebridge |

The five service accounts are locked. Their NSS home fields still name absent `/home/<service>` paths; those paths are not deployment or recovery roots. Human administrators are Jared and Fran. Fran is a full administrator and the sole human member of Docker group GID `989`; Docker membership is root-equivalent.

The reviewed non-secret Compose sources and necessary MkDocs support files are published in Home Infrastructure Compose (HIC), `https://github.com/jaredwines/home-infrastructure-compose`, under `hosts/rotom/`. HIC `main` at `b3792456b9218072a1e765e17d9b4b0f2e4b5403` maps its 28 deployment files to the existing live paths under `/srv/rotom/stacks`. The live deployment checkout remains a separate, clean, path-preserving tree at `afae761a5c77ecf773f16d75834e612009bc2a31`; do not fast-forward it through the host-separated source layout. Follow the Ansible stage and host-helper procedure in document 02 for an authorized exact-unit RC update. HIC remains a configuration source and off-site history, not a secret store, full system backup, or authority to recreate retired services.

Caddy/CaddyUI replaced legacy proxy on 2026-12-07. Caddy owns ports 80/443; CaddyUI and the Caddy admin API are loopback-only, with public password-authenticated administration at `caddy.rotom.casa`; forced TOTP is off and optional per-user TOTP remains available. The active route source is the complete RC-owned JSON file `/srv/rotom/stacks/platform/caddy/caddy.json`; CaddyUI startup sync is disabled. Codex uses Caddy CLI operations and sanitized loopback admin-API inspection; CaddyUI is for human inspection. The 2026-12-30 Semaphore route is `ansible.rotom.casa` to loopback `127.0.0.1:3005`; trusted HTTPS `200` and HTTP `308` were verified from Rotom, with HTTPS `200` also returned by three off-network nodes in Germany, India, and Poland after the TOTP setting change ([check report](https://check-host.net/check-report/64f9f34fkb14)). Public DNS returned `68.8.40.225`. The current route table in document 03 has 23 application hostnames plus its wildcard fallback. The Caddy-managed `*.rotom.casa` certificate uses Cloudflare DNS-01; `jaredwines.com` has its own Caddy-managed certificate. Caddy has a read-only Libraries NAS Games bind for RomM delivery; document 04 owns its boot recovery when that bind is unavailable. The legacy proxy container, Compose definition, stack and appdata directories, and Caddy mounts to legacy proxy certificate files are removed. The pre-cutover Restic snapshot remains the legacy proxy recovery copy; see document 03.

Infisical runs as a three-container Platform stack, with a loopback-only application listener and public `secrets.rotom.casa` sign-in route. Its 17 migrated credentials are in the `prod` environment; direct CLI lookup is documented in 07. On 2026-12-08, Jared supplied a cellular screenshot of signed-in access to the Rotom organization overview. A scoped isolated restore of Restic snapshot `7be18512` booted recovered Infisical against recovered PostgreSQL/Redis and returned health `200`; authenticated behavior of that recovered instance was not tested. Documents 03 and 05 own the respective evidence and limits. Homepage and Glances share `/srv/rotom/stacks/platform/homepage/compose.yaml` and the private `homepage_default` network. Glances has no host listener. Command Center uses `/srv/rotom/stacks/platform/command-center/compose.yaml`, immutable linux/amd64 image digest `sha256:6f31d2117647d1db593ea1cbd9f5cb9cf2128c93014faf23c77a746fb3d3df01`, and loopback-only `127.0.0.1:8790`. Master Interview was retired on 2026-12-07; its Compose definition, container, local image and network, loopback listener, proxy route, Homepage entry, and dedicated local files are absent. `jaredwines.com` was running on 2026-12-13 with loopback-only port `7777` and public HTTPS through Caddy; document 02 owns its service contract and document 03 its access path. Aloha publishes `7778:80`.

Cloudflare DDNS and Prowlarr use explicit container DNS `192.168.1.1` to avoid the Docker boot-time resolver race; Prowlarr's 2026-10-20 recreation restored external indexer resolution. Arcane uses canonical URL `https://arcane.rotom.casa`; it has no project-directory configuration or host Compose-directory bind, and its project database contains zero records. The post-reset UI screenshot showed Auto Update, Image Update Watcher, and Auto Heal enabled, with Scheduled Prune, Image Auto Patch, and Vulnerability Scan disabled. On 2026-12-08, Arcane's authenticated settings API and read-only database inspection both reported image event watching and project-symlink following disabled. Document 06 owns the dated settings and historical discrepancy; actual watcher behavior remains unverified. Both Palworld servers retain restart policy `unless-stopped` but were observed stopped as described above.

Desktop Commander was retired on 2026-12-17; its service and remote diagnostic access were removed. The `desktopcmd` account and residual home remain; UID 1001 is also used by Infisical. See [07](07-Users-and-Permissions.md#remote-desktop-commander-restricted-ssh-diagnostics) for evidence and outstanding cleanup.

## 3. Current Storage Summary

Rotom has three current guest NFSv4.1 systemd-automount contracts:

| NAS export | Guest path | Purpose |
|---|---|---|
| `192.168.1.70:/Libraries` | `/mnt/nas-libraries` | Root-level `games/`, `movies/`, `shows/`, `torrents/`, `audiobooks/`, and `documents/paperless/` payload plus the qBittorrent sentinel |
| `192.168.1.70:/Rotom_Restic_Backup` | `/mnt/nas-rotom-restic-backup` | Rotom Restic repository |
| `192.168.1.70:/Cloud` | `/mnt/nas-cloud` | Seafile library data and readiness sentinel |

After the 2026-10-20 Libraries-layout reboot, Libraries returned read/write with both generated unit layers active. Its recovery helper validates the exact source and current required layout, re-arms the generated automount after boot-time start-limit failure, and conditionally recovers only eligible NAS-dependent containers. Later that day, Jared-reported deletion of the three unused NAS drives was reconciled on Rotom: their fstab entries, generated units, and empty local mountpoint directories were removed. Before the final Docker reset, both remaining NFS contracts were rechecked read/write; do not infer that state persists across a NAS or mount incident without a fresh check.

Historical guest paths such as `/mnt/nas-media`, `/mnt/nas-library`, `/mnt/nas-downloaders`, `/mnt/nas-documents`, `/mnt/nas-filesync`, `/mnt/nas-web`, `/mnt/nas-gameserver`, `/mnt/nas-smarthome`, `/mnt/nas-customapps`, `/mnt/nas-apps`, `/mnt/nas-auth`, `/mnt/nas-shared-drive`, `/mnt/nas-game-servers`, `/mnt/nas-smart-home`, and `/mnt/nas-hosted-websites` are retired locally. Do not recreate them from historical records.

## 4. Current Backup and Recovery Summary

- **Rotom Restic Backup:** repository `/mnt/nas-rotom-restic-backup/rotom-restic-backup`; worker `/usr/local/sbin/rotom-restic-backup`; timer around `03:00`; retention `7 daily / 4 weekly / 12 monthly`; protected local credential path `/etc/restic/restic-repository-password`. The worker's consistent SQLite staging includes Command Center and Sambee; snapshot `3c5ea6b7` verified Command Center on 2026-10-24, and snapshot `5c11d86d` verified Sambee on 2026-11-09. On 2026-12-08, snapshot `7be18512` passed a complete isolated file restore, verification, 25 SQLite integrity checks, and disposable Paperless/RomM database checks; [document 05](05-Backup-and-Restore.md#6-recovery-critical-historical-evidence) owns the evidence and limits. Seerr's VM-local configuration is included through the existing `/srv` scope; snapshot `eeb209e6` verified that its configuration paths are present, but no isolated Seerr restore was performed. Retired Master Interview files were verified in historical snapshot `dec72abb` on 2026-12-04; backup history and retention were not changed by retirement.
- **PVE Restic Backup:** repository `/mnt/nas-pve-restic-backup/pve-restic-backup`; daily `04:00`; current credential path `/etc/restic/restic-repository-password` on PVE. On 2026-12-09, snapshot `89432d02` passed a full repository-data read and an isolated restore of 118 regular files; [document 05](05-Backup-and-Restore.md#6-recovery-critical-historical-evidence) owns the evidence and limits.
- **Audiobookshelf protection:** its VM-local `/config` and `/metadata` fall under Rotom Restic's `/srv` scope; automatic snapshot `d25d01a8` on 2026-12-07 includes the worker's consistent Audiobookshelf SQLite staging, which passed `quick_check`. The staged and appdata SQLite copies from snapshot `7be18512` passed full integrity checks after an isolated restore on 2026-12-08; application startup was not tested. Audiobook files under `/mnt/nas-libraries/audiobooks` require NAS-side snapshots; the December 8 Libraries recovery point includes the `audiobooks` directory, but no audiobook file or playback was recovered.
- **Rotom VM Backup:** Proxmox job `rotom-vm-daily`; VMID `100`; daily `05:00`; snapshot mode with zstd; retention `7 daily / 4 weekly / 6 monthly`. The 2026-12-09 archive completed a disposable `qmrestore` extraction as VMID `991`; no boot was evidenced. [Document 05](05-Backup-and-Restore.md#6-recovery-critical-historical-evidence) owns the result.
- **NAS-resident application data:** outside Rotom Restic because `/mnt` is excluded. Confirm the applicable NAS snapshot and isolated-restore path before relying on it.

**Seafile:** server deployment and the fail-closed Cloud startup guard belong to [02 — service contracts](02-Docker-Services.md#2-current-service-contracts); the Cloud export belongs to [04 — storage policy](04-NAS-and-Storage.md#1-current-storage-and-recovery-policy). [05 — NAS-resident application protection](05-Backup-and-Restore.md#5-nas-resident-application-data) owns the separate VM-local MariaDB/Restic and NAS library-data recovery boundaries and their evidence. [06 — Seafile client for Jared](06-Maintenance-and-Automation.md#seafile-client-for-jared) owns local client synchronization; [07 — application-specific access boundaries](07-Users-and-Permissions.md#4-application-specific-boundaries) owns the `ai` account's read-only Seafile-tree and writable shared-folder ACLs.

On 2026-10-20, Jared intentionally cleared the Rotom Restic repository, PVE Restic repository, and every retained VMID 100 VMA archive. Final checks then showed two new Rotom Restic snapshots (latest `f6cae3c8`, 14.165 GiB), two new PVE Restic snapshots (latest `00600860`, 232.049 KiB), and one VMID 100 VMA archive, `vzdump-qemu-100-2026_10_20-19_01_20.vma.zst` (34,853,099,624 bytes). The existing timers and `rotom-vm-daily` job were retained throughout; select and verify an appropriate current recovery point before relying on protection.

Current recovery procedures and limitations are owned by [05 — Backup and Restore](05-Backup-and-Restore.md). Backup layers are complementary and must not be treated as interchangeable.

On 2026-10-17 Jared confirmed that the router/WAN, PVE, NAS control plane, and NAS snapshot protection are working and asked that further authenticated inspection be waived. This resolves them as active audit gaps; exact control-plane exports were not captured and must still be rechecked during a relevant incident or configuration change.

## 5. Retired Infrastructure Warnings

Uptime Kuma and its Rotom/PVE alert-delivery layer, Syncthing, Gamarr, JDownloader, the ROM importer, Igir automation, and the browser-upload bridge are retired. Their former service ports `3002`, `8384`, `6767`, and `8090` had no listeners during the 2026-10-15 audit.

The former external Docker bridges `rotom-proxy`, `rotom-arr`, and `rotom-monitoring` are absent from active Compose definitions. Actual residual Docker objects were not independently enumerated during the documentation cleanup; do not infer authorization to delete any object.

The alerting worker, units, timers, scripts, Homepage integration, and delivery configuration are absent. The root-only `/var/lib/rotom-alerting` directory contains six retained state files (metadata verified 2026-12-08); its existence is not evidence that alerting is active.

## 6. Outstanding and Needs Verification

- The October 15 root-only pre-change NAS-recovery helper and matching shared-bridge archives were not found on the guest root filesystem in the December 9 read-only audit. Historical records of their creation do not establish current availability. Do not use them as a current rollback source; verify an incident-specific backup or archive before relying on it. External media and older backup snapshots were not searched.
- Arcane deliberately has zero Projects and no host Compose-directory bind. This prevents its Projects UI from editing the Compose trees, but its writable Docker socket remains root-equivalent control of the Docker daemon. On 2026-12-08, its authenticated settings API and database both reported image event watching and project-symlink following disabled. Confirm the desired settings and actual behavior before any change; document 06 owns the detail.
- Continue normal monitoring of the historical PVE NIC/reset and non-fatal iGPU option-ROM warning. Do not infer a single cause without new evidence.
- Select and verify an incident-appropriate recovery point at recovery time; retention changes available snapshot and archive sets.

## 7. Rotom Support Model

Rotom Support is all intentionally tracked content in the Rotom-Support repository. Local untracked files, ignored files, temporary artifacts, generated output, and Git's internal metadata are not part of RS merely because they exist inside the checkout. The numbered files `00`–`09` in `runbook/` are the current ten-file Core Numbered Reference Set. HIS (`jaredwines/home-infrastructure-support`, repository ID `1496725896`) is the accepted routine-procedure authority for Rotom, Gateway, NAS, and PVE. RS retains recovery and rollback procedures and supporting as-built evidence; its runbook remains the canonical RS maintenance and retained recovery reference.

Other tracked areas are RS components with narrower purposes: `architecture/` explains system relationships and orientation; `guide/` supplies supplementary task and recovery guidance; `internals/` supports agents, tooling, validation, and publication; and root-level files govern or navigate the repository and provide Git configuration or metadata according to their individual purpose. Optimize the runbook for AI assistants; optimize these and all other non-runbook RS components, including future areas and document types, for both AI assistants and humans. RS membership does not make these areas canonical operational procedure or allow them to override the runbook.

The active RS checkout is `/home/ai/projects/rotom-support` for Rotom's `ai` account and `/Users/jared/Documents/ChatGPT/rotom-support` on the Mac. Rotom's `ai` profile resolves it through `~/.config/rs/repository`; append `runbook/` to locate the numbered files. The Mac resolver configuration points to its checkout; `/usr/local/bin/rs` was independently installed and verified there. Its `/usr/local/bin/rr` is a verified compatibility wrapper for `rs`.

**Verified 2026-12-24:** Rotom, Gateway, NAS, and PVE now use account `ai` at their preserved UIDs/GIDs `1003:1003`, `1000:1000`, `1005:1005`, and `1002:1002`. No account under the previous username remains on those hosts. Remote homes are `/home/ai`; the existing authorized-key bytes, passwords, sudo access, and intended supplementary groups were preserved. Wartortle and Blastoise verified the strict `ai-*` SSH aliases to all four hosts; Rotom verified its three outbound aliases and sudo. NAS's active SSH Match file is now `21-ai-auth.conf`; its full `AllowGroups` policy and restricted rsync command passed validation after the rename. Wartortle and Blastoise report their four client key pairs and config identity paths migrated to `to_ai`, with all four post-migration key-only checks passing on each client. Jared later reported deleting the Seafile SSH recovery copies because he no longer needs them. On Rotom, the synchronized `shared-folder` is empty and `seaf-cli` reports `synchronized`; Seafile is no longer a current SSH recovery source. All 16 `to_ai` private/public key entries in the personal Infisical project decode as valid files and match their retained `to_former-ai` source bytes. Jared supplied updated Wartortle and Blastoise configs after removing all obsolete `former-ai-*` blocks. Their Infisical config recovery entries match the supplied files byte for byte, and read-only `ssh -G -F` checks resolve all eight `ai-*` aliases to the expected `ai` users, hosts, keys, and strict host checking. The 16 corresponding Wartortle and Blastoise Bitwarden key recovery notes and two config notes were updated in place and privately read back against Infisical and the supplied configs; Bitwarden was locked and its temporary session bridge removed afterward. Old-name Infisical entries remain as rollback copies. Rotom's three outbound key pairs, local `authorized_keys`, `known_hosts`, and current SSH config have byte-verified AI-named Infisical recovery copies. The separate GitHub recovery key and AI Rotom App PEM have AI-named local and Infisical copies; the config and App helper use the new paths, and App credential issuance passed with output suppressed. Prior local files were moved to dated AI-named rollback filenames after their Bitwarden notes were reconciled. The PVE recovery builders now select the byte-verified `/ssh/pve/users/ai/authorized_keys/authorized_keys` source; its Bitwarden note was reconciled and privately read back. Eleven matched authorized-key labels on the four hosts were updated to AI names without changing key bytes, and the retired Rotom control key was removed with its old file retained as rollback. A follow-up fingerprint audit mapped seven Rotom-local Jared/Fran keys and changed their comments to AI without changing key blobs; it also removed one stale Wartortle-to-AI assistant authorization on each host while preserving the current Wartortle-to-AI key. The mistaken Blastoise key was removed from PVE root; only the retained root@proxmox key remains there. Rotom's missed SSH user match was corrected to `ai`; syntax validation and effective-policy comparisons passed before reload. The follow-up audit refreshed the 128GB USB AI and PVE-root authorized-key files from live PVE and byte-compared them, retaining previous copies. Its offline RS archive was refreshed from the committed audit tree and checksum-verified; the previous archive remains on the USB; see `runbook/07-Users-and-Permissions.md`. On Rotom, `/home/ai/projects/rotom-support` is the active checkout, `/home/ai/.config/rs/repository` points to it, and `rs path` resolves it. `/home/ai/projects/rotom-compose` remains a navigation symlink to `/srv/rotom/stacks`; RC remains in its operational location with existing ownership and RS procedures. Resolve symlinks before inventorying repositories to avoid duplicate processing.

Since 2026-12-30, the public **Rotom Support** portal publishes tracked files from `jaredwines/home-infrastructure-support` (HIS) `main` through the root-owned deployment clone `/srv/rotom/appdata/platform/mkdocs-rr/repository`. The site keeps its existing loopback Nginx service and public `support.rotom.casa` route. The owner accepted HIS for routine procedures on Rotom, Gateway, NAS, and PVE; RS remains available for recovery and rollback while HIA recovery packaging, recovery-media verification, and fresh-hardware rehearsal remain incomplete. SS remains authoritative for Steam Deck. Published original bytes are available under `/raw/`, and compatibility pages and raw aliases retain the previous RS paths. The publisher checks for changes every five minutes. See [06 — Documentation and Synchronization Workflow](06-Maintenance-and-Automation.md#6-documentation-and-synchronization-workflow).

## 8. Current Source Map

| Repository area | Role and authority | Audience optimization |
|---|---|---|
| `runbook/` | Canonical RS maintenance and retained recovery/rollback references, plus supporting as-built evidence; HIS owns routine procedures | AI assistants; human readability supports oversight |
| `architecture/` | Explanatory architecture and orientation; must defer to applicable current runbook facts and procedures | AI assistants and humans |
| `guide/` | Supplementary task and recovery orchestration; separately validated and not a canonical operational fact owner | AI assistants and humans |
| `internals/` | Agent support, guarded tooling, tests, and publication implementation; not an operational runbook collection | AI assistants and humans |
| Root-level tracked files and future non-runbook areas | Repository governance, navigation, and other purposes according to each component's defined role | AI assistants and humans |

If another RS component conflicts with the applicable current runbook about Rotom's operation or documented current state, preserve and report the discrepancy, investigate the evidence, and resolve current guidance in favor of the runbook authority rather than silently rewriting either source.

### Core Numbered Reference Set

| File | Canonical subject |
|---|---|
| `00-Rotom-Change-Log.md` | Maintenance contract and history index |
| `01-Rotom-Server-Inventory.md` | Task router and current high-level inventory |
| `02-Docker-Services.md` | Applications, containers, Compose, and service recovery |
| `03-Network-and-Domains.md` | Addressing, listeners, DNS, TLS, proxying, and access |
| `04-NAS-and-Storage.md` | NAS exports, mounts, storage identity, and mount recovery |
| `05-Backup-and-Restore.md` | Backup systems, recovery evidence, and restore procedures |
| `06-Maintenance-and-Automation.md` | Timers, maintenance, monitoring, and RS tooling |
| `07-Users-and-Permissions.md` | Accounts, ownership, privilege, ACLs, and access |
| `08-Rotom-Directory-Tree.txt` | Concise current topology and recovery-critical paths |
| `09-RS-Change-History.md` | Protected dated RS change history |

## 9. Canonical Fact Ownership

Document 01 routes tasks and summarizes current state; it does not replace the detailed owning documents. Application facts belong to document 02, transport to 03, storage and NAS contracts to 04, backup scope, retention, recovery evidence, and ordinary restores to 05, schedules, monitoring, Homepage card standards, and automation to 06, identities to 07, topology to 08, governance to 00, and dated change history to 09. The repository's supplementary total-loss guide orchestrates these subjects without becoming an RS fact owner.

When a current fact changes, update its owner, affected runbook procedure, task-router destination if needed, revalidation triggers, structural tests, and the protected change log in the same authorized task.

Place future material using [Content Placement and Document Layout](00-Rotom-Change-Log.md#content-placement-and-document-layout). Preserve essential offline recovery inputs in the guide while linking to their canonical owners.
