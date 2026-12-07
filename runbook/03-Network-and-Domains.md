# 03 - Rotom Network and Domains

**Documentation set:** Rotom Support
**Document role:** Canonical source for Rotom LAN, DNS, Docker networking, ports, Cloudflare, Caddy, and domain routing
**Hosts:** PVE hypervisor `pve` plus Debian VM `rotom`  
**Baseline verified:** Mixed evidence dates; see section-level evidence notes  
**Documentation updated:** 2026-12-07 — Record Caddy cutover and NPM retirement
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

The diagnostic path is read-only. Restarting a container belongs to document 02. Proxy-record, certificate, DNS, firewall, router, or PVE changes are outside this procedure. Stop before exposing a credential or making a shared Caddy change merely to test a theory.

### Canonical inputs and read-only preflight

Use the current route, listener, address, DNS, and certificate tables in this document plus the application definition in document 02. Confirm the expected hostname, direct host/loopback listener, Caddy route, any explicitly private exception, and whether public reachability is intended.

**Read-only**

```bash
sudo ss -lntup
getent ahostsv4 rotom.casa
curl -sS -H 'Host: rotom.casa' -o /dev/null -w '%{http_code}\n' --max-time 10 http://127.0.0.1:3001/
curl -k -sS -o /dev/null -w '%{http_code}\n' --resolve rotom.casa:443:127.0.0.1 https://rotom.casa/
sudo docker logs --since 10m caddy
```

Replace the example hostname and documented direct endpoint only with values from the current reference. `-k` tests routing/SNI, not certificate trust.

### Stop conditions

Stop if the direct endpoint also fails; the expected listener or route is not documented; desired public exposure is unclear; retained NPM data, active Caddy certificate state, DNS, or router state conflicts materially with this document; a credential would be displayed; or the next action would affect other proxy hosts.

### Procedure and expected result

1. Verify the application/container and direct listener in document 02. If they fail, recover there and return.
2. Probe local-SNI HTTPS through `127.0.0.1`. A success isolates Caddy routing from DNS/WAN behavior.
3. Resolve the hostname through the client/LAN resolver and compare the answer with this document. Do not edit DNS during diagnosis.
4. Probe the intended LAN or public URL from the appropriate vantage point. A local-SNI success with external failure points to DNS, hairpin/WAN forwarding, access-list, or upstream reachability rather than the application.
5. Inspect only the relevant Caddy logs and current CaddyUI route/configuration. Prepare a separately reviewed smallest correction if recorded and generated state differ.

### Verification, recovery, and troubleshooting

Success is an expected direct response, expected local-SNI response, correct resolution for the tested vantage point, and expected LAN/public response where that access is intended. If a diagnostic probe changes nothing, no rollback is needed. If a separately authorized correction fails, preserve the prior record/configuration and stop rather than broadening exposure or restarting all proxy services.

- Direct fails: return to document 02.
- Listener absent: compare rendered Compose and container publications in document 02.
- Direct works, local-SNI fails: inspect the exact Caddy route and shared Caddy health.
- Local-SNI works, LAN/public fails: inspect resolver answer, routing/hairpin, WAN forwarding, and certificate trust as distinct layers.
- TLS route works only with `-k`: investigate trust/name/chain/expiry; do not call routing success certificate verification.

Retain the time, vantage point, hostname, resolved address, direct/local-SNI/external status codes, relevant listener and proxy-host identity, and sanitized error. Revalidate after any address, listener, route, domain, DNS, proxy, certificate, firewall, or access-policy change.

## 1. Current Network and Exposure Summary

**Evidence date:** 2026-10-17 unless stated otherwise.

Rotom is a DHCP client with a UniFi reservation at `192.168.1.69`. PVE is `192.168.1.68`, and the UniFi NAS is `192.168.1.70`, all on the trusted `192.168.1.0/24` LAN.

PVE firewalling is disabled and Rotom has no UFW installation. Jared accepted the documented direct-LAN listener posture as intentional. This does not authorize new listeners, WAN forwarding, DNS records, proxy routes, or firewall changes.

## 2. Current Access Paths

Caddy is host-networked and owns the guest's HTTP/HTTPS reverse-proxy listeners on ports 80 and 443. CaddyUI provides local administration and writes routes to Caddy. The current route table is live state after the 2026-12-07 migration.

### Public-by-default wildcard route policy

