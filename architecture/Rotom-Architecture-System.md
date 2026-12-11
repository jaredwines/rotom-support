# Rotom Architecture System

**Artifact class:** Supplementary RS architecture document; not a canonical operational source
**Document role:** Newcomer-friendly map of Rotom's services, access paths, storage, and data protection
**Evidence baseline:** Rotom Support plus dated read-only live inspections through 2026-11-13
**Documentation updated:** 2026-12-11 — Correct Jellyfin mount-mode summary
**RS index:** [01 - Rotom Server Inventory](../runbook/01-Rotom-Server-Inventory.md)

This guide is for newcomers, administrators, and recovery operators who need to understand how Rotom's infrastructure and services fit together. Use it to learn the system and identify the right source; use the numbered Rotom Support (RS) documents for authoritative configuration, troubleshooting, and recovery procedures.

**Dated inventory snapshot:** The detailed service inventory below combines read-only observations from 2026-10-17 and 2026-10-20 with later RS updates. It is an orientation aid, not a complete current inventory or health check. Later changes include Seerr, Seafile, Sambee, Audiobookshelf, the Caddy cutover, and Master Interview's retirement. Treat each **Verified live** status as evidence for its stated date; **Documented current** rows summarize RS and are not fresh live checks. Use runbooks [01](../runbook/01-Rotom-Server-Inventory.md), [02](../runbook/02-Docker-Services.md), and [03](../runbook/03-Network-and-Domains.md) for current services, deployment contracts, and routes.

## Quick orientation

Rotom is a Debian VM on the Proxmox host `pve`. It runs five groups of applications and stores their configuration and other state on the VM. A separate UniFi NAS holds Libraries data, Seafile Cloud data, and backup destinations. Web requests reach applications through Caddy or selected direct LAN ports.

The protection layers have different jobs: Rotom Restic covers selected guest-local data, PVE backs up the VM disk and its own host configuration separately, and NAS snapshots protect external application data under the coverage recorded in runbook 05. External NFS content is not inside the VM backup. The main backup destinations share a physical site; no off-site layer is documented.

For a compact visual overview, see the [Rotom Architecture Diagram](Rotom-Architecture-Diagram.md). The sections below retain the dated inspection details and links needed to investigate each part of the system.

## Start here

