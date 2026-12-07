# 03 - Rotom Network and Domains

**Documentation set:** Rotom Support
**Document role:** Canonical source for Rotom LAN, DNS, Docker networking, ports, Cloudflare, NPM, and domain routing
**Hosts:** PVE hypervisor `pve` plus Debian VM `rotom`  
**Baseline verified:** Mixed evidence dates; see section-level evidence notes  
**Documentation updated:** 2026-12-07 — Add Audiobookshelf public route
**Related canonical sources:** `01-Rotom-Server-Inventory.md`, `02-Docker-Services.md`, `04-NAS-and-Storage.md`  
**Index:** [01-Rotom-Server-Inventory.md](01-Rotom-Server-Inventory.md)  
**Change history and update rules:** [00-Rotom-Change-Log.md](00-Rotom-Change-Log.md)

Record substantive changes to this document in the change log as part of the same task, following its maintenance guide.

## Navigation and Authority

- Start with **1. Current Network and Exposure Summary**, **2. Current Access Paths**, and **3. Current Listener and Docker-Network Model**.
- Treat retired network contracts and pre-migration evidence as reconstruction context, not current firewall, DNS, listener, or routing instructions.
- Use **8. Reconstruction-Critical Information** only after comparing it with the current sections and read-only live state.
- Review **Known Gaps / Needs Verification** before treating router, exposure, certificate, or application-path behavior as settled.
- This file owns network and routing facts; storage ownership, service deployment, backup, and account privileges remain canonical in documents 02 and 04–07.

## Start by Task or Symptom

