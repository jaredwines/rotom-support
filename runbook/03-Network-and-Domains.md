# 03 - Rotom Network and Domains

<a id="9-known-gaps--needs-verification"></a>

**Documentation set:** Rotom Support
**Document role:** Canonical source for Rotom LAN, DNS, Docker networking, ports, Cloudflare, Caddy, and domain routing
**Hosts:** PVE hypervisor `pve` plus Debian VM `rotom`  
**Baseline verified:** Mixed evidence dates; see section-level evidence notes  
**Documentation updated:** 2026-12-29 — Record Semaphore's loopback listener and pending public route
**Related canonical sources:** `01-Rotom-Server-Inventory.md`, `02-Docker-Services.md`, `04-NAS-and-Storage.md`  
**Index:** [01-Rotom-Server-Inventory.md](01-Rotom-Server-Inventory.md)  
**Maintenance rules:** [00 — RS maintenance contract](00-Rotom-Change-Log.md#current-documentation-maintenance-rules)

**Protected dated history:** [09 — RS change history](09-RS-Change-History.md#change-history)

## Navigation and Authority

- Start with **Current Network and Exposure Summary**, **Current Access Paths**, and **Current Listener and Docker-Network Model**.
- Treat retired network contracts and pre-migration evidence as reconstruction context, not current firewall, DNS, listener, or routing instructions.
- Use **Reconstruction-Critical Information** only after comparing it with the current sections and read-only live state.
- Review **Known Gaps / Needs Verification** before treating router, exposure, certificate, or application-path behavior as settled.
- This file owns network and routing facts; storage ownership, service deployment, backup, and account privileges remain canonical in documents 02 and 04–07.

## Start by Task or Symptom

- Application or container itself unavailable: start in [document 02 task router](02-Docker-Services.md#start-by-task-or-symptom).
- New Docker application placement or Homepage registration: start in [document 02](02-Docker-Services.md#register-a-new-docker-application-and-homepage-entry). Neither action authorizes a network path.
- Direct application works, but proxy, listener, DNS, TLS, routing, or public access fails: use the diagnostic procedure below.
- Add a supported web route: use [Add and verify a web route in CaddyUI](#add-and-verify-a-web-ui-route-in-caddyui).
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
getent ahostsv4 rotom.casa  # Rotom local host resolution; /etc/hosts can override DNS
dig +short @192.168.1.1 rotom.casa A  # direct LAN resolver answer
dig +short @1.1.1.1 rotom.casa A  # public resolver answer; not an off-network reachability test
curl -sS -H 'Host: rotom.casa' -o /dev/null -w '%{http_code}\n' --max-time 10 http://127.0.0.1:3001/
curl -k -sS -o /dev/null -w '%{http_code}\n' --resolve rotom.casa:443:127.0.0.1 https://rotom.casa/
sudo docker logs --since 10m caddy
```

Replace the example hostname and documented direct endpoint only with values from the current reference. `-k` tests routing/SNI, not certificate trust.

### Stop conditions

Stop if the direct endpoint also fails; the expected listener or route is not documented; desired public exposure is unclear; the retained recovery snapshot, active Caddy certificate state, DNS, or router state conflicts materially with this document; a credential would be displayed; or the next action would affect other proxy hosts.

### Procedure and expected result

1. Verify the application/container and direct listener in document 02. If they fail, recover there and return.
2. Probe local-SNI HTTPS through `127.0.0.1`. A success isolates Caddy routing from DNS/WAN behavior.
3. Check the client's resolution at its own vantage point; on Rotom, `getent` may use `/etc/hosts` and is not a LAN DNS test. Query the LAN resolver directly with `dig @192.168.1.1 rotom.casa A` and, when public resolution matters, query an independent public resolver from the relevant vantage point. Compare each answer with the intended address in this document. Do not edit DNS during diagnosis.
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

<a id="add-and-verify-a-web-ui-route-in-caddyui"></a>

## Add and verify a web route in CaddyUI

Use this procedure for an operator-facing web UI reached through `*.rotom.casa` or an existing supported public website on its own domain, after the application is deployed and its direct endpoint is healthy. Background-only applications and internal companion containers do not need a Caddy route. A configured `*.rotom.casa` route is publicly reachable by default under Jared's standing policy unless that exact hostname is explicitly marked private. A separate website domain requires its own explicit public-exposure decision, DNS check, and certificate; the `*.rotom.casa` wildcard certificate does not cover it. The route does not replace application authentication. Follow [document 02](02-Docker-Services.md#update-rotom-compose-configuration) for a reviewed Rotom Compose (RC) change when one is needed. This procedure changes one CaddyUI route only; it does not authorize a new app deployment, DNS record, firewall rule, or router change.

**Before opening CaddyUI:** confirm the chosen hostname, public/private decision, direct upstream scheme, host and port, and any required path, WebSocket, streaming, or application-specific behavior from the service's current definition. For a newly installed authenticated Web UI, complete the [document 07 credential gate](07-Users-and-Permissions.md#provision-a-new-authenticated-web-ui) before enabling this public-by-default route; an intended public website without authentication is exempt. For a separate website domain, verify its public A/AAAA records and intended certificate path; do not assume Rotom's wildcard DNS or certificate applies. Prefer a loopback-published upstream because Caddy and CaddyUI run on the host network. Confirm the upstream responds directly from Rotom. Stop if the service is unhealthy, the upstream or exposure policy is uncertain, or the change would alter another route.

1. Sign in at `https://caddy.rotom.casa`, open **Proxy Hosts**, and choose **Publish service**.
2. Under **Domain names**, enter the exact hostname (for example, `newapp.rotom.casa` or an approved separate website domain). Do not enter a wildcard. Do not add a separate DNS record for a `*.rotom.casa` hostname; the existing wildcard DNS covers it. For a separate domain, preserve its reviewed DNS record; do not enable CaddyUI DNS-record creation unless that specific DNS change is authorized.
3. Under **Scheme**, **Forward Host / IP**, and **Port**, enter the verified direct upstream. For an app published on Rotom loopback, use `http`, `127.0.0.1`, and its documented host port. Choose `https` only when the upstream itself serves HTTPS and its certificate settings are understood.
4. Click **Test upstream** and confirm it reports reachable. Set **Enabled**, **Auto SSL (Let's Encrypt)**, and **Force SSL (HTTPS redirect)**. The existing `*.rotom.casa` wildcard certificate is issued and renewed by Caddy through Cloudflare DNS-01; a separate website domain needs its own Caddy-managed certificate. Do not add or expose DNS credentials here.
5. Keep defaults for other options unless the application requires a documented exception. Configure only its necessary path, upstream TLS, WebSocket, streaming, headers, or timeout behavior. Preserve app authentication. For an explicitly private hostname, use the **IP Allowlist / Blocklist** control to allow only the approved client networks, then record that exception; never assume a new route is private by default.
6. Review the deployment summary and save. Confirm CaddyUI reports successful deployment and the host appears enabled in **Proxy Hosts**. If deployment fails, stop and use the error for diagnosis; do not retry by editing unrelated routes.
7. From Rotom, check the application directly, then verify HTTPS with trusted certificate validation and HTTP-to-HTTPS redirection. Replace the example host and port with the verified values:

   **Read-only**

   ```bash
   curl -sS -o /dev/null -w '%{http_code}\n' --max-time 10 http://127.0.0.1:PORT/
   curl -sS -o /dev/null -w '%{http_code}\n' --max-time 10 --resolve newapp.rotom.casa:443:127.0.0.1 https://newapp.rotom.casa/
   curl -sS -o /dev/null -w '%{http_code} %{redirect_url}\n' --max-time 10 --resolve newapp.rotom.casa:80:127.0.0.1 http://newapp.rotom.casa/
   ```

8. Confirm the HTTPS response is the expected page or login/redirect, HTTP returns `308` to HTTPS, and the certificate is trusted and valid for the hostname. Check the route's App and Port status in CaddyUI. For routes intended to be public, verify reachability from an off-network connection when available; a probe from Rotom does not prove external reachability. Keep the hostname, upstream, exposure decision, expected response, certificate result, and verification vantage point in the service record. Never record credentials.

If a check fails, compare the direct upstream, exact CaddyUI fields, CaddyUI deployment status, and relevant sanitized Caddy logs. Stop before changing DNS, certificates, router forwarding, or another route. Revalidate the procedure when the CaddyUI version, wildcard DNS/certificate setup, upstream listener model, or public-by-default policy changes.

<a id="1-current-network-and-exposure-summary"></a>

## Current Network and Exposure Summary

**Evidence date:** 2026-10-17 unless stated otherwise.

Rotom is a DHCP client with a UniFi reservation at `192.168.1.69`. PVE is `192.168.1.68`, and the UniFi NAS is `192.168.1.70`, all on the trusted `192.168.1.0/24` LAN.

PVE firewalling is disabled and Rotom has no UFW installation. Jared accepted the documented direct-LAN listener posture as intentional. This does not authorize new listeners, WAN forwarding, DNS records, proxy routes, or firewall changes.

<a id="2-current-access-paths"></a>

## Current Access Paths

Caddy is host-networked and owns the guest's HTTP/HTTPS reverse-proxy listeners on ports 80 and 443. CaddyUI provides local administration and writes routes to Caddy. The current route table is live state after the 2026-12-07 migration.

### Public-by-default wildcard route policy

Jared's standing policy is that every configured `*.rotom.casa` reverse-proxy route is reachable from the public internet over HTTPS by default, including future routes, unless Jared explicitly identifies that hostname as private. This policy authorizes public exposure of configured routes without separate exposure approval each time. It does not make an unconfigured hostname serve an application, remove application authentication, or create a listener or route by itself. Record and implement an explicitly private exception on that hostname.

`caddy.rotom.casa` serves the public CaddyUI sign-in page. CaddyUI requires a password; global TOTP enforcement is off, and users may still enable TOTP for their own accounts. Caddy's administration API remains bound to `127.0.0.1:2019`, and CaddyUI's own listener remains bound to `127.0.0.1:19081`. Neither admin listener is public.

Semaphore UI's only host publication is `127.0.0.1:3005`. No route was added for `ansible.rotom.casa`. The requested public route remains pending because the required CaddyUI administrator login could not be verified; do not use a default credential or bypass CaddyUI route management. Under the standing wildcard policy, a route added later will be public unless Jared identifies it as private. The verified Semaphore application login does not replace CaddyUI authentication.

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
| `jaredwines.com` | `127.0.0.1:7777` | Public static site; separate Caddy-managed certificate; trusted HTTPS `200` and HTTP `308` verified on 2026-12-13 |
| `arcane.rotom.casa` | `127.0.0.1:3552` | Arcane's canonical URL; HTTPS `200` verified |
| `radarr.rotom.casa` | `127.0.0.1:7878` | Application sign-in redirect verified |
| `sonarr.rotom.casa` | `127.0.0.1:8989` | Application sign-in redirect verified |
| `cloud.rotom.casa` | `127.0.0.1:8800` | Seafile; WebSockets and long transfer timeouts retained |
| `files.rotom.casa` | `127.0.0.1:8010` | Sambee; application authentication and WebSockets retained |
| `seerr.rotom.casa` | `127.0.0.1:5055` | Application sign-in redirect verified |
| `caddy.rotom.casa` | `127.0.0.1:19081` | Public CaddyUI password login; optional per-user TOTP; admin APIs remain loopback-only |
| `secrets.rotom.casa` | `127.0.0.1:8871` | Public Infisical sign-in route; trusted HTTPS `200` and HTTP `308` verified from Rotom. Three external nodes received HTTPS `200` on 2026-12-08; Jared then showed a signed-in Rotom organization overview over a cellular connection. |
| `romm.rotom.casa` | `127.0.0.1:8081` | RomM file-delivery routing was checked at cutover; writable browser-upload storage is a separate contract in document 02 |
| `pve.rotom.casa` | HTTPS `192.168.1.68:8006` | Public PVE UI; upstream certificate verification is skipped as before |
| `rotom.casa` | Homepage on `192.168.1.69:3001` | Homepage requires `Host: rotom.casa`; HTTPS `200` verified |

Read-only Caddy API inspection on 2026-12-08 found 21 explicit application host matchers, plus a wildcard fallback matcher. The 2026-12-13 Jared Wines addition brought the table to 22 hostnames; the fallback is not another application route. A [Check-Host HTTP probe](https://check-host.net/check-report/5df51603k21b) at 2026-12-08 20:05 PST returned HTTPS `200` for `secrets.rotom.casa` from nodes in India, Poland, and Sweden via public address `68.8.40.225`. This is a point-in-time response check; it did not verify the response body, authenticated sign-in, application workflow, or independent certificate trust.

Later on 2026-12-08, Jared supplied a phone screenshot with cellular `5G` shown and the signed-in Infisical Rotom organization overview at `secrets.rotom.casa`. The overview displayed one project and 17 secrets without revealing values. This supports authenticated off-network access to the organization overview at that time; it does not show a project opened, a particular secret retrieved, independent certificate-chain validation, or future availability.

On 2026-12-13, Jared authorized activating `jaredwines.com`; its new CaddyUI route points to `http://127.0.0.1:7777`. The former disabled legacy proxy record was not migrated and remains only in historical backup data. The active container and route are separate from that retired record. Glances continues to use private Docker service DNS.

The active Caddy wildcard certificate is Let's Encrypt `*.rotom.casa`, issued through Cloudflare DNS-01 and observed valid through 2027-03-07. The apex, `alohamillworks.com`, and `jaredwines.com` use separate Caddy-managed certificates. The `jaredwines.com` certificate was observed with that exact subject and validity through 2027-03-13. Caddy manages renewal. The Caddy cutover route probes ran from Rotom using the public hostnames and public DNS answer; they were not independent off-network probes. The separate 2026-12-08 external Infisical response and authenticated-session evidence is recorded above. The retired proxy certificate files were removed from the live VM with retired proxy appdata; the pre-cutover Restic snapshot retains the documented recovery copy.

<a id="3-current-listener-and-docker-network-model"></a>

## Current Listener and Docker-Network Model

Supported host or loopback publications include Homepage `3001`, Arcane `3552`, Infisical `127.0.0.1:8871`, Command Center `127.0.0.1:8790`, Seafile `127.0.0.1:8800`, Sambee `127.0.0.1:8010`, Seerr `127.0.0.1:5055`, Audiobookshelf `127.0.0.1:13378`, Rotom Support `127.0.0.1:8082`, Semaphore UI `127.0.0.1:3005`, qBittorrent `127.0.0.1:8080` plus trusted-LAN `192.168.1.69:8080`, Jared Wines `127.0.0.1:7777`, Aloha `7778`, Jellyfin `8096`, Home Assistant `8123`, Radarr `7878`, Sonarr `8989`, Prowlarr `9696`, Caddy `80/443`, CaddyUI `127.0.0.1:19081`, Caddy admin API `127.0.0.1:2019`, and the read-only Rotom backup-status API `8787`.

Command Center's upstream has no non-loopback host publication. Its public Caddy route has no IP access list. Two unused access lists were removed on 2026-12-07 after confirming no active route references. Homepage resolves the hostname to `192.168.1.69` through `extra_hosts`. The application password file remains mounted read-only. Verify its login before relying on the route for privileged actions.

Container ports and current process listeners are time-sensitive; verify them read-only before diagnosis or change.

Active Compose files no longer reference the former shared bridges `rotom-proxy`, `rotom-arr`, or `rotom-monitoring`. Workloads use private Compose networks, host networking, or documented host/loopback listeners. Actual residual Docker network objects were not independently enumerated during the documentation cleanup.

<a id="4-current-nas-and-nfs-connectivity"></a>

## Current NAS and NFS Connectivity

Rotom's three current guest NFSv4.1 contracts use systemd automounts to `192.168.1.70`:

- `/mnt/nas-libraries`
- `/mnt/nas-rotom-restic-backup`
- `/mnt/nas-cloud`

The Libraries and backup contracts remained after the 2026-10-20 retirement of the three unused Game Servers, Smart Home, and Hosted Websites contracts; Cloud was added for Seafile on 2026-11-08. An automount declaration is not a readiness guarantee; use document 04 to verify the exact source, mount type, generated units, ownership, and sentinel before recovering a consumer.

PVE has separate backup-only NAS paths for PVE Restic Backup and Rotom VM Backup. It does not mount guest application shares.

<a id="5-dns-ddns-and-tls"></a>

## DNS, DDNS, and TLS

Cloudflare DDNS remains an outbound-only Platform service. Its protected token value is not documented. On 2026-10-17, repeated container DNS failures were traced to Docker's embedded resolver having no usable external nameserver. Explicit container DNS `192.168.1.1` was added to its Compose definition and only that container was recreated. On 2026-10-20, Prowlarr suffered the same post-boot resolver failure; its Compose definition now also explicitly uses `192.168.1.1`. Both generated resolver files name Docker's embedded resolver with that router address as the external server. Caddy is the TLS termination and reverse-proxy authority for Rotom application routes. legacy proxy is retired and its live files are removed; the pre-cutover Restic snapshot is the recovery copy.

Cloudflare API and DNS checks on 2026-10-17 verified an unproxied apex A record for `rotom.casa` pointing to the current public address and an unproxied wildcard CNAME `*.rotom.casa` pointing to the apex. The LAN resolver overrides only the apex to `192.168.1.69`; wildcard names follow the public CNAME unless another local record exists. Jared confirmed the router WAN/VLAN path works and waived further authenticated inspection; exact control-plane settings were not exported into this review.

On 2026-12-13, public and LAN resolver queries returned `68.8.40.225` for the separate `jaredwines.com` A record, and the public resolver returned no AAAA answer. No DNS record was created for the route addition.

`command-center.rotom.casa` relies on the existing wildcard DNS path and has no dedicated Cloudflare record. Its wildcard certificate passed local and external TLS verification on 2026-12-07. An external US `HEAD` probe returned `200` after the then-active proxy access list was removed; the unauthenticated application session reported `authenticated: false` at that time. The legacy proxy row and generated host file are retired historical evidence. The current Caddy route and access boundary are recorded in [Current Listener and Docker-Network Model](#3-current-listener-and-docker-network-model).

Local and public DNS can legitimately differ. Diagnose the local resolver result, public authoritative result, Caddy route, certificate, and upstream independently. A wildcard DNS answer does not prove that an application or proxy route exists.

Assigning a Docker application to a Rotom service domain or adding its Homepage entry does not itself create a listener or proxy route. Once configured, every `*.rotom.casa` route is public by default under Jared's standing policy unless he explicitly identifies that hostname as private. Implement the listener, route, and any private exception under this document. New DNS records, certificate changes, firewall changes, and other exposure outside this wildcard-route policy still require separate review and authorization.

Home Assistant and Homebridge explicitly use router DNS `192.168.1.1` in their Compose definitions. On 2026-10-16 their previous container resolver files had no nameserver even though the host resolver worked. For outbound DNS failures, compare the host and affected container resolver files and resolution results before changing shared DNS. After the PVE reboot, both containers retained the configured DNS and Home Assistant resolved the Sensibo hostname; the integration's full operation was not independently verified.

Caddy currently serves the trusted Let's Encrypt wildcard certificate for `*.rotom.casa` through 2027-03-07, acquired using the protected Cloudflare DNS-01 profile. Caddy manages renewal. The former proxy certificate files are retained only in the pre-cutover Restic snapshot and are not mounted by Caddy.

<a id="6-administrative-and-monitoring-access"></a>

## Administrative and Monitoring Access

- Rotom SSH listens on the trusted LAN and is administered by authorized human accounts.
- PVE UI is reachable directly on the LAN and through its public Caddy route.
- PVE CPU-temperature status is exposed read-only at `192.168.1.68:8788`.
- PVE backup schedule status is exposed read-only at `192.168.1.68:8789`.
- Rotom backup status is exposed read-only at `192.168.1.69:8787`.

These status services have no backup-control endpoint.

<a id="8-reconstruction-critical-information"></a>

## Reconstruction-Critical Information

- Preserve Rotom reservation `192.168.1.69`, PVE `192.168.1.68`, NAS `192.168.1.70`, and the currently documented MAC/VM identity contracts.
- Preserve the Caddy Compose stack and appdata. The pre-cutover Restic snapshot is the only documented recovery copy of the retired proxy database and certificate files; do not treat that retired service as current.
- Preserve loopback-only upstream exposure for Jared Wines and Rotom Support. The canonical `jaredwines.com`, `support.rotom.casa`, and `pve.rotom.casa` Caddy routes are public; keep the retired `docs.rotom.casa` route absent. Preserve qBittorrent's dual listener: loopback `127.0.0.1:8080` for Caddy and trusted-LAN `192.168.1.69:8080` for Sonarr/Radarr.
- Preserve the three exact guest NFS sources and the two separate PVE backup-storage contracts from document 04. PVE does not mount guest application shares.
- Preserve Command Center's loopback-only listener, public Caddy route, application login, exploit blocking, and unbuffered `/api/events` location. The former proxy config's newline issue is historical evidence only; diagnose the current CaddyUI source and live Caddy JSON configuration.
- Preserve Sambee's loopback-only listener, Caddy route, wildcard certificate, forced HTTPS, and WebSocket support. Its personal-drive isolation is enforced by Sambee authentication and connection ownership, not a host SMB mount.
- Keep secret values out of diagnostic output and documentation.
- Reconcile public DNS, LAN DNS, TLS, proxy configuration, listeners, and application state before changing any layer.

<a id="9-known-gaps-needs-verification"></a>

## Known Gaps / Needs Verification

- **RomM delivery configuration:** the old route wording conflated X-Accel delivery with writable NAS storage. Document 02 owns the only writable `games/roms` exception; exact current Caddy file-delivery directives require read-only inspection before alteration. Cutover route checks alone do not establish those directives.
- Residual Docker network objects require privileged Docker inspection before any object cleanup.
- Historical route records in the pre-cutover recovery snapshot are evidence only; do not recreate a route from them without a new review.
- External `HEAD` and local `GET` checks do not prove interactive login or full application function from a cellular browser; those flows remain unverified.
- Continue normal PVE NIC/iGPU monitoring; existing evidence does not prove a single cause for historical resets.

<a id="7-retired-network-contracts"></a>

## Retired Network Contracts

At cutover, trusted HTTPS checks passed for all 21 configured hostnames, including a temporary CaddyUI compatibility redirect; all 21 HTTP probes returned `308`. These are historical cutover results. After removal of the temporary redirect, HTTPS to the compatibility hostname returned the standard `404` fallback. These probes establish TLS, routing, and expected unauthenticated response behavior, not authenticated browser workflows, WebSocket sessions, uploads, or application workflows.

Before Master Interview retirement on 2026-12-07, external US HTTPS `HEAD` probes reached all 18 then-active `*.rotom.casa` proxy routes and the apex with trusted TLS. This is historical pre-cutover evidence. Some applications returned `401`, `405`, or `501` to `HEAD` as their application-level response. These checks establish route reachability, not authenticated browser workflows.

`docs.rotom.casa` is retired by Jared's 2026-12-07 decision. retired proxy host `22` is deleted, has no generated proxy file, and an external HTTPS probe failed before serving a page. Wildcard DNS still resolves the name. The shared former default host redirects plain HTTP for `docs.rotom.casa` to `https://rotom.casa`, exactly as it does for any other unknown wildcard name; this is not a Docs-specific route.

`interview.rotom.casa` was retired on 2026-12-07. Route `32` was marked deleted and its generated and disabled host files and dedicated logs are absent. Its loopback listener and Homepage entry are gone. Local-SNI HTTPS fails before serving a page; the shared wildcard DNS and certificate remain for other names. Do not recreate this route from historical records.

Before Jared's 2026-12-13 activation, `jaredwines.com` had no active Caddy route and its upstream was intentionally stopped. That state is historical; the current active site and route are recorded above and in document 02. Glances no longer has a host listener; Homepage reaches it through private Docker service DNS.

### Proxy cutover record

**Implemented and verified on 2026-12-07:** Caddy and CaddyUI took ownership of ports 80/443. Twenty existing routes and the CaddyUI route were configured; all 21 returned trusted HTTPS responses and all 21 HTTP requests redirected with `308`. Special behavior for SSE, streaming uploads, RomM file delivery, and PVE upstream TLS was checked. The temporary CaddyUI compatibility redirect was subsequently removed; `caddy.rotom.casa` is the only configured CaddyUI hostname. The wildcard certificate is Caddy-managed through Cloudflare DNS-01. The retired proxy container, deployment, live appdata, and certificate mounts were removed; the pre-cutover Restic snapshot remains the recovery point. See RC history and Restic records for recovery details.



Uptime Kuma route/listener `3002`, Syncthing GUI `8384`, Gamarr `6767`, and browser upload `8090` are retired and had no listeners during the 2026-10-15 audit. `docs.rotom.casa` was retired on 2026-12-07; its deleted retired proxy host `22` must not be restored as a redirect. Historical legacy proxy rows or wildcard DNS must not be treated as active routes.

The guest mount paths and network dependencies associated with retired Media, Downloader, Documents, Filesync, singular Library, Web, Gameserver, Smarthome, Customapps, Apps, Auth, and Shared Drive contracts are not current.

The pre-virtualization bare-metal interface, routing, UFW, Docker bridge-address, and listener inventories are retained in Git history and the protected change log. They are not instructions for the current VM.

<a id="10-related-documentation"></a>

## Related Documentation

- [02 — Docker Services](02-Docker-Services.md)
- [04 — NAS and Storage](04-NAS-and-Storage.md)
- [06 — Maintenance and Automation](06-Maintenance-and-Automation.md)
- [07 — Users and Permissions](07-Users-and-Permissions.md)

## Maintenance and Revalidation Triggers

Follow the canonical [Runbook-First Maintenance Standard](00-Rotom-Change-Log.md#runbook-first-maintenance-standard). Revalidate after a host address, reservation, listener, published port, proxy route, access list, certificate, DNS record, Docker network, firewall posture, NFS source, or monitoring endpoint changes.