- For the visual overview, open the [architecture diagrams](Rotom-Architecture-Diagram.md). For context, read **System at a glance**, then the request and storage sections below.
- For an active fault or planned change, use the [Server Inventory task and symptom router](../runbook/01-Rotom-Server-Inventory.md#start-by-task-or-symptom) instead of treating this overview as a procedure.
- For replacement-hardware recovery after losing PVE and Rotom, begin with the [Total-Loss Recovery emergency path](../guide/PVE-and-Rotom-Total-Loss-Recovery.md#emergency-recovery-path).
- When a status label shows uncertainty or a mismatch, follow the linked numbered source and verify live state before acting.

## Reading the status labels

- **Verified live** means a dated observation on Rotom. An explicit row date governs that row; undated baseline rows refer to the 2026-10-17 inspection.
- **Owner-confirmed** means Jared confirmed the external system or policy is working, although this review did not export its authenticated configuration.
- **Documented, not observed** means current RS describes the item, but this review did not inspect the external system that owns it.
- **Active mismatch** means live state and the current RS differ. The guide reports both and does not silently choose one.
- **Documented inactive** means the item is intentionally retained but not running.
- **Retired** means it must not be treated as a current service or recreated from history without new evidence and authorization.
- **Uncertain** or **inferred** identifies a conclusion that the available evidence does not fully prove.

## System at a glance

Rotom is a Debian 13 virtual machine, VMID `100`, hosted by the Proxmox VE server `pve`. It is the main application server for a small collection of home, media, document, website, game-server, monitoring, proxy, and administration services. Most applications run as Docker Compose projects.

Rotom's main responsibilities are:

- run and supervise Docker applications;
- use Caddy for HTTPS termination and hostname routing, managed through CaddyUI;
- keep VM-local application state under `/srv/rotom`;
- mount authoritative shared data and backup repositories from the NAS;
- publish the Homepage dashboard and read-only status surfaces;
- create scheduled Restic backups of selected VM-local data; and
- participate in whole-VM and PVE-host backup workflows owned by the Proxmox host.

The three core systems use reserved LAN addresses:

| System | Address | Role | Verification status |
|---|---:|---|---|
| `pve` | `192.168.1.68` | Proxmox hypervisor, whole-VM backups, and PVE configuration backup | Backup schedules/results **verified through read-only status API**; remaining host configuration **owner-confirmed** working |
| `rotom` | `192.168.1.69` | Debian VM and Docker application host | **Verified live** |
| UniFi UNAS 2 | `192.168.1.70` | NFS storage for Libraries data and backup destinations | Exact Rotom NFS sources **verified live**; NAS control plane and snapshot protection **owner-confirmed** working |

Important external dependencies are the UniFi router and LAN DNS/DHCP services, Cloudflare DNS and outbound DDNS, Caddy's Cloudflare DNS-01 certificate path, the NAS, Proxmox, and Internet services used by individual applications. Home Assistant also depends on passed-through hardware such as the ConBee II Zigbee adapter; qBittorrentVPN depends on its configured WireGuard VPN provider. Exact route, listener, TLS, and exposure details are maintained in [runbook 03](../runbook/03-Network-and-Domains.md).

## How requests reach Rotom

DNS resolves hostnames; it does not carry application traffic. Configured `*.rotom.casa` routes are public by default unless a hostname is explicitly marked private. The route and application login policy are separate controls.

The shared [architecture diagram](Rotom-Architecture-Diagram.md#2-how-requests-reach-services) shows these relationships.

Caddy owns ports 80/443 and uses the Caddy-managed Let's Encrypt wildcard certificate through Cloudflare DNS-01. CaddyUI's public login hostname is `caddy.rotom.casa`; its application listener and Caddy's admin API remain loopback-only. See document 03 for the current route inventory, private exceptions, verification evidence, and failure procedures. Some applications also listen directly on the trusted LAN; Palworld uses UDP ports rather than an HTTP route.

## Terms used here

- A **reverse proxy** accepts a web request and sends it to the correct internal application.
- An **upstream** is the application address and port behind the proxy.
- **TLS termination** means Caddy presents the HTTPS certificate, then connects to the application.
- **Loopback-only** means a port listens only on `127.0.0.1`, so another machine cannot reach it directly.
- A **Compose project** is one or more related Docker containers managed from one `compose.yaml` file.
- An **automount** is a configured filesystem that connects when first used instead of remaining mounted all the time.

## Domains and access

Caddy's current route table and access-policy evidence are maintained canonically in [runbook 03](../runbook/03-Network-and-Domains.md#2-current-access-paths). Historical route names and verification results are not current service instructions.

## Docker containers

The table below is a compact architecture view, not a full service contract. “Verified live” labels refer to their dated observations; later services are identified as documented in the current RS. Check the linked runbooks for current state before an operational decision.

The 2026-10-17 live inspection found 23 running containers across 18 active Compose definitions; its one intentionally stopped rollback container was removed on 2026-10-18. The 2026-10-20 pre-JAR-99 running set contained 21 containers because both supported Palworld containers were absent from the running set. Later runbook evidence records both as supported but stopped; that does not authorize restarting them. Each project normally has a private Docker network; Caddy, Home Assistant, and Homebridge intentionally use host networking. Glances is reachable only by Homepage on their shared private network.

The main path convention is:

- `/srv/rotom/stacks/<domain>/<project>/compose.yaml` for declarative deployment files;
- `/srv/rotom/appdata/<domain>/<project>/` for VM-local mutable state;
- `/srv/rotom/secrets/<domain>/` for protected inputs; and
- `/mnt/nas-*` for NAS-backed data or backup repositories.

### Platform

| Container | What it does | Important connections and storage | Status |
|---|---|---|---|
| `caddy` and `caddyui` | HTTPS front door and web-based route management | Host network; Caddy owns ports 80/443 and manages certificates; CaddyUI is loopback-bound; persistent data is under `/srv/rotom/appdata/platform/caddy` and `/srv/rotom/appdata/platform/caddyui` | **Verified live 2026-12-07**; route details are in runbook 03 |
| `homepage` | Main dashboard | Port `3001`; VM-local configuration; read-only Docker socket; reaches Glances by service name on `homepage_default` | **Verified live**, healthy |
| `glances` | System metrics for Homepage | No host listener; read-only host root and Docker socket; shares `homepage_default` with Homepage | **Verified live** |
| `arcane` | Docker/Compose management | Port `3552`; canonical URL `https://arcane.rotom.casa`; VM-local state; writable Docker socket; read-only Platform secrets; no host Compose-directory bind and zero registered Projects. On 2026-12-08, the authenticated settings API and database both reported image event watching and project-symlink following disabled; desired state and actual behavior remain open ([runbook 06](../runbook/06-Maintenance-and-Automation.md#3-arcane-automation)). | **Verified live**, healthy; Docker-socket control remains root-equivalent |
| Infisical | Rotom credential service | Three-container Platform stack with VM-local database and cache, protected local inputs, and a loopback app listener behind Caddy | **Documented current**; signed-in cellular access and a bounded isolated app/database restore were verified on 2026-12-08; runbooks 03 and 05 retain their limits |
| `cloudflare-ddns` | Updates Cloudflare DNS from Rotom | Outbound-only; reads a protected token file from `/srv/rotom/secrets/platform`; explicit DNS `192.168.1.1`; no inbound listener | **Verified live** after resolver correction; reports apex record current |
| `mkdocs-rr` | Serves the generated Rotom Support site | Loopback-only port `8082`; read-only generated site under `/srv/rotom/appdata/platform/mkdocs-rr/site` | **Verified live** |
| Command Center | Rotom administration dashboard | VM-local state; loopback upstream with a public Caddy route | **Documented current**; deployment details are in runbooks 02 and 03 |
| Seafile | File synchronization service | VM-local application state; library payload on the Cloud NAS mount | **Documented current**; startup and storage details are in runbooks 02 and 04 |
| Sambee | Private SMB-drive file access | VM-local state; loopback upstream with a Caddy route; no NAS mount or Docker socket | **Documented current**; deployment details are in runbooks 02 and 03 |

### Libraries

| Container | What it does | Important connections and storage | Status |
|---|---|---|---|
| `jellyfin` | Streams the media library | VM-local configuration; separate writable `/mnt/nas-libraries/{movies,shows}` binds and read-only `games` bind retained internally below `/data/library`; LAN port `8096` | **Verified live**; movie and episode partial streams passed after JAR-99 |
| `radarr` | Organizes movies | VM-local configuration; read/write Libraries mount at `/media`; torrent subpath additionally mounted read-only; LAN port `7878` | **Verified live** |
| `sonarr` | Organizes TV shows | VM-local configuration; read/write Libraries mount at `/media`; torrent subpath additionally mounted read-only; LAN port `8989` | **Verified live** |
| `prowlarr` | Supplies indexers to Radarr/Sonarr and related clients | VM-local configuration only; no NAS bind; LAN port `9696` | **Verified live** |
| `qbittorrentvpn` | Downloads through WireGuard/VPN | VM-local configuration; read/write `/mnt/nas-libraries/torrents`; read-only NAS readiness sentinel; loopback-only UI `8080` | **Verified live** |
| `romm` | RomM web application and game-library reader/uploader | VM-local data/assets/config/resources/backup; read-only `/mnt/nas-libraries/games` with only nested `/mnt/nas-libraries/games/roms` writable for browser uploads; talks to `romm-db` and `romm-valkey` on `romm_default`; loopback-only UI `8081` | **Verified live**; uploads, IGDB, and LaunchBox provider health passed on 2026-10-20 |
| `romm-db` | RomM MariaDB database | VM-local database under `/srv/rotom/appdata/libraries/romm/database`; private `romm_default` network | **Verified live**, healthy |
| `romm-valkey` | RomM cache/queue | VM-local Valkey data; private `romm_default` network | **Verified live** |
| `paperless` | Paperless document application | VM-local application/search/consume/export state; authoritative media at `/mnt/nas-libraries/documents/paperless`; talks to database and broker; loopback-only UI `8000` | **Verified live**, healthy; existing and controlled-import documents downloaded after JAR-99 |
| `paperless-db` | Paperless PostgreSQL database | VM-local database under `/srv/rotom/appdata/libraries/paperless/database`; private `paperless_default` network | **Verified live** |
| `paperless-broker` | Paperless Valkey job broker | VM-local broker data; private `paperless_default` network | **Verified live** |
| Seerr | Media request portal | VM-local configuration; connects to Jellyfin, Sonarr, and Radarr | **Documented current**; request workflow is in runbook 02 |
| Audiobookshelf | Audiobook upload and playback | VM-local configuration and metadata; audiobook files on the Libraries NAS mount | **Documented current**; upload and playback are in runbooks 02 and 04 |

### Hosted Websites

| Container | What it does | Important connections and storage | Status |
|---|---|---|---|
| `alohamillworks.com` | Serves the Aloha Millworks PHP/Apache site | Website content is VM-local and mounted read-only into the container; host port `7778`; no dependency on the retired Hosted Websites NAS boundary | **Verified live** |
| `jaredwines.com` | Serves the Jared Wines static Nginx site | Website content is VM-local and mounted read-only; loopback-only port `7777`; no dependency on the retired Hosted Websites NAS boundary | **Historical live observation**; current runbook records supported but stopped, with no active Caddy route |

### Game Servers

| Container | What it does | Important connections and storage | Status |
|---|---|---|---|
| `palworld-server-jared` | Jared's Palworld server | VM-local world/server state under `/srv/rotom/appdata/game-servers/palworld-jared`; UDP `8211` and `27015`; does not use the retired Game Servers NAS boundary | **Documented current: supported but observed stopped**; historical 2026-10-20 running set omitted it |
| `palworld-server-fran` | Fran's Palworld server | VM-local world/server state under `/srv/rotom/appdata/game-servers/palworld-fran`; UDP `8212` and `27016`; does not use the retired Game Servers NAS boundary | **Documented current: supported but observed stopped**; historical 2026-10-20 running set omitted it |

### Smart Home

| Container | What it does | Important connections and storage | Status |
|---|---|---|---|
| `home-assistant` | Home automation platform | Host network for discovery; VM-local `/config`; host D-Bus and ConBee II passthrough; explicit router DNS; no dependency on the retired Smart Home NAS boundary | **Verified live** |
| `homebridge` | HomeKit bridge | Host network for discovery; VM-local `/homebridge`; explicit router DNS; no dependency on the retired Smart Home NAS boundary | **Verified live** |

The prior Arcane named volumes were intentionally removed during the 2026-10-20 Docker reset. New Arcane internal volumes were recreated with the service; inspect their current attachment and contents before any cleanup.

Services documented as retired, including Uptime Kuma, Syncthing, Gamarr, JDownloader, the ROM importer, Igir automation, and the browser upload bridge, had no current container objects in the live inventory. They are not omitted accidentally; they are retired rather than current Docker containers.

## NAS storage

### Current Rotom and PVE storage contracts

| Mount or path | What it is and what it stores | Services that depend on it | Persistence and backup relationship | Status |
|---|---|---|---|---|
| `/mnt/nas-libraries` | NFSv3 export `Libraries/.data`; authoritative media/game library, torrents, and Paperless media | Jellyfin, Radarr, Sonarr, qBittorrentVPN, RomM, and Paperless | Excluded from Rotom Restic because `/mnt` is excluded; depends on NAS-side snapshots/restore | **Verified live**, mounted read/write; automount active |
| `/mnt/nas-libraries/{games,movies,shows}` | Root-level authoritative game, movie, and TV libraries | Jellyfin reads all three; RomM reads games except for its nested writable `games/roms` browser-upload destination; Radarr/Sonarr manage movies/shows through the broader Libraries mount | Same NAS snapshot protection as the Libraries export | **Verified live** after JAR-99; RomM upload exception verified 2026-10-20 |
| `/mnt/nas-libraries/torrents` | Download and seeding area | qBittorrentVPN writes; Radarr and Sonarr receive read-only binds in the observed container metadata | Same NAS snapshot protection as the Libraries export | **Verified live** |
| `/mnt/nas-libraries/documents/paperless` | Authoritative Paperless media | Paperless application | NAS-side protection is required; Paperless database/config remain VM-local and must be restored consistently with media | **Verified live** after JAR-99 |
| `/mnt/nas-cloud` | NFSv3 Cloud export; Seafile library payload in `seafile-data` | Seafile guarded startup | December 8 Cloud snapshot and a hash-matched small-file restore verified; full Seafile payload and VM-local MariaDB consistency remain separate, as in runbook 05 | **Documented current** since 2026-11-08; dated snapshot evidence 2026-12-08 |
| `/mnt/nas-libraries/audiobooks` | Authoritative audiobook payload | Audiobookshelf | Outside guest Restic; December 8 Libraries snapshot includes the directory, but no audiobook file restore or playback was tested | **Documented current** since 2026-12-07; dated directory evidence 2026-12-08 |
| `/mnt/nas-rotom-restic-backup` | NFSv3 export `Rotom_Restic_Backup/.data` | Rotom Restic worker | Contains the repository that protects selected VM-local data; the repository is not itself backed up by that same job | **Verified live**, mounted read/write; automount active |
| `/mnt/nas-rotom-restic-backup/rotom-restic-backup` | Rotom's current Restic repository | `rotom-restic-backup.service` and restore workflows | Retention is 7 daily, 4 weekly, and 12 monthly for automatic snapshots | **Documented current**; parent mount and timer **verified live**, repository contents not enumerated in this review |
| `/mnt/nas-pve-restic-backup` | PVE-side NFS location for `PVE_Restic_Backup/.data` and repository `pve-restic-backup` | PVE Restic worker | Protects selected PVE host configuration/recovery material | **Owner-confirmed** working; current job result verified through status API; exact PVE mount not observed |
| `/mnt/pve/nas-rotom-vm-backup` | Proxmox storage backed by `Rotom_VM_Backup/.data` | Proxmox job `rotom-vm-daily` and manual VZDump worker | Holds whole-VM backup archives for VMID `100` | **Owner-confirmed** working; current job result verified through status API; exact PVE mount not observed |

### Retired or historical `nas-*` paths

These guest paths are documented as absent and retired. Their absence on Rotom does **not** prove that similarly named NAS exports or data were deleted.

| Retired guest path | Former association | Current meaning |
|---|---|---|
| `/mnt/nas-media` | Former Media domain | **Retired**; do not recreate from history |
| `/mnt/nas-library` | Former singular Library domain | **Retired**; replaced by the Libraries contract |
| `/mnt/nas-downloaders` | Former downloader storage | **Retired** |
| `/mnt/nas-documents` | Former Documents storage | **Retired** |
| `/mnt/nas-filesync` | Former Filesync storage | **Retired** |
| `/mnt/nas-web` | Former Web domain | **Retired** |
| `/mnt/nas-gameserver` | Former singular Gameserver domain | **Retired**; do not recreate |
| `/mnt/nas-smarthome` | Former Smarthome domain | **Retired**; do not recreate |
| `/mnt/nas-game-servers` | Former Game Servers service boundary | **Retired** on 2026-10-20 after Jared-reported NAS drive deletion; Palworld state remains VM-local |
| `/mnt/nas-smart-home` | Former Smart Home service boundary | **Retired** on 2026-10-20 after Jared-reported NAS drive deletion; application state remains VM-local |
| `/mnt/nas-hosted-websites` | Former Hosted Websites service boundary | **Retired** on 2026-10-20 after Jared-reported NAS drive deletion; website content remains VM-local |
| `/mnt/nas-customapps` | Former Customapps storage | **Retired** |
| `/mnt/nas-apps` | Former application storage | **Retired** |
| `/mnt/nas-auth` | Former authentication-related storage | **Retired** |
| `/mnt/nas-shared-drive` | Former Shared Drive guest mount | **Retired**; a historical raw image is documented below this old NAS namespace, but the guest cannot currently reach it by this path |
| `/mnt/nas-shared-drive/rotom-bare-metal/jar-25-2026-09-25/rotom-nvme-live-pre-proxmox-2026-09-25.img` | Pre-virtualization raw NVMe image | **Historical recovery evidence**; best-effort crash-consistent, not a normal current restore source, and an actual bare-metal restore has not been rehearsed |

## Service and storage relationships

This view separates the protection paths. For application groups and their storage dependencies, see the [system diagram](Rotom-Architecture-Diagram.md#1-systems-and-services) and the storage table above.

The shared [architecture diagram](Rotom-Architecture-Diagram.md#3-data-and-protection) shows these relationships.

In plain language: most application databases and configuration live on the VM under `/srv/rotom`, while large or authoritative Libraries payload lives on the NAS. Rotom Restic protects selected VM-local paths but deliberately excludes `/mnt`. Whole-VM backup protects the VM disk, not external NAS data. NAS snapshots are therefore essential for Libraries and Paperless media, and their recovery points must be paired thoughtfully with the corresponding VM-local databases and configuration.

The former empty service-boundary mounts were retired on 2026-10-20 and are not current data dependencies for Palworld, Smart Home, or hosted websites. A VM archive does not contain externally mounted NAS payload.

## Data protection

Rotom uses complementary protection layers rather than one universal backup:

1. **Rotom Restic Backup** protects selected guest-local data from `/etc`, `/home`, `/root`, `/opt`, `/srv`, `/usr/local`, Docker named-volume data, and staged system information, subject to the installed include/exclude rules. It writes to the NAS repository under `/mnt/nas-rotom-restic-backup`. `/mnt` itself is excluded.
2. **Rotom VM Backup** is a Proxmox VZDump archive of VMID `100`. It protects the VM as a whole at the disk level, but not authoritative data mounted from the NAS.
3. **PVE Restic Backup** protects selected Proxmox host configuration and recovery material. It is not a full PVE disk image and does not replace the VM archive.
4. **NAS snapshots and isolated restore** protect Libraries content, torrents, game-library content, Paperless media, and Seafile Cloud payload that guest Restic and VM Backup do not contain. December 8 Cloud and Libraries recovery points were identified, the audiobook directory was present, and one small Cloud file was recovered with a matching hash. Full payload and application/database consistency remain unverified; runbook 05 owns the evidence and limits.
5. **Historical recovery artifacts**, including the raw pre-virtualization NVMe image, provide dated evidence and last-resort extraction options. They are not the preferred current recovery path.

The live Rotom timers for Restic backup, qBittorrent NAS guarding, and weekly maintenance were enabled and active on 2026-10-17. The Rotom Restic service ran from 03:05 to 03:06 PDT that morning and reported `Result=success` with exit status `0`, but this review did not enumerate repository snapshots or perform a restore. RS records owner-confirmed full-data-read and restore exercises without the detailed transcripts.

All primary backup destinations and NAS snapshots are at the same physical site, with substantial shared infrastructure and hardware failure domains. **No off-site backup layer is currently documented.** A green scheduled-job result proves much less than a verified, isolated restore, so recovery should always select and validate a specific recovery point before changing production data.

## Historical documentation-to-live comparison

The 2026-10-17 major topology matched then-current RS:

- 23 running containers;
- 18 active Compose definitions;
- 18 Docker networks after removal of the retired `rotom-docs_default` network on 2026-10-18;
- two fresh Arcane-related named volumes;
- five configured Rotom NFSv3 automount contracts;
- the documented host/loopback listener model; and
- all 17 current legacy proxy hostnames returned their expected class of local HTTPS response.

Three NAS mounts were in the normal `active/waiting` automount state and had not been activated by this review. Libraries and Rotom Restic storage were actively mounted read/write. This is not a conflict with the five configured mount contracts.

On 2026-10-20, JAR-99 verified the new Libraries layout and all affected service endpoints through a normal reboot. That same task observed only 21 running containers before maintenance; both Palworld containers were already absent, so the earlier 23-container statement remains dated evidence rather than current runtime proof.

### Remaining verification limits

- **Arcane control boundary:** Arcane has zero Projects and cannot directly edit host Compose files through its Projects UI, but its Docker socket remains root-equivalent. Its current internal volumes and any unreferenced images still require separate exact-object review before deletion.
- **Recovery detail:** a fresh Rotom Restic isolated restore and database-layer check passed for snapshot `7be18512` on 2026-12-08; [runbook 05](../runbook/05-Backup-and-Restore.md#6-recovery-critical-historical-evidence) owns the exact evidence and limits. Current detailed VMA/disposable-restore and NAS isolated-restore transcripts were not supplied to RS. An incident must verify a specific available recovery point.
- **Palworld runtime:** the 2026-10-20 running set omitted both containers; later runbook evidence records them as supported but stopped. Confirm current desired state before any lifecycle action.

Router/WAN, PVE, NAS control-plane, and NAS snapshot operation are not active discrepancies: Jared confirmed they work and asked that no further authenticated inspection be performed. Their exact control-plane exports remain intentionally outside this review.

No active-but-undocumented container, legacy proxy hostname, or Rotom `nas-*` fstab contract was found in this review. Deleted legacy proxy rows, the stopped rollback container, PVE-only storage, and retired guest paths are included above rather than silently omitted.

## Further reading

- [Server Inventory: task router and current system summary](../runbook/01-Rotom-Server-Inventory.md)
- [Docker Services: container inventory, Compose contracts, and service recovery](../runbook/02-Docker-Services.md)
- [Network and Domains: addresses, listeners, DNS, TLS, Caddy routes, and access diagnosis](../runbook/03-Network-and-Domains.md)
- [NAS and Storage: NFS contracts, automount behavior, dependencies, and mount recovery](../runbook/04-NAS-and-Storage.md)
- [Backup and Restore: backup scope, retention, assurance, limitations, and ordinary restores](../runbook/05-Backup-and-Restore.md)
- [Maintenance and Automation: timers, helpers, status services, and routine operations](../runbook/06-Maintenance-and-Automation.md)
- [Users and Permissions: service identities, numeric ownership, ACLs, and administrative access](../runbook/07-Users-and-Permissions.md)
- [Rotom Directory Tree: current topology and recovery-critical paths](../runbook/08-Rotom-Directory-Tree.txt)
- [PVE and Rotom Total-Loss Recovery: replacement-hardware orchestration](../guide/PVE-and-Rotom-Total-Loss-Recovery.md)

For any change or incident, begin with the relevant numbered RS document, inspect live state, and stop if the live system differs materially from the recorded contract. Never copy credentials, tokens, private keys, cookies, certificate private material, or Restic passwords into troubleshooting notes.