Jared's standing policy is that every configured `*.rotom.casa` reverse-proxy route is reachable from the public internet over HTTPS by default, including future routes, unless Jared explicitly identifies that hostname as private. This policy authorizes public exposure of configured routes without separate exposure approval each time. It does not make an unconfigured hostname serve an application, remove application authentication, or create a listener or route by itself. Record and implement an explicitly private exception on that hostname.

`caddy.rotom.casa` serves the public CaddyUI sign-in page. CaddyUI requires a password; global TOTP enforcement is off, and users may still enable TOTP for their own accounts. Caddy's administration API remains bound to `127.0.0.1:2019`, and CaddyUI's own listener remains bound to `127.0.0.1:19081`. Neither admin listener is public.

| Name | Upstream | Notes |
|---|---|---|
| `home-assistant.rotom.casa` | `127.0.0.1:8123` | Home Assistant; HTTPS `200` verified |
| `command-center.rotom.casa` | `127.0.0.1:8790` | Application login; exploit blocking retained; `/api/events` remains unbuffered for SSE |
| `audiobookshelf.rotom.casa` | `127.0.0.1:13378` | Application login, WebSockets and streaming timeouts retained |
| `qbittorrent.rotom.casa` | `127.0.0.1:8080` | Loopback proxy listener; HTTPS `200` verified |
| `homebridge.rotom.casa` | `127.0.0.1:8581` | HTTPS `200` verified |
| `paperless.rotom.casa` | `127.0.0.1:8000` | Application sign-in redirect verified |
| `jellyfin.rotom.casa` | `127.0.0.1:8096` | Application sign-in redirect verified |
| `prowlarr.rotom.casa` | `127.0.0.1:9696` | Application sign-in redirect verified |
| `support.rotom.casa` | `127.0.0.1:8082` | Public Rotom Support portal; upstream remains loopback-only |
| `alohamillworks.com` | `127.0.0.1:7778` | Active site; HTTPS `200` verified |
| `arcane.rotom.casa` | `127.0.0.1:3552` | Arcane's canonical URL; HTTPS `200` verified |
| `radarr.rotom.casa` | `127.0.0.1:7878` | Application sign-in redirect verified |
| `sonarr.rotom.casa` | `127.0.0.1:8989` | Application sign-in redirect verified |
| `nginx.rotom.casa` | Redirect to `https://caddy.rotom.casa` | Compatibility redirect retained; no NPM listener |
| `cloud.rotom.casa` | `127.0.0.1:8800` | Seafile; WebSockets and long transfer timeouts retained |
| `files.rotom.casa` | `127.0.0.1:8010` | Sambee; application authentication and WebSockets retained |
| `seerr.rotom.casa` | `127.0.0.1:5055` | Application sign-in redirect verified |
| `caddy.rotom.casa` | `127.0.0.1:19081` | Public CaddyUI password login; optional per-user TOTP; admin APIs remain loopback-only |
| `romm.rotom.casa` | `127.0.0.1:8081` | NAS game-library path remains read-only except the configured X-Accel file delivery path |
| `pve.rotom.casa` | HTTPS `192.168.1.68:8006` | Public PVE UI; upstream certificate verification is skipped as before |
| `rotom.casa` | Homepage on `192.168.1.69:3001` | Homepage requires `Host: rotom.casa`; HTTPS `200` verified |

The former disabled `jaredwines.com` NPM record was not migrated to an active Caddy route. Its upstream remains stopped and its NPM state is preserved in the retained NPM appdata. Glances continues to use private Docker service DNS.

The active Caddy wildcard certificate is Let's Encrypt `*.rotom.casa`, issued through Cloudflare DNS-01 and observed valid through 2027-03-07. The apex and `alohamillworks.com` use separate direct Caddy certificates. Caddy manages renewal. The route probes ran from Rotom using the public hostnames and public DNS answer; they were not an independent off-network probe. The former NPM certificate files remain in NPM appdata on disk but are no longer mounted by Caddy or used for renewal.

After cutover, trusted HTTPS checks passed for all 21 routes. Expected GET statuses included `200` for application pages, `302/303/307` for application or CaddyUI redirects, and `308` for `nginx.rotom.casa`; all 21 HTTP probes returned `308`. These probes establish TLS, routing, and expected unauthenticated response behavior, not authenticated browser workflows, WebSocket sessions, uploads, or application workflows.

Before Master Interview retirement on 2026-12-07, external US HTTPS `HEAD` probes reached all 18 then-active `*.rotom.casa` proxy routes and the apex with trusted TLS. This is historical NPM-era evidence. Some applications returned `401`, `405`, or `501` to `HEAD` as their application-level response. These checks establish route reachability, not authenticated browser workflows.