- Application or container itself unavailable: start in [document 02](02-Docker-Services.md#diagnose-and-recover-a-container-or-docker-backed-website).
- New Docker application placement or Homepage registration: start in [document 02](02-Docker-Services.md#register-a-new-docker-application-and-homepage-entry). Neither action authorizes a network path.
- Direct application works, but proxy, listener, DNS, TLS, routing, or public access fails: use the procedure below.
- NAS route or NFS path failure: use [document 04](04-NAS-and-Storage.md#diagnose-and-recover-a-configured-nas-mount).

## Diagnose a Proxy, Listener, DNS, TLS, Routing, or External-Access Failure

### Outcome, entry conditions, and exclusions

Locate the first failing layer without changing DNS, certificates, firewall, proxy records, WAN forwarding, or application data. Use this when a supported direct application endpoint is known or can be established from current reference. Exclude new domains, new exposure, certificate issuance, router changes, and PVE changes; those require separate scope and authorization.

### Risk and authorization

The diagnostic path is read-only. Restarting a container belongs to document 02. Proxy-record, certificate, DNS, firewall, router, or PVE changes are outside this procedure. Stop before exposing a credential or making a shared NPM change merely to test a theory.

### Canonical inputs and read-only preflight

Use the current route, listener, address, DNS, and certificate tables in this document plus the application definition in document 02. Confirm the expected hostname, direct host/loopback listener, NPM route, access-list expectation, and whether public reachability is intended.

**Read-only**

```bash
sudo ss -lntup
getent ahostsv4 rotom.casa
curl -sS -H 'Host: rotom.casa' -o /dev/null -w '%{http_code}\n' --max-time 10 http://127.0.0.1:3001/
curl -k -sS -o /dev/null -w '%{http_code}\n' --resolve rotom.casa:443:127.0.0.1 https://rotom.casa/
sudo docker logs --since 10m nginx-proxy-manager
```

Replace the example hostname and documented direct endpoint only with values from the current reference. `-k` tests routing/SNI, not certificate trust.

### Stop conditions

Stop if the direct endpoint also fails; the expected listener or route is not documented; desired public exposure is unclear; NPM data, certificate state, DNS, or router state conflicts materially with this document; a credential would be displayed; or the next action would affect other proxy hosts.

### Procedure and expected result

1. Verify the application/container and direct listener in document 02. If they fail, recover there and return.
2. Probe local-SNI HTTPS through `127.0.0.1`. A success isolates NPM routing from DNS/WAN behavior.
3. Resolve the hostname through the client/LAN resolver and compare the answer with this document. Do not edit DNS during diagnosis.
4. Probe the intended LAN or public URL from the appropriate vantage point. A local-SNI success with external failure points to DNS, hairpin/WAN forwarding, access-list, or upstream reachability rather than the application.
5. Inspect only the relevant NPM logs and current proxy-host record/configuration. Prepare a separately reviewed smallest correction if recorded and generated state differ.

### Verification, recovery, and troubleshooting

Success is an expected direct response, expected local-SNI response, correct resolution for the tested vantage point, and expected LAN/public response where that access is intended. If a diagnostic probe changes nothing, no rollback is needed. If a separately authorized correction fails, preserve the prior record/configuration and stop rather than broadening exposure or restarting all proxy services.

- Direct fails: return to document 02.
- Listener absent: compare rendered Compose and container publications in document 02.
- Direct works, local-SNI fails: inspect the exact NPM host and shared NPM health.
- Local-SNI works, LAN/public fails: inspect resolver answer, access list, routing/hairpin, WAN forwarding, and certificate trust as distinct layers.
- TLS route works only with `-k`: investigate trust/name/chain/expiry; do not call routing success certificate verification.

Retain the time, vantage point, hostname, resolved address, direct/local-SNI/external status codes, relevant listener and proxy-host identity, and sanitized error. Revalidate after any address, listener, route, domain, DNS, proxy, certificate, firewall, or access-policy change.

## 1. Current Network and Exposure Summary

**Evidence date:** 2026-10-17 unless stated otherwise.

Rotom is a DHCP client with a UniFi reservation at `192.168.1.69`. PVE is `192.168.1.68`, and the UniFi NAS is `192.168.1.70`, all on the trusted `192.168.1.0/24` LAN.

PVE firewalling is disabled and Rotom has no UFW installation. Jared accepted the documented direct-LAN listener posture as intentional. This does not authorize new listeners, WAN forwarding, DNS records, proxy routes, or firewall changes.

## 2. Current Access Paths

Nginx Proxy Manager is host-networked and owns the guest's HTTP/HTTPS reverse-proxy listeners. Current important routes are:

| Name | Upstream | Notes |
|---|---|---|
| `rotom.casa` | Homepage on `192.168.1.69:3001` | Homepage requires `Host: rotom.casa`; a bare loopback request returning `400` is expected |
| `support.rotom.casa` | `127.0.0.1:8082` | Public Rotom Support portal; NPM host `27`, wildcard certificate `24`, forced TLS, and no NPM access list. Its upstream remains loopback-only. |
| `arcane.rotom.casa` | `127.0.0.1:3552` | Arcane's canonical URL; local-SNI HTTPS returned `200` after its configuration update. The former `arcane.smart-hub.xyz` application URL is retired. |
| `command-center.rotom.casa` | `127.0.0.1:8790` | Public Command Center route; NPM host `28`, wildcard certificate `24`, forced HTTPS, and no NPM access list. The application uses its password-file login; an unauthenticated session check returned `authenticated: false`. `/api/events` disables response buffering for SSE. |
| `interview.rotom.casa` | `127.0.0.1:8791` | Public Master Interview route; NPM host `32`, wildcard certificate `24`, forced HTTPS, and no access list or IP allowlist. The app, API, résumé, and PDFs are unauthenticated by Jared's 2026-12-04 decision. A host-specific exact-root rule normalizes `Sec-Fetch-Site` for GET/HEAD browser landings; other paths retain the app's cross-site check. Local-SNI HTTPS and redirect passed; Jared confirmed the app loads on cellular with Wi-Fi disabled. |
| `cloud.rotom.casa` | `127.0.0.1:8800` | Seafile CE; NPM host `29`, certificate `24`, forced HTTPS and WebSockets. Public and local-SNI checks return the expected sign-in redirect. |
| `files.rotom.casa` | `127.0.0.1:8010` | Sambee authenticated SMB-drive service; NPM host `30`, wildcard certificate `24`, forced HTTPS, and WebSockets. Application authentication protects personal connections; direct and local-SNI checks returned `200`. |
| `seerr.rotom.casa` | `127.0.0.1:5055` | Seerr media-request service; NPM host `31`, wildcard certificate `24`, and forced HTTPS. It has no NPM access list, matching the Jellyfin/Sonarr policy; Seerr application authentication protects access. Direct and local-SNI HTTPS checks returned `200`. The route is configured for the existing external wildcard/DNS path, but no independent external-vantage probe was captured. |
| `audiobookshelf.rotom.casa` | `127.0.0.1:13378` | Audiobookshelf upload and playback; NPM host `33`, wildcard certificate `24`, forced HTTPS, WebSockets, and streaming uploads. No NPM access list; Audiobookshelf login protects access. Direct, local-SNI HTTPS, and hostname-resolved HTTPS checks, authenticated upload, and ranged audio playback passed on 2026-12-07. No independent external-vantage probe was captured. |
| `pve.rotom.casa` | HTTPS `192.168.1.68:8006` | Public PVE web UI route with forced TLS, WebSockets, wildcard certificate `24`, and no NPM access list |
| `jaredwines.com` | `127.0.0.1:7777` | Supported by NPM proxy host `8`; publication remains loopback-only, but the upstream container was observed stopped on 2026-10-24 |
| `alohamillworks.com` | `127.0.0.1:7778` | Active website; local-SNI and external public probes returned `200` |

Application routes for Paperless, Prowlarr, RomM, Home Assistant, Homebridge, Jellyfin, Radarr, Sonarr, and the other supported services must be diagnosed through the access-path runbook above and their current NPM records. Do not infer route state from a dated database table.

On 2026-12-07, external US HTTPS `HEAD` probes reached all 18 active `*.rotom.casa` proxy routes and the apex with trusted TLS. Command Center returned `403` before its access-list removal and `200` afterward; Support returned `200`. Some applications returned `401`, `405`, or `501` to `HEAD` as their application-level response. Local HTTPS `GET` checks returned expected pages or redirects for all 19 active names after the change. These checks establish route reachability, not authenticated browser workflows.

`docs.rotom.casa` is retired by Jared's 2026-12-07 decision. NPM host `22` is deleted, has no generated proxy file, and an external HTTPS probe failed before serving a page. Wildcard DNS still resolves the name. The shared NPM default host redirects plain HTTP for `docs.rotom.casa` to `https://rotom.casa`, exactly as it does for any other unknown wildcard name; this is not a Docs-specific route.

`jaredwines.com` remains supported through NPM proxy host `8` and its loopback-only publication, but its upstream container was observed stopped as recorded in documents 01 and 02. Glances no longer has a host listener; Homepage reaches it through private Docker service DNS.

## 3. Current Listener and Docker-Network Model

Supported host or loopback publications include Homepage `3001`, Arcane `3552`, Command Center `127.0.0.1:8790`, Master Interview `127.0.0.1:8791`, Seafile `127.0.0.1:8800`, Sambee `127.0.0.1:8010`, Seerr `127.0.0.1:5055`, Audiobookshelf `127.0.0.1:13378`, Rotom Support `127.0.0.1:8082`, qBittorrent `127.0.0.1:8080` plus trusted-LAN `192.168.1.69:8080`, Jared Wines `127.0.0.1:7777`, Aloha `7778`, Jellyfin `8096`, Home Assistant `8123`, Radarr `7878`, Sonarr `8989`, Prowlarr `9696`, NPM `80/81/443`, and the read-only Rotom backup-status API `8787`.

Command Center's upstream has no non-loopback host publication. Its public NPM route has no IP access list. Former NPM access lists `1` (Rotom Docs trusted LAN) and `2` (Command Center trusted access) were retired on 2026-12-07 after confirming no active host or custom-location references. Homepage resolves the hostname to `192.168.1.69` through `extra_hosts`. The application password file remains mounted read-only. Verify its login before relying on the route for privileged actions.

Container ports and current process listeners are time-sensitive; verify them read-only before diagnosis or change.

Active Compose files no longer reference the former shared bridges `rotom-proxy`, `rotom-arr`, or `rotom-monitoring`. Workloads use private Compose networks, host networking, or documented host/loopback listeners. Actual residual Docker network objects were not independently enumerated during the documentation cleanup.

## 4. Current NAS and NFS Connectivity

Rotom's three current guest NFSv3 contracts use systemd automounts to `192.168.1.70`:

- `/mnt/nas-libraries`
- `/mnt/nas-rotom-restic-backup`
- `/mnt/nas-cloud`

The Libraries and backup contracts remained after the 2026-10-20 retirement of the three unused Game Servers, Smart Home, and Hosted Websites contracts; Cloud was added for Seafile on 2026-11-08. An automount declaration is not a readiness guarantee; use document 04 to verify the exact source, mount type, generated units, ownership, and sentinel before recovering a consumer.

PVE has separate backup-only NAS paths for PVE Restic Backup and Rotom VM Backup. It does not mount guest application shares.

## 5. DNS, DDNS, and TLS

Cloudflare DDNS remains an outbound-only Platform service. Its protected token value is not documented. On 2026-10-17, repeated container DNS failures were traced to Docker's embedded resolver having no usable external nameserver. Explicit container DNS `192.168.1.1` was added to its Compose definition and only that container was recreated. On 2026-10-20, Prowlarr suffered the same post-boot resolver failure; its Compose definition now also explicitly uses `192.168.1.1`. Both generated resolver files name Docker's embedded resolver with that router address as the external server. NPM remains the TLS termination and reverse-proxy authority for Rotom application routes.

Cloudflare API and DNS checks on 2026-10-17 verified an unproxied apex A record for `rotom.casa` pointing to the current public address and an unproxied wildcard CNAME `*.rotom.casa` pointing to the apex. The LAN resolver overrides only the apex to `192.168.1.69`; wildcard names follow the public CNAME unless another local record exists. Jared confirmed the router WAN/VLAN path works and waived further authenticated inspection; exact control-plane settings were not exported into this review.

`command-center.rotom.casa` relies on the existing wildcard DNS path and has no dedicated Cloudflare record. Its wildcard certificate passed local and external TLS verification on 2026-12-07. An external US `HEAD` probe returned `200` after its NPM access list was removed. The NPM row and regenerated host file have no IP restriction; the application still reported `authenticated: false` for an unauthenticated session.

Local and public DNS can legitimately differ. Diagnose the local resolver result, public authoritative result, NPM route, certificate, access list, and upstream independently. A wildcard DNS answer does not prove that an application or proxy route exists.

Assigning a Docker application to a Rotom service domain or adding its Homepage entry is not a network decision. It does not authorize a listener, `*.rotom.casa` hostname, NPM proxy host, DNS record, certificate, access-list change, or public access. Review and authorize each required access-path layer separately before making it current.

Home Assistant and Homebridge explicitly use router DNS `192.168.1.1` in their Compose definitions. On 2026-10-16 their previous container resolver files had no nameserver even though the host resolver worked. For outbound DNS failures, compare the host and affected container resolver files and resolution results before changing shared DNS. After the PVE reboot, both containers retained the configured DNS and Home Assistant resolved the Sensibo hostname; the integration's full operation was not independently verified.

NPM certificate-renewal behavior remains current. Jared confirmed a successful renewal event; inspect the currently served certificate and NPM renewal state during certificate incidents rather than relying on the historical certificate dates.

## 6. Administrative and Monitoring Access

- Rotom SSH listens on the trusted LAN and is administered by authorized human accounts.
- PVE UI is reachable directly on the LAN and through its public NPM route.
- PVE CPU-temperature status is exposed read-only at `192.168.1.68:8788`.
- PVE backup schedule status is exposed read-only at `192.168.1.68:8789`.
- Rotom backup status is exposed read-only at `192.168.1.69:8787`.

These status services have no backup-control endpoint.

## 7. Retired Network Contracts

Uptime Kuma route/listener `3002`, Syncthing GUI `8384`, Gamarr `6767`, and browser upload `8090` are retired and had no listeners during the 2026-10-15 audit. `docs.rotom.casa` was retired on 2026-12-07; its deleted NPM host `22` must not be restored as a redirect. Historical NPM rows or wildcard DNS must not be treated as active routes.

The guest mount paths and network dependencies associated with retired Media, Downloader, Documents, Filesync, singular Library, Web, Gameserver, Smarthome, Customapps, Apps, Auth, and Shared Drive contracts are not current.

The pre-virtualization bare-metal interface, routing, UFW, Docker bridge-address, and listener inventories are retained in Git history and the protected change log. They are not instructions for the current VM.

## 8. Reconstruction-Critical Information

- Preserve Rotom reservation `192.168.1.69`, PVE `192.168.1.68`, NAS `192.168.1.70`, and the currently documented MAC/VM identity contracts.
- Preserve NPM state, certificates, access lists, and host-networking role.
- Preserve loopback-only upstream exposure for Jared Wines and Rotom Support. The canonical `support.rotom.casa` and `pve.rotom.casa` NPM routes are public with no access list; keep the retired `docs.rotom.casa` route absent. Preserve qBittorrent's dual listener: loopback `127.0.0.1:8080` for NPM and trusted-LAN `192.168.1.69:8080` for Sonarr/Radarr.
- Preserve the five exact guest NFS sources from document 04.
- Preserve Command Center's loopback-only listener, public NPM host `28`, wildcard certificate `24`, application login, and unbuffered `/api/events` location. Its saved advanced configuration must contain real line breaks so NPM can regenerate a valid host file; literal `\n` sequences caused a failed regeneration on 2026-12-07.
- Preserve Sambee's loopback-only listener, NPM host `30`, wildcard certificate `24`, forced HTTPS, and WebSocket support. Its personal-drive isolation is enforced by Sambee authentication and connection ownership, not a host SMB mount.
- Keep secret values out of diagnostic output and documentation.
- Reconcile public DNS, LAN DNS, TLS, proxy configuration, listeners, and application state before changing any layer.

## 9. Known Gaps / Needs Verification

- Residual Docker network objects require privileged Docker inspection before any object cleanup.
- Retained historical NPM database rows require owner intent plus generated-config and route checks before removal.
- External `HEAD` and local `GET` checks do not prove interactive login or full application function from a cellular browser; those flows remain unverified.
- Continue normal PVE NIC/iGPU monitoring; existing evidence does not prove a single cause for historical resets.

## 10. Related Documentation

- [02 — Docker Services](02-Docker-Services.md)
- [04 — NAS and Storage](04-NAS-and-Storage.md)
- [06 — Maintenance and Automation](06-Maintenance-and-Automation.md)
- [07 — Users and Permissions](07-Users-and-Permissions.md)

## Maintenance and Revalidation Triggers

Follow the canonical [Runbook-First Maintenance Standard](00-Rotom-Change-Log.md#runbook-first-maintenance-standard). Revalidate after a host address, reservation, listener, published port, proxy route, access list, certificate, DNS record, Docker network, firewall posture, NFS source, or monitoring endpoint changes.