`docs.rotom.casa` is retired by Jared's 2026-12-07 decision. NPM host `22` is deleted, has no generated proxy file, and an external HTTPS probe failed before serving a page. Wildcard DNS still resolves the name. The shared NPM default host redirects plain HTTP for `docs.rotom.casa` to `https://rotom.casa`, exactly as it does for any other unknown wildcard name; this is not a Docs-specific route.

`interview.rotom.casa` was retired on 2026-12-07. NPM host `32` is marked deleted and its generated and disabled host files and dedicated logs are absent. Its loopback listener and Homepage entry are gone. Local-SNI HTTPS fails before serving a page; the shared wildcard DNS and certificate remain for other names. Do not recreate this route from historical NPM or RC records.

`jaredwines.com` remains supported as a loopback-only publication, but has no active Caddy route and its upstream container remains stopped as recorded in documents 01 and 02. Glances no longer has a host listener; Homepage reaches it through private Docker service DNS.

### NPM-to-Caddy migration and NPM retirement

**Status: Implemented and verified on 2026-12-07.** The reviewed Caddy stack and CaddyUI configuration are in Rotom Compose commit `0590e55`; NPM Compose retirement is in commit `d1cc691`. Twenty active NPM routes (18 wildcard subdomains, the apex, and Aloha Millworks) were recreated in CaddyUI, and the CaddyUI route was added. The disabled `jaredwines.com` record was not activated.

Caddy and CaddyUI now own ports 80/443. All 21 routes returned trusted HTTPS responses and all 21 HTTP requests redirected with `308`. Special behavior for SSE, streaming uploads, RomM file delivery, PVE upstream TLS, and the Nginx-to-Caddy compatibility redirect was retained and live configuration checks passed. The wildcard certificate is Caddy-managed through Cloudflare DNS-01. The NPM container, Compose definition, and Caddy mounts to NPM certificate files are removed; NPM appdata remains on disk pending authorized cleanup.

Rollback requires freeing ports 80/443 by stopping Caddy, restoring the NPM Compose definition from RC commit `0590e55`, then restoring NPM appdata from pre-cutover Restic snapshot `2f3ade86`, and verifying its database/certificate paths and routes. Revalidate the Caddy route set, certificate renewal, CaddyUI sign-in policy, and Restic database staging during maintenance.

### Remove retained NPM appdata

The NPM container, Compose definition, stack directory, and Caddy certificate mounts are retired. The remaining appdata directory holds NPM's old database, logs, and certificate private keys; Caddy does not use it. Pre-cutover Restic snapshot `2f3ade86` contains the NPM database staging and certificate files for recovery.

**Read-only**

```bash
sudo test -d /srv/rotom/appdata/platform/nginx-proxy-manager
sudo du -sh /srv/rotom/appdata/platform/nginx-proxy-manager
sudo docker inspect caddy --format '{{.State.Health.Status}}'
sudo docker inspect caddy --format '{{range .Mounts}}{{.Source}}{{println}}{{end}}' | rg nginx-proxy-manager
```

Confirm the exact directory is the retired NPM appdata, Caddy is healthy, and the final command finds no mount. This permanently removes the live NPM database, logs, old private keys, and rollback copy from the VM; the retained Restic snapshot remains subject to normal backup retention.

**Destructive — explicit approval required**

```bash
sudo rm -r -- /srv/rotom/appdata/platform/nginx-proxy-manager
sudo test ! -e /srv/rotom/appdata/platform/nginx-proxy-manager && echo 'NPM appdata removed'
```

## 3. Current Listener and Docker-Network Model

Supported host or loopback publications include Homepage `3001`, Arcane `3552`, Command Center `127.0.0.1:8790`, Seafile `127.0.0.1:8800`, Sambee `127.0.0.1:8010`, Seerr `127.0.0.1:5055`, Audiobookshelf `127.0.0.1:13378`, Rotom Support `127.0.0.1:8082`, qBittorrent `127.0.0.1:8080` plus trusted-LAN `192.168.1.69:8080`, Jared Wines `127.0.0.1:7777`, Aloha `7778`, Jellyfin `8096`, Home Assistant `8123`, Radarr `7878`, Sonarr `8989`, Prowlarr `9696`, Caddy `80/443`, CaddyUI `127.0.0.1:19081`, Caddy admin API `127.0.0.1:2019`, and the read-only Rotom backup-status API `8787`.

Command Center's upstream has no non-loopback host publication. Its public Caddy route has no IP access list. Former NPM access lists `1` (Rotom Docs trusted LAN) and `2` (Command Center trusted access) were retired on 2026-12-07 after confirming no active host or custom-location references. Homepage resolves the hostname to `192.168.1.69` through `extra_hosts`. The application password file remains mounted read-only. Verify its login before relying on the route for privileged actions.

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

Cloudflare DDNS remains an outbound-only Platform service. Its protected token value is not documented. On 2026-10-17, repeated container DNS failures were traced to Docker's embedded resolver having no usable external nameserver. Explicit container DNS `192.168.1.1` was added to its Compose definition and only that container was recreated. On 2026-10-20, Prowlarr suffered the same post-boot resolver failure; its Compose definition now also explicitly uses `192.168.1.1`. Both generated resolver files name Docker's embedded resolver with that router address as the external server. Caddy is the TLS termination and reverse-proxy authority for Rotom application routes. NPM is retired; its database and certificate files are retained for rollback.

Cloudflare API and DNS checks on 2026-10-17 verified an unproxied apex A record for `rotom.casa` pointing to the current public address and an unproxied wildcard CNAME `*.rotom.casa` pointing to the apex. The LAN resolver overrides only the apex to `192.168.1.69`; wildcard names follow the public CNAME unless another local record exists. Jared confirmed the router WAN/VLAN path works and waived further authenticated inspection; exact control-plane settings were not exported into this review.

`command-center.rotom.casa` relies on the existing wildcard DNS path and has no dedicated Cloudflare record. Its wildcard certificate passed local and external TLS verification on 2026-12-07. An external US `HEAD` probe returned `200` after its NPM access list was removed. The NPM row and regenerated host file have no IP restriction; the application still reported `authenticated: false` for an unauthenticated session.

Local and public DNS can legitimately differ. Diagnose the local resolver result, public authoritative result, Caddy route, certificate, and upstream independently. A wildcard DNS answer does not prove that an application or proxy route exists.

Assigning a Docker application to a Rotom service domain or adding its Homepage entry does not itself create a listener or proxy route. Once configured, every `*.rotom.casa` route is public by default under Jared's standing policy unless he explicitly identifies that hostname as private. Implement the listener, route, and any private exception under this document. New DNS records, certificate changes, firewall changes, and other exposure outside this wildcard-route policy still require separate review and authorization.

Home Assistant and Homebridge explicitly use router DNS `192.168.1.1` in their Compose definitions. On 2026-10-16 their previous container resolver files had no nameserver even though the host resolver worked. For outbound DNS failures, compare the host and affected container resolver files and resolution results before changing shared DNS. After the PVE reboot, both containers retained the configured DNS and Home Assistant resolved the Sensibo hostname; the integration's full operation was not independently verified.

Caddy currently serves the trusted Let's Encrypt wildcard certificate for `*.rotom.casa` through 2027-03-07, acquired using the protected Cloudflare DNS-01 profile. Caddy manages renewal. The old NPM certificate files remain in unused appdata pending cleanup; they are not renewed by NPM or mounted by Caddy.

## 6. Administrative and Monitoring Access

- Rotom SSH listens on the trusted LAN and is administered by authorized human accounts.
- PVE UI is reachable directly on the LAN and through its public Caddy route.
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
- Preserve the Caddy Compose stack and appdata. Retain NPM database and certificate files for rollback until the rollback window closes; do not treat the stopped NPM service as current.
- Preserve loopback-only upstream exposure for Jared Wines and Rotom Support. The canonical `support.rotom.casa` and `pve.rotom.casa` Caddy routes are public; keep the retired `docs.rotom.casa` route absent. Preserve qBittorrent's dual listener: loopback `127.0.0.1:8080` for Caddy and trusted-LAN `192.168.1.69:8080` for Sonarr/Radarr.
- Preserve the five exact guest NFS sources from document 04.
- Preserve Command Center's loopback-only listener, public Caddy route, application login, exploit blocking, and unbuffered `/api/events` location. The former NPM config's newline issue is historical evidence only; diagnose the current CaddyUI source and live Caddy JSON configuration.
- Preserve Sambee's loopback-only listener, Caddy route, wildcard certificate, forced HTTPS, and WebSocket support. Its personal-drive isolation is enforced by Sambee authentication and connection ownership, not a host SMB mount.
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
