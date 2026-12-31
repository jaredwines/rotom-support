# 02 - Docker Deployment and Application Operations

<a id="7-outstanding--needs-verification"></a>

<a id="02---rotom-docker-services-inventory"></a>

**Documentation set:** Rotom Support
**Document role:** RS reference for Docker/Compose as-built state, service contracts, and retained recovery/rollback guidance
**Scope:** Rotom workload layer; the runtime reference records the current supported deployment and observed runtime discrepancy
**Baseline verified:** Mixed evidence dates; see section-level evidence notes  
**Documentation updated:** 2026-12-30 — Route routine Compose work to HIS
**Related canonical sources:** `01-Rotom-Server-Inventory.md`, `03-Network-and-Domains.md`, `04-NAS-and-Storage.md`, `05-Backup-and-Restore.md`, `06-Maintenance-and-Automation.md`, `07-Users-and-Permissions.md`
**Index:** [01-Rotom-Server-Inventory.md](01-Rotom-Server-Inventory.md)  
**Maintenance rules:** [00 — RS maintenance contract](00-Rotom-Change-Log.md#current-documentation-maintenance-rules)

**Protected dated history:** [09 — RS change history](09-RS-Change-History.md#change-history)

## Navigation and Authority

- HIS owns routine procedures for Rotom, Gateway, NAS, and PVE. Use its current applicable procedure first; report and resolve a verified procedure gap in HIS. This RS document retains as-built service facts and recovery/rollback guidance, not routine procedure authority.
- Start with **Current Docker Runtime and Deployment State** and **Current Service Contracts** for the supported runtime baseline.
- Use **Reconstruction-Critical Information** only after reconciling it with the runtime reference and current live Compose/container evidence.
- Treat the superseded `infra`, `media`, `gameserver`, `smarthome`, and `web` domain names as retired unless a current section explicitly identifies a surviving artifact.
- Use **Outstanding / Needs Verification** before relying on an unverified behavior, and **Related Documentation** for storage, network, identity, backup, and automation ownership.
- This file retains RS Docker/Compose deployment facts and recovery/rollback guidance. HIS owns routine application procedures; this document does not replace the canonical storage, network, backup, or permission references in documents 03–07.

**Critical safety:** Preserve existing identities, persistent data, non-creating NAS binds, and documented desired state. A Homepage entry, RC update, or healthy container does not authorize a lifecycle action or prove application behavior. Read the applicable procedure before changing state; NAS failures go to document 04 and recovery-point selection to document 05.

## Start by Task or Symptom

- For an outage of a supported Docker-backed website, use [Diagnose and Recover a Docker-Backed Website](#diagnose-and-recover-a-docker-backed-website). That procedure excludes database-backed applications.
- For another application failure, establish its [current service contract](#2-current-service-contracts), exact Compose path, desired state, and applicable procedure below. If no recovery procedure covers the failure, retain read-only evidence and obtain a service-specific recovery plan before changing state.
- For complete loss or recovery testing of Infisical and all contents at `secrets.rotom.casa`, use [document 05 — Complete Infisical Recovery Plan](05-Backup-and-Restore.md#complete-infisical-recovery-plan); this document retains the deployment contract.
- To check the deliberately offline Ansible CLI, use [Inspect the Offline Ansible CLI](#inspect-the-offline-ansible-cli).
- For an authorized one-host Ansible information check on Gateway, NAS, or PVE, use [Run the Ansible Information Check](#run-the-ansible-information-check).
- To start that one-host check from the UI, use [Semaphore UI for the Ansible Information Check](#use-semaphore-ui-for-the-ansible-information-check).
- Before deploying a new Docker application or adding its Homepage entry, use [Register a New Docker Application and Homepage Entry](#register-a-new-docker-application-and-homepage-entry).
- For a completed movie or show missing from Jellyfin, follow [Completed Media Import Contract](#completed-media-import-contract) from the payload through Radarr or Sonarr import to Jellyfin detection.
- To cancel a Seerr request that has already reached Sonarr, Radarr, or qBittorrent, use [Cancel an Active Seerr Delivery](#cancel-an-active-seerr-delivery). Do not assume deleting a Seerr request cancels downstream work.
- To upload and play books through Audiobookshelf, use [Audiobookshelf Upload and Playback](#audiobookshelf-upload-and-playback).
- For RomM browser uploads or metadata-provider work, use [RomM Upload and Metadata-Provider Contract](#romm-upload-and-metadata-provider-contract).
- **Update RC** means update the reviewed non-secret **Rotom Compose** configuration. Use [Update Rotom Compose Configuration](#update-rotom-compose-configuration) before applying the separately authorized service change.
- If the direct listener works but proxy, TLS, DNS, routing, or public access fails, continue in [document 03](03-Network-and-Domains.md#diagnose-a-proxy-listener-dns-tls-routing-or-external-access-failure).
- If a bind source is an unavailable NFS path, use [document 04](04-NAS-and-Storage.md#diagnose-and-recover-a-configured-nas-mount) before changing Docker state.

## Procedures

<a id="diagnose-and-recover-a-container-or-docker-backed-website"></a>

### Diagnose and Recover a Docker-Backed Website

#### 1. Outcome

Identify whether a website failure is in the container, host listener, Caddy proxy path, or external path. Recover only a website whose desired running state is already established, then verify its direct and proxied responses without changing persistent content or unrelated routes.

#### 2. Use this runbook when

- a Docker-backed website is unavailable;
- Caddy returns `502` for a website;
- a known active website container is stopped or absent;
- the direct host listener works but the HTTPS route does not.

Do **not** use this runbook to:

- decide whether a site should be deployed;
- edit website content, Compose, proxy configuration, DNS, certificates, firewall, or router policy;
- recover a database-backed application;
- restart Docker or Caddy as a blanket first step.

#### 3. Impact and authorization

A read-only diagnosis has no intended outage. Starting an existing stopped container affects only that container. `docker compose up -d` can create or replace the selected project and must be used only after its desired state, Compose path, bind source, and image are confirmed.

Caddy is shared by all proxied services. Do not restart or recreate it merely because one site fails. Never print environment files, credentials, private keys, or certificate private material.

#### 4. Canonical current-state inputs

| Site | Desired-state status | Compose file | Container | Direct check | Proxied check |
|---|---|---|---|---|---|
| Aloha Millworks | Supported active site | `/srv/rotom/stacks/hosted-websites/alohamillworks.com/compose.yaml` | `alohamillworks.com` | `http://127.0.0.1:7778/` → `200` | `https://alohamillworks.com/` → `200` |
| Jared Wines | Supported active site | `/srv/rotom/stacks/hosted-websites/jaredwines.com/compose.yaml` | `jaredwines.com` | `http://127.0.0.1:7777/` → `200` | `https://jaredwines.com/` → `200` |

The final 2026-10-15 recovery established `jaredwines.com` with loopback-only publication `127.0.0.1:7777:80`. The 2026-10-20 Docker reset recreated and started it, and it was then intentionally stopped later that day. Jared authorized updating and starting the site on 2026-12-13; the existing container is now intended to run, with a public Caddy route. Its content root is a VM-local checkout of `git@github.com:jaredwines/jaredwines.com.git`, mounted read-only in Nginx. The container does not pull GitHub updates itself; inspect the checkout's `HEAD` to verify deployed content. Document 03 owns the route and certificate.

Caddy and CaddyUI run host-networked from `/srv/rotom/stacks/platform/caddy/compose.yaml`; Caddy owns ports 80/443. The legacy proxy container, tracked Compose definition, and legacy proxy appdata are retired and removed. Caddy's own `/srv/rotom/appdata/platform/caddy/data` holds its active certificates and renewal state. The pre-cutover Restic snapshot is the retained legacy proxy recovery copy. Current routes use host or loopback listeners rather than cross-project Docker DNS.

#### 5. Read-only preflight

Set the exact known-active target. The example commands below are deliberately scoped to Aloha Millworks.

**Read-only**

```bash
sudo docker compose ls --all
sudo docker ps -a --filter name='^/alohamillworks\.com$' \
  --format 'table {{.Names}}\t{{.Status}}\t{{.Ports}}'
sudo docker inspect alohamillworks.com \
  --format 'running={{.State.Running}} status={{.State.Status}} exit={{.State.ExitCode}} error={{json .State.Error}} restarts={{.RestartCount}} image={{.Config.Image}} compose={{index .Config.Labels "com.docker.compose.project.config_files"}}'
sudo docker compose \
  -f /srv/rotom/stacks/hosted-websites/alohamillworks.com/compose.yaml \
  config --quiet
sudo docker logs --tail 100 alohamillworks.com
sudo ss -ltnp | rg ':7778\b'
curl -sS -o /dev/null -w 'direct %{http_code}\n' \
  --max-time 10 http://127.0.0.1:7778/
curl -sS -o /dev/null -w 'local-sni %{http_code}\n' \
  --max-time 15 --resolve alohamillworks.com:443:127.0.0.1 \
  https://alohamillworks.com/
curl -sS -o /dev/null -w 'public %{http_code} %{remote_ip}\n' \
  --max-time 20 https://alohamillworks.com/
sudo docker inspect caddy \
  --format 'running={{.State.Running}} status={{.State.Status}} restarts={{.RestartCount}} network={{.HostConfig.NetworkMode}}'
```

Expected result for Aloha is a valid Compose definition, a running container, a TCP listener on `7778`, and HTTP `200` from the direct, local-SNI, and public probes. Public reachability can fail independently of the local application path; preserve the separate results.

If the target is not Aloha, first obtain its exact current container, Compose path, listener, expected response, persistent-data boundary, and desired deployment state from documents 02/03 and live read-only evidence. Do not substitute a guessed port or project name.

#### 6. Stop conditions

Stop before changing state if:

- any site's desired running state is unclear;
- the live Compose label points to a different file;
- the bind source, image, ownership, or published port differs from the canonical reference;
- Compose rendering fails;
- the logs indicate missing or damaged persistent content rather than a container-start problem;
- more than one unrelated route is failing, Caddy itself is unhealthy, or ports `80`/`443` are unavailable;
- recovery would require editing Compose, proxy configuration, DNS, TLS, firewall, router, or application content.

#### 7. Procedure

##### Existing supported container is stopped

Start only the exact existing container. This is smaller than recreating the project.

**Changes Rotom**

```bash
sudo docker start alohamillworks.com
```

Wait a few seconds, then perform all verification in section 8.

##### Supported container is absent but Compose and bind source match

Confirm the content root exists and remains read-only in the rendered Compose model.

**Read-only**

```bash
sudo stat -c '%U:%G %a %n' \
  /srv/rotom/appdata/hosted-websites/alohamillworks.com
sudo docker compose \
  -f /srv/rotom/stacks/hosted-websites/alohamillworks.com/compose.yaml \
  config --quiet
```

Create only the selected project. Do not add `--pull`, delete images, or operate on another stack.

**Changes Rotom**

```bash
sudo docker compose \
  -f /srv/rotom/stacks/hosted-websites/alohamillworks.com/compose.yaml \
  up -d
```

##### Direct listener works but local-SNI fails

Do not recreate the website. Inspect Caddy state and recent logs first.

**Read-only**

```bash
sudo docker inspect caddy \
  --format 'running={{.State.Running}} status={{.State.Status}} error={{json .State.Error}} restarts={{.RestartCount}}'
sudo docker logs --tail 150 caddy
sudo ss -ltnp | rg ':(80|443)\b'
```

If Caddy is down or its logs show a broader proxy failure, inspect the Caddy recovery guidance in document 03 before changing shared proxy state.

#### 8. Verification

**Read-only**

```bash
sudo docker ps --filter name='^/alohamillworks\.com$' \
  --format 'table {{.Names}}\t{{.Status}}\t{{.Ports}}'
sudo docker inspect alohamillworks.com \
  --format 'running={{.State.Running}} restarts={{.RestartCount}} image={{.Config.Image}}'
curl -sS -o /dev/null -w 'direct %{http_code}\n' \
  --max-time 10 http://127.0.0.1:7778/
curl -sS -o /dev/null -w 'local-sni %{http_code}\n' \
  --max-time 15 --resolve alohamillworks.com:443:127.0.0.1 \
  https://alohamillworks.com/
curl -sS -o /dev/null -w 'public %{http_code} %{remote_ip}\n' \
  --max-time 20 https://alohamillworks.com/
sudo docker logs --tail 50 alohamillworks.com
```

Success requires the Aloha container to remain running, restart count not to increase unexpectedly, the `7778` listener to remain present, and all three probes to return `200`. The website bind must remain the existing read-only source, and no unrelated container should be recreated.

#### 9. Rollback or recovery

Starting an existing supported container has no separate rollback; if it immediately fails, leave it stopped, retain its inspection and logs, and investigate the cause.

If `docker compose up -d` created or replaced a container and verification fails, do not run `compose down`, remove images, or delete application data as an automatic rollback. Preserve the current object and logs. Restore a prior image or configuration only from a separately verified applicable recovery point and with explicit scope.

#### 10. Troubleshooting branches

- **Container absent + desired state confirmed + Compose valid:** use the targeted Compose procedure.
- **Container stopped + mount/start error:** follow the NAS runbook if the error names `/mnt/nas-*`; otherwise preserve the exact error and investigate the application/container cause.
- **Container running + no direct listener:** compare rendered ports with document 03. Stop if they differ; do not invent a compatibility port.
- **Direct `200` + local-SNI failure:** inspect Caddy; do not recreate the site.
- **Local-SNI works + public failure:** investigate public DNS, WAN routing, and certificate state under the network reference; the container is not the failing layer.
- **Jared Wines direct or proxied failure:** verify its active container and direct `127.0.0.1:7777` listener here; for a healthy direct response with HTTPS failure, use document 03's route and TLS diagnosis. Preserve the loopback-only publication.

#### 11. Evidence to retain

Record the site, desired-state authority, Compose path, initial container state, direct/local-SNI/public response codes, action taken, final state, and any discrepancy. Do not retain cookies, authentication headers, environment values, or certificate private material.

#### 12. Related documentation

- [02 — Docker Deployment and Application Operations](02-Docker-Services.md)
- [03-Network and Domains](03-Network-and-Domains.md)
- [NAS mount recovery](04-NAS-and-Storage.md#diagnose-and-recover-a-configured-nas-mount)

#### 13. Maintenance notes

Revalidate this runbook when a website's desired deployment state, Compose path, image, bind source, published port, Caddy upstream, certificate, or network model changes. Add additional sites only after their direct and proxied expected responses are verified.

### Update Rotom Compose Configuration

#### Outcome, scope, and current inputs

This section preserves verified RC mapping, delivery, rollback, and safety evidence. For a routine **Update RC** request, use HIS's current Update Rotom Compose Configuration procedure from the [HIS repository](https://github.com/jaredwines/home-infrastructure-support). Use the RS material below for recovery/rollback or supporting as-built evidence. **RC** is the live, non-secret Compose configuration under `/srv/rotom/stacks`. HIC is its reviewed source repository, `jaredwines/home-infrastructure-compose` (repository ID `1427692148`). HIC `main` now uses the host-separated source tree; its current revision is `b3792456b9218072a1e765e17d9b4b0f2e4b5403`. HIC PR [#1](https://github.com/jaredwines/home-infrastructure-compose/pull/1) merged as `6e2e948b656dcedeb8b34e0506f4c9844ea956ec`.

HIC paths under `hosts/rotom/` map to existing destinations under `/srv/rotom/stacks`. Keep all live service directories and paths in place. The local deployment checkout `/srv/rotom/stacks` remains at `afae761a5c77ecf773f16d75834e612009bc2a31`, with its existing path layout. Do not fast-forward or pull the host-separated HIC tree into that live checkout. HIC source changes are reviewed in HIC; RC updates use the separate source checkout, the exact installed map, the one-unit Ansible stage, and the host helper. Neither a source change nor an RC file update authorizes a container lifecycle action.

The exact 28-file map is installed at `/usr/local/lib/hic-compose-deploy/compose-deployment-manifest.json`. Its source revision remains the tested HIC candidate `1944f6277c355fb44ab61772a5fc92d86cb0d999`, which is in the merged HIC history. The 28 mapped HIC files at that revision match their live destinations by content; no additional unit needs installation now. HIC `main` retains those mapped file contents, so the tested source pin remains valid.

Keep HIC limited to the reviewed non-secret deployment definitions and support files in the installed map. Never include `/srv/rotom/secrets`, `/srv/rotom/appdata`, Docker volumes or `/var/lib/docker`, NAS data, databases, logs, certificates, credentials, `.env` files, generated output, `.git`, or historical `*.before-*` and `*.pre-*` files. HIC is not a secret store, application-data backup, or authority to recreate retired services.

For a future RC change, edit and review the mapped file in an authorized HIC working checkout under `hosts/rotom/`. Keep `/srv/rotom/hic-source` as the separately pinned runtime source and `/srv/rotom/stacks` as the live destination tree. A HIC commit does not update RC. A changed mapped file requires a reviewed exact HIC revision in the HIA manifest, runtime source checkout, and root-installed allowlist before the one-unit stage/install workflow can accept it. Do not use Git push or pull in `/srv/rotom/stacks` to distribute HIC's host-separated tree.

The live `platform/ansible/compose.yaml` contains the on-demand `tools` profile. Its `ansible` service runs as `1100:1100`, has network mode `none`, a read-only root filesystem, dropped capabilities, no Docker socket, a read-only HIC source bind, a writable stage bind, and read-only HIA playbook and manifest binds. The profile is excluded from default Compose startup.

The separate source checkout `/srv/rotom/hic-source` is owned by `ansible:ansible`, mode `0700`, clean, detached, and pinned to HIC candidate `1944f6277c355fb44ab61772a5fc92d86cb0d999`; its origin is the canonical HIC HTTPS URL. It does not refresh automatically. The stage root `/srv/rotom/appdata/platform/ansible/hic-stage` is `ansible:ansible`, mode `0700`. The root helper `/usr/local/sbin/hic-compose-deploy` is `root:root`, mode `0755`, and is invoked manually under the existing `ai` sudo policy. No sudoers entry was added. The prior 27-file map is retained under `hic-transactions`; rollback snapshots are private and have no automatic cleanup.

HIA public `main` is `7af7a63cdefb6779cc2326ca14728cb9a43ba072`. HIA PR [#3](https://github.com/jaredwines/home-infrastructure-automation/pull/3) merged at this commit, adding the exact 28-file HIC source map and stage-only workflow. The playbook validates source paths, file types, and SHA-256 values and stages one selected unit only under `/work/stage`. It does not install files or manage container lifecycle. The recovery playbook and full Compose deployment entry point remain fail-closed.

The runtime HIA inputs are `/home/ai/projects/home-infrastructure-automation/playbooks/rotom/stage-compose-bundle.yml` and `/home/ai/projects/home-infrastructure-automation/playbooks/rotom/compose-deployment-manifest.json`. They remain mounted read-only and untracked in the local HIA checkout at `e20993799fb0d9e9c4accc0bce777772325d3666`, alongside a pre-existing modified `AGENTS.md` that must be preserved. Their Git blob IDs match HIA `main` at `7af7a63cdefb6779cc2326ca14728cb9a43ba072` (`02f9af75d73e3cfb636937666e3076b0ddc9de9e` and `0fe3fe4b8ff30a55680bb5bcfcba5b2b29e6201c`). Their local SHA-256 values are `7b5b4c53a5b1c1cb6b5bbfa402f3c9e0d633ca4e2faed511f73ec3f1853fd1fb` and `df353ad3e1ffec6139c69f2ec3be0425e1fbc66c7e94e06ba5b63c5d61883348`. The source is durable in HIA `main`; preserve the pre-existing local state and verify these exact mounted blobs before another stage run.

The host helper installed only the `platform/ansible` unit from HIC candidate `1944f6277c355fb44ab61772a5fc92d86cb0d999`. Its retained transaction is `platform_ansible-1944f6277c355fb44ab61772a5fc92d86cb0d999-228d0d73cc0c48d1b66cde8bb9001fc2`. Live, source, and staged Compose SHA-256 values match at `b0211fd21e75b2d0d89a3133103457b45ca043342a4afd43ebe7bd8f21e24d4e`; destination ownership, group, mode, and ACLs were preserved. Default and `tools`-profile Compose validation passed. No persistent service restarted or recreated. The full 28-file source-to-live comparison found no content mismatches.

#### Read-only preflight and stop conditions

**Read-only**

```bash
sudo -n -u ansible git -C /srv/rotom/hic-source status --short --branch
sudo -n -u ansible git -C /srv/rotom/hic-source rev-parse HEAD
sudo -iu jared -- git -C /srv/rotom/stacks status --short --branch
sudo -iu jared -- git -C /srv/rotom/stacks rev-parse HEAD
git -C /home/ai/projects/home-infrastructure-automation status --short --branch
git -C /home/ai/projects/home-infrastructure-automation rev-parse HEAD
git -C /home/ai/projects/home-infrastructure-automation hash-object playbooks/rotom/stage-compose-bundle.yml playbooks/rotom/compose-deployment-manifest.json
sudo docker compose -f /srv/rotom/stacks/platform/ansible/compose.yaml config -q
```

Before staging, inspect the exact HIC source commit, HIA input blobs against current HIA `main`, root-installed 28-file map, selected unit entries, regular-file types, path containment, destination hashes, owner/group/mode, and the affected Compose definition. The current HIA input blob IDs are `02f9af75d73e3cfb636937666e3076b0ddc9de9e` and `0fe3fe4b8ff30a55680bb5bcfcba5b2b29e6201c`. Stop if any pin disagrees, a source or destination is missing or a symlink, the HIA inputs differ from the reviewed current source, an unrelated destination has changed, a Compose check fails, or the requested action would touch another unit or perform a service lifecycle action.

**Verified one-stack trial, 2026-12-30:** A network-isolated one-off run of the pinned community EE image staged `smart-home/homebridge` from HIC head `5fe06b4250e09b0c029953b570f99da1c3f8d29b`. The host helper installed and Compose-validated the bundle, then processed its retained rollback transaction. The source and live Compose SHA-256 were already identical (`043aa310304fb5a1f6b92da426fc7f418704ad8a9b3a2c17b07ee1e9b511bade`), so rollback confirmed the prior bytes and metadata were already present. Owner/group, mode, and ACL were preserved. Compose validation passed before and after. The Homebridge container ID, running state, and restart count were unchanged. The other 26 files in that earlier 27-file map were not installed. Isolated helper tests passed rollback cases that restore differing bytes.

**Verified candidate staging check, 2026-12-30:** The reconciled `platform/caddy` unit was staged from HIC head `9dff7fc7cf0a99c20effce9d17cb214e5e5107f9` in a temporary network-disabled pinned community EE container with read-only root, no capabilities, and no Docker socket. The later HIC PR #1 head `1944f6277c355fb44ab61772a5fc92d86cb0d999` changes only the Semaphore TOTP settings in the Ansible Compose file relative to `9dff`; its Caddy files are unchanged. The ephemeral stage manifest contained exactly `hosts/rotom/platform/caddy/compose.yaml` and `hosts/rotom/platform/caddy/caddy.json`; both staged SHA-256 values matched their sources. The temporary staging filesystem was discarded. The candidate Caddy JSON parsed and its Compose file passed `docker compose config -q`. The host installer was not invoked for Caddy, no live Caddy file was written, and no container lifecycle action occurred. All 15 HIA standard-library tests passed against the updated HIA PR #3 source map; an exact-source check confirmed that all 28 mapped paths exist as regular files in HIC head `1944f6277c355fb44ab61772a5fc92d86cb0d999`. Ansible extra-var attempts to override `hic_source_root` and `stage_root` were rejected by the fixed-mount assertion before any bundle was created.

**Verified candidate stage, 2026-12-30 (before installation):** HIC PR #1 head `1944f6277c355fb44ab61772a5fc92d86cb0d999` and HIA PR #3 head `4611c24cbfa0868e719068c51eea48d03f6ddaaa` staged the single `platform/ansible` file. The bundle is retained at `/srv/rotom/appdata/platform/ansible/hic-stage/platform_ansible/1944f6277c355fb44ab61772a5fc92d86cb0d999`; its mode is `0700`, and its file is mode `0644`. The source and staged SHA-256 both equal `b0211fd21e75b2d0d89a3133103457b45ca043342a4afd43ebe7bd8f21e24d4e`; the bundle manifest declares the exact HIC revision, unit, source, and `/srv/rotom/stacks/platform/ansible/compose.yaml` destination. The staged Compose file passed `docker compose config -q`. Staging ran in the pinned community EE with network disabled, read-only root, UID:GID `1100:1100`, dropped capabilities, a read-only HIC source bind, and no Docker socket. At that time the host helper had not been invoked and RC had not changed.

**Verified installation, 2026-12-30:** The host helper installed the single `platform/ansible` bundle from HIC commit `1944f6277c355fb44ab61772a5fc92d86cb0d999`. It retained transaction `platform_ansible-1944f6277c355fb44ab61772a5fc92d86cb0d999-228d0d73cc0c48d1b66cde8bb9001fc2`. The live, HIC source, and staged Compose SHA-256 values all equal `b0211fd21e75b2d0d89a3133103457b45ca043342a4afd43ebe7bd8f21e24d4e`; owner, group, mode, and ACLs were preserved. RC commit [`afae761a5c77ecf773f16d75834e612009bc2a31`](https://github.com/jaredwines/home-infrastructure-compose/commit/afae761a5c77ecf773f16d75834e612009bc2a31) was pushed to `main`. Both default Compose and `docker compose --profile tools ... config -q` passed. A transient profile container passed `ansible-playbook --syntax-check /work/hia/stage-compose-bundle.yml` and was removed. No stage task was rerun, no target host changed, and no persistent service was restarted or recreated; Semaphore remained at container ID `d836eb9799a87b2e291887587a8feb50dd1bd43de27a703acfa35fd884498a8e`.

The HIC host-separated source layout is now on `main`. Only `platform/ansible/compose.yaml` has been installed through the helper; all 28 mapped source files currently match their existing live destinations. HIA PR #3 is merged at `7af7a63cdefb6779cc2326ca14728cb9a43ba072`; the new staging playbook has not been run after the merge, and no other mapped HIC unit has been installed.

#### Read-only preflight and stop conditions

**Read-only**

```bash
sudo -iu jared -- git -C /srv/rotom/stacks status --short
sudo -iu jared -- git -C /srv/rotom/stacks remote -v
sudo -iu jared -- git -C /srv/rotom/stacks diff --check
sudo docker compose -f /srv/rotom/stacks/EXACT-DOMAIN/EXACT-STACK/compose.yaml config -q
```

**Git authentication (verified 2026-12-30):** The `jared`-owned RC Git checkout uses the AI Rotom GitHub App over HTTPS. Its checkout-local credential helper invokes root-owned `/usr/local/sbin/ai-rotom-rc-credential` through the narrow `jared` sudoers rule `/etc/sudoers.d/ai-rotom-rc`; the wrapper obtains a token restricted to `home-infrastructure-compose` by invoking the `ai`-owned App helper. The App private key remains restricted to that account. The wrapper rejects unexpected protocol, host, repository, and arguments; the sudoers rule permits `jared` to run only the exact wrapper with no arguments as root. This deliberately lets `jared` obtain an RC token; it does not let `jared` read the App private key. The tracked wrapper source is `internals/tooling/rotom-compose/ai-rotom-rc-credential` in RS. Preserve the existing deploy credentials and ownership boundaries.

**Account rename status, verified 2026-12-24:** The local App helper and its mode-`0600` key belong to `ai`; the active PEM path is `/home/ai/.config/ai-rotom/ai_rotom_to_ai-rotom_github.pem`. The matching Infisical and Bitwarden recovery copies were privately byte-verified, and the previous local filename remains as a dated rollback copy. Direct RC App-token issuance succeeds with output suppressed. The installed root-owned `/usr/local/sbin/ai-rotom-rc-credential` matches the tracked `ai`-account candidate. A Git credential request from the `jared` RC checkout succeeded through the installed bridge, with credential output discarded. No RC tracked configuration or service state changed.

**Repository rename, verified 2026-12-30:** GitHub now identifies the canonical RC repository as `jaredwines/home-infrastructure-compose` (ID `1427692148`), renamed from `jaredwines/rotom-compose`. Both repository URLs resolved to the same pre-change `main` commit. The AI Rotom App installation still authorizes the renamed repository; a narrowly scoped token request for its canonical name succeeded. The RC `origin`, App helper allowlist, tracked wrapper, and installed wrapper use only the canonical name. The guarded bridge request and normal RC Git fetch/push path were reverified with credential output suppressed.

If authentication fails, stop and inspect the remote, local credential configuration, wrapper ownership and installed-source match, sudoers validation and App installation without displaying keys or tokens. Do not use a personal credential, bypass the reviewed Git procedure, or modify sudoers to make a test pass. If separately authorized, restore the recorded SSH origin and remove only this checkout's App credential configuration; retain the wrapper and sudoers rule until their remaining use is checked. Revalidate authentication after a change to the App installation, App key, helper, wrapper, sudoers rule or RC remote.

For an existing service, identify its exact mapped HIC source under `hosts/rotom/` and review that source diff in the authorized HIC working checkout. Never edit or commit the live destination as the source change. The explicitly reviewed root `AGENTS.md` may be added as a new non-secret instruction file in HIC; review only that exact path. For a new service, create and review only its exact HIC `hosts/rotom/<domain>/<service>/compose.yaml` through the registered-new-application procedure. It is not deployable until the reviewed HIA manifest and root-installed map include that exact source and destination. Stop if the HIC worktree has unrelated changes, the remote differs, the path is ignored or historical, validation fails, a literal credential is present, or the change would alter a secret, appdata, Docker/NAS persistent data, ownership boundary, or an unreviewed service contract. Do not add broad paths merely because they appear under the working tree.

#### Stage, install, verify, and recover one unit

Select one exact unit and full HIC commit from the reviewed map. The HIC source checkout, HIA manifest, and root-installed allowlist must name the same HIC revision. Keep the live `/srv/rotom/stacks` checkout at its existing path layout; do not use Git to sync it with the host-separated HIC tree.

If a reviewed HIC source revision changes, refresh only `/srv/rotom/hic-source` after confirming it is clean. Update the HIA manifest and root-installed allowlist only through their reviewed exact-revision workflow. A documentation-only HIC commit does not require repinning when the mapped deployment-file blobs remain unchanged.

**Changes Rotom**

Stage exactly one unit with the installed `tools` profile:

```bash
sudo docker compose --profile tools -f /srv/rotom/stacks/platform/ansible/compose.yaml run --rm ansible ansible-playbook /work/hia/stage-compose-bundle.yml -e compose_unit=EXACT-UNIT -e hic_source_revision=FULL-HIC-COMMIT
```

Inspect the generated bundle manifest and checksums under `/srv/rotom/appdata/platform/ansible/hic-stage/`. The staging playbook writes only beneath that stage root.

Install the exact verified bundle through the host helper:

```bash
sudo -n /usr/local/sbin/hic-compose-deploy install EXACT-UNIT FULL-HIC-COMMIT
```

Record its transaction ID. Validate each affected live Compose project with `docker compose -f EXACT-DESTINATION/compose.yaml config -q`. Verify the intended file hashes and that the prior numeric owner/group, mode, and ACL/xattr metadata remain preserved. The helper does not restart or recreate services.

If verification fails, inspect the exact destination and transaction first. Roll back only that transaction, then validate the affected Compose project again:

```bash
sudo -n /usr/local/sbin/hic-compose-deploy rollback EXACT-TRANSACTION-ID
```

Stop on a helper safety failure. Do not edit the live target directly, use Git to fast-forward `/srv/rotom/stacks`, broaden the selected unit, or run a container lifecycle command as part of this procedure.

### Register a New Docker Application and Homepage Entry

#### Outcome, scope, and authorization

Every new Docker-based application or workload deployed on Rotom has exactly one current service-domain assignment and one Homepage entry in that domain's existing Homepage section. Each independently operated application's Homepage entry renders exactly one availability indicator. Apply the all-card content, placement, and ordering rules in the [Homepage Card Standard](06-Maintenance-and-Automation.md#homepage-card-standard). This procedure adds Docker applications only; it does not silently reclassify existing workloads.

It does not authorize deployment, a container lifecycle action, persistent-data creation or migration, DNS or certificate changes, firewall changes, or a new service identity. Rotom's standing policy makes every configured `*.rotom.casa` reverse-proxy route public by default unless Jared explicitly specifies that hostname as private; no separate public-exposure approval is needed for those routes. A hostname assignment or Homepage entry still does not itself create a listener or proxy route. Follow [Update Rotom Compose Configuration](#update-rotom-compose-configuration) for reviewed RC changes and document 03 for the exact access path and any private exception.

#### Canonical inputs and read-only preflight

Select exactly one of the five current service domains: **Platform**, **Libraries**, **Hosted Websites**, **Game Servers**, or **Smart Home**. Confirm the service's purpose, required persistent data, identity/ownership boundary, Compose path, and whether it needs protected inputs before choosing the domain. Use the current domain table in section 1, the relevant subject documents, and the rendered target and Homepage Compose definitions; do not infer a domain from a historical path or an intended hostname.

Before a change, inspect the exact proposed RC target and Homepage Compose definition, then follow the Homepage Card Standard for the live card file and its existing order. For a new service, create only the reviewed exact `/srv/rotom/stacks/<domain>/<service>/compose.yaml` target. Confirm the selected domain roots are `/srv/rotom/stacks/<domain>`, `/srv/rotom/appdata/<domain>`, and, only when required, `/srv/rotom/secrets/<domain>`. Do not print protected inputs, environment files, or credentials.

Stop if no one domain clearly owns the application; the proposal would create a sixth domain; its persistence, service identity, or exposure policy is unresolved; its Homepage placement is unclear; or the RC or Homepage configuration already has an unrelated change. Resolve the decision before editing or deploying.

#### Required placement and Homepage registration

1. Assign the application to one domain and use only that domain's approved Compose, appdata, and, where necessary, secrets roots. Do not create alternate top-level service trees.
2. Treat databases, caches, exporters, and sidecars that serve one application as companion containers. Represent them through the parent application's single Homepage entry unless they are separately operated applications with their own ownership, lifecycle, and operator purpose.
3. Add one entry for each independently operated application to its matching existing Homepage section. Use the title, description, placement, and ordering rules in the [Homepage Card Standard](06-Maintenance-and-Automation.md#homepage-card-standard). Include an appropriate icon and a direct link only when an operator-facing URL exists.
4. Give each independently operated application entry exactly one availability indicator according to the Homepage Card Standard. Do not combine `siteMonitor` and Docker status or invent an endpoint.
5. For an authenticated operator-facing Web UI, complete the [new Web UI credential gate in document 07](07-Users-and-Permissions.md#provision-a-new-authenticated-web-ui) against the direct application before exposing it. Keep first-run setup restricted; a healthy container or Homepage entry is not proof of a secure login. Intentionally public websites, background-only applications, and internal companions do not need this credential gate.
6. A service-domain assignment or Homepage entry does not create an access path. After the direct endpoint and, where applicable, credential gate are verified, follow the [Caddy CLI route procedure in document 03](03-Network-and-Domains.md#add-and-verify-a-web-route-from-the-caddy-cli). The CLI-first workflow is not active until its RC source-of-truth transition passes that procedure's gate. Every configured `*.rotom.casa` route is public by default under Jared's standing policy unless he explicitly identifies that hostname as private. DNS and certificate changes, firewall changes, and private-route controls still require review under document 03.

#### Verification, recovery, and evidence

Validate the reviewed target Compose definition and the Homepage Compose definition before deployment. After the separately authorized deployment, verify the intended application state, its required persistent-data boundary, and the rendered Homepage entry in the matching section. For an authenticated Web UI, verify the document 07 credential result before route activation. Verify its application-specific availability indicator and confirm no unrelated card, section, route, or container changed.

If validation or verification fails, preserve the changed configuration and diagnostic evidence, do not remove data or invent an endpoint, and stop before broadening scope. Recover only through the owning application's separately authorized procedure or a verified recovery point. Retain the domain decision, exact RC and Homepage paths, parent/companion decision, expected card behavior, deployment authorization, and sanitized verification result.

### Audiobookshelf Upload and Playback

#### Outcome, scope, and preflight

At `https://audiobookshelf.rotom.casa`, sign in as `jwines760@gmail.com`; authenticated uploads to the **Audiobooks** library write the audio files to `/mnt/nas-libraries/audiobooks`; Audiobookshelf serves those files for playback. This procedure covers one intended book, not bulk deletion, media migration, NAS permission changes, or a new exposure policy. The built-in client uses `/audiobookshelf` internally, while visiting the hostname root loads the application.

Before a write, verify the exact active Libraries NFS source against `findmnt --fstab`, confirm that it is read/write, and check that `/mnt/nas-libraries/audiobooks` is owned by `127:5000`, mode `2770`, and writable as `libraries`. Verify the Audiobookshelf Compose bind has `create_host_path: false`, the container is running as `127:5000`, and the HTTPS route reaches its login page. Do not print passwords or tokens. Stop if the mount, source, ownership, or bind differs; use document 04 before proceeding. A missing bind source must never be replaced with a local directory.

#### Upload, verify, and recover

Sign in, select **Audiobooks**, and use Audiobookshelf's **Upload** action. Upload the whole folder for a book with multiple tracks so the files remain one book. Audiobookshelf writes under `/audiobooks/<author>/<book>` inside the container, backed by the NAS directory. Confirm the book appears in the library, its files exist on the exact NAS mount, playback streams, and listening progress saves. Indexing may take a short time after upload. The root account username is `jwines760@gmail.com`. For AI assistant sign-in, retrieve `ROTOM_AUDIOBOOKSHELF_CREDENTIALS` through the [credential workflow in document 07](07-Users-and-Permissions.md#choose-infisical-or-a-local-secret-file). A root-only local recovery copy remains at `/srv/rotom/secrets/libraries/audiobookshelf/initial-admin-password`; it is not mounted in the container. Never record either value.

If upload fails, inspect the Libraries mount and the application's sanitized logs before retrying. If a boot-time mount failure stopped the container, document 04 owns the guarded recovery helper; it recovers Audiobookshelf only after validating the exact mount and required paths, and only for a recorded mount-startup failure. If a book does not appear, inspect the exact uploaded path and use the application's targeted library scan; do not broaden NAS permissions or recreate the container to force discovery. For data recovery, document 05 owns the separate VM-local SQLite/metadata and NAS-media protection paths. Retain the title, expected and actual NAS path, mount/source state, upload and playback result, and any sanitized error. Revalidate after changes to the image, library root, NAS ownership or mount, startup helper, backup staging, or public route.

### Cancel an Active Seerr Delivery

#### Outcome, scope, and exclusions

Cancel one exact Seerr-requested delivery without touching unrelated requests or downloads. A Seerr request record, the Sonarr/Radarr media record, an active qBittorrent torrent, and its partial payload are distinct resources. Deleting a request in Seerr does not remove a media record or torrent. Seerr has no current custom integration that cascades cancellation into qBittorrent.

This procedure does not authorize a bulk queue cleanup, deletion by category, removal of a completed seeding torrent, or a new Seerr/qBittorrent automation. Deleting an active torrent and its data is destructive and requires explicit per-target authorization.

#### Canonical inputs and read-only preflight

Identify the exact title, whether it is a movie or series, the associated Seerr request, and the intended outcome: remove only the Seerr record, cancel the active download, remove the *arr media record, or delete the torrent payload. In Sonarr or Radarr, inspect **Activity → Queue** and confirm the matching item is active and belongs to that exact title. In qBittorrent, confirm the matching torrent and payload before removal. Do not select based solely on category, an approximate title, or a shared tracker name.

If Seerr shows **Remove from Sonarr** or **Remove from Radarr**, treat that as an *arr media-record action only; it is not verified as a qBittorrent cancellation path. The existing *arr entries are now configured as default servers, but no destructive post-correction removal test has been run.

#### Stop conditions

Stop if the request, *arr media record, queue item, and qBittorrent torrent cannot be matched unambiguously; if the torrent is shared with another wanted item; if the intended file-deletion outcome is unclear; or if cancelling could violate a desired seed/share policy. Do not delete an approximate match or broaden the action to a queue/category.

#### Manual cancellation

1. In Seerr, delete the exact request only after confirming that removing the Seerr record is intended. This does not stop a downstream torrent.
2. For an active torrent, in the matching Sonarr or Radarr **Activity → Queue** item, use the client-removal action. Choose the application's explicit option that removes the item from the download client; use its blocklist/no-redownload behavior when the same release must not be selected again.
3. If the explicit user-authorized outcome includes deleting the torrent payload, confirm the matching qBittorrent removal dialog specifies deletion of the torrent **and files** before confirming. If the *arr action leaves the torrent or its data behind, perform that one exact qBittorrent removal manually; do not use a bulk cleanup.
4. Remove the Sonarr/Radarr media record only when it is no longer wanted. Verify the affected queue item and torrent are gone, then confirm unrelated queue items, torrents, and library files remain.

Retain the exact title, request type, matching evidence, approved destructive scope, final Seerr/*arr/qBittorrent state, and any re-grab/blocklist result. Never retain API keys, cookies, or torrent contents.

#### Revalidation triggers

Revalidate this procedure after Seerr, Sonarr, Radarr, qBittorrent, download-client policy, categories, seed/share policy, or any future cancellation automation changes. A custom one-click Seerr-to-qBittorrent cancellation path requires separate design, security review, implementation authorization, and verification.

### Completed Media Import Contract

qBittorrentVPN downloads the `Movies` and `Shows` categories beneath `/media/torrents`. Radarr and Sonarr receive the authoritative Libraries tree read/write at `/media`, but the nested torrent bind at `/media/torrents` is intentionally read-only. Jellyfin does not ingest the torrent tree; its final library views at `/data/library/movies` and `/data/library/shows` are writable binds, while `/data/library/games` is read-only. Jellyfin watches the movie and show roots after Radarr or Sonarr imports content into `/media/movies` or `/media/shows`.

The verified qBittorrent global share-limit policy is time-based: completed torrents seed for 30 minutes and then stop. Ratio-based and inactive-seeding stopping are disabled. This window is part of the import contract, not merely a sharing preference. While qBittorrent reports a completed item as seeding, Radarr or Sonarr selects a non-destructive import and can fall back from a hardlink to a copy through the protected mount layout. If qBittorrent stops the item before the application observes completion, the application may instead select a move, then fail when it cannot delete the read-only torrent source.

When a completed torrent does not appear in Jellyfin, diagnose the chain in order: confirm the payload is a supported media file rather than an executable or other invalid content; inspect Radarr or Sonarr activity/history and import errors; verify the qBittorrent category, state, and global share limits; confirm the final file exists in the authoritative movie or show root; then inspect Jellyfin's folder watcher or library scan. Do not weaken the read-only torrent bind merely to make a failed move succeed, and never open or execute a suspicious payload. If a bad release is confirmed, remove it through qBittorrent, mark or blocklist it in the responsible application, and search for a replacement.

Seerr is the Libraries request frontend for movies and shows; it does not receive NAS media binds, replace Prowlarr, or bypass the established Radarr/Sonarr and qBittorrent import contract. When a real approved request is explicitly authorized, use this contract for diagnosis and retain the request, approval, Radarr/Sonarr, import, and Jellyfin outcomes. No live request, download, import, or Jellyfin delivery test was initiated during its deployment.

### RomM Upload and Metadata-Provider Contract

RomM receives `/mnt/nas-libraries/games` at `/romm/library` through a non-creating read-only bind. Its only writable NAS exception is the non-creating nested bind `/mnt/nas-libraries/games/roms` at `/romm/library/roms`. Browser uploads therefore write to `/mnt/nas-libraries/games/roms/<platform>/`; they must not be used as a reason to grant RomM write access to the broader `games/` tree.

RomM currently runs without a Compose user override. Files uploaded through its browser flow were observed as `root:5000`, mode `0644`; preserve that result unless a separately authorized ownership design is implemented and verified. Before changing either bind, confirm both exact NFS sources, `create_host_path: false`, and the parent/child mount modes with Compose and Docker inspection. Stop if the parent becomes writable, the child is not exactly `games/roms`, the NFS source is unavailable, or a broader access/ownership change is proposed.

The protected RomM environment contains the IGDB client ID and client secret; never print or record their values. On 2026-10-20, both variables loaded after a targeted RomM recreation and a sanitized token request succeeded. LaunchBox was already enabled; its initial metadata-store update completed successfully, and both provider health endpoints returned `true`. Metadata scans and provider updates change RomM application state and may make outbound provider requests; use the RomM administration UI deliberately and retain task results. A quick scan does not rematch existing ROMs; use the most targeted metadata scan mode appropriate to the intended result.

### Inspect the Offline Ansible CLI

Use this read-only check to inspect the retained one-off container, not to run a playbook. The Compose definition is `/srv/rotom/stacks/platform/ansible/compose.yaml`; its service contract below and the identity in [document 07](07-Users-and-Permissions.md#current-service-identities) are the inputs. Docker inspection requires appropriate local administrative access.

**Read-only**

```bash
sudo docker compose -f /srv/rotom/stacks/platform/ansible/compose.yaml config --quiet
sudo docker inspect ansible-offline --format 'status={{.State.Status}} exit={{.State.ExitCode}} user={{.Config.User}} network={{.HostConfig.NetworkMode}} readonly={{.HostConfig.ReadonlyRootfs}} image={{.Config.Image}}'
getent passwd ansible
id ansible
```

On 2026-12-29 the retained container was `exited` with exit code `0`, user `1100:1100`, network `none`, and a read-only root filesystem. An exited indicator alone does not establish that an arbitrary job succeeded; inspect that job's own result. If the container is absent or differs, preserve evidence and investigate; do not infer that it should be restarted or replaced. The separate on-demand Gateway, NAS, and PVE services and information check are described below. Rerunning the retained offline container, changing credentials or networking, provisioning additional accounts, and removing it require a separately reviewed and authorized plan. Revalidate this check when its image, identity, mounts, network, command, or lifecycle changes.

<a id="run-the-pve-ansible-information-check"></a>

### Run the Ansible Information Check

**Outcome and scope:** Run the one-host HIA health information playbook against exactly one selected target—Gateway, NAS, or PVE—with no `become`. It reports minimal OS facts, uptime from `uptime -p`, and root-filesystem capacity from `df -P -h /`; the command tasks are marked unchanged. Each command starts and automatically removes one one-off container on Rotom and creates temporary module files under the selected target account; this is not a zero-write operation. The target-side `ansible` accounts have no sudo access. Their aliases and keys are separate from the verified `ai-*` administration aliases and do not replace or expand standing AI administration access. PVE remains **PVE — Jared executes** except for an explicitly authorized task-specific check; the one-host health check was authorized for PVE, Gateway, and NAS.

**Inputs and preflight:** The reviewed RC file is `/srv/rotom/stacks/platform/ansible/compose.yaml`; it contains distinct `ansible-gateway`, `ansible-nas`, and `ansible-pve` services pinned to `ghcr.io/ansible-community/community-ee-minimal@sha256:38cc13b57bd251b48290cd00354d62bb1a54cc15e8b91f060973445bc7c75821`. The production inventory, `ansible.cfg`, and exact playbook are mounted read-only from the local `/home/ai/projects/home-infrastructure-automation` checkout of [jaredwines/home-infrastructure-automation](https://github.com/jaredwines/home-infrastructure-automation). The initial CLI checks on 2026-12-29 used HIA commit `276f8d56d9d9862ef6fa2fe87ae24706eb958773`; the expanded health checks used HIA commit `5491702dbbc3b26299d41cb8f864487e3fea5c0c`. HIA public `main` is `7af7a63cdefb6779cc2326ca14728cb9a43ba072`; the local checkout remains on its pre-existing branch at `e20993799fb0d9e9c4accc0bce777772325d3666`. Its two mounted stage inputs remain untracked locally but now match the corresponding blobs in HIA `main`; preserve the unrelated worktree state. HIA `main` now includes the stage-only HIC workflow; it did not change the information playbook, whose SHA-256 remains `d772404fab9bf37ff0735cfcdd562ea6aabe903c81c89dbd1b8d23a375cb3e3a`. HIA's recovery and full Compose deployment entry points fail closed; the stage-only HIC playbook writes only under `/work/stage`. HIC is public repository ID `1427692148`, with `main` at `b3792456b9218072a1e765e17d9b4b0f2e4b5403`; its host-separated source layout and exact 28-file map are merged, only `platform/ansible/compose.yaml` is installed, and HIA's full deployment playbook remains fail-closed. Existing Semaphore templates still select the information playbook; tasks 5–7 were verified on HIA `main` `3b3c29ab256117fd32031008b025b4457fac620c` before PR #3 merged, and no later Semaphore task was run. The stage-only workflow is not connected to Semaphore. No Compose mount change was needed because the existing read-only bind already targets this playbook path. `ansible.cfg` requires host-key checking and disables TTY requests; the PVE target-specific key now also has OpenSSH `restrict`, verified 2026-12-30. Docker's standard `bridge` permits outbound connectivity beyond the selected target; inventory and `--limit` are not a firewall. Inspect the actual file and re-review changes before use; a hash by itself is not authorization or a recovery copy. Verify the selected identity, mount metadata, host trust, and Docker health against [document 07](07-Users-and-Permissions.md#current-service-identities) without displaying key or host-key material.

**Read-only**

```bash
sudo docker compose -f /srv/rotom/stacks/platform/ansible/compose.yaml config --quiet
sha256sum /home/ai/projects/home-infrastructure-automation/playbooks/collect-system-information.yml
sudo stat -c '%n %u:%g %a' /srv/rotom/secrets/platform/ansible /srv/rotom/secrets/platform/ansible/id_ed25519_ansible_rotom_to_ansible_pve /srv/rotom/secrets/platform/ansible/id_ed25519_ansible_rotom_to_ansible_gateway /srv/rotom/secrets/platform/ansible/id_ed25519_ansible_rotom_to_ansible_nas /srv/rotom/appdata/platform/ansible/pve-known-hosts /srv/rotom/appdata/platform/ansible/pve-ssh-config /srv/rotom/appdata/platform/ansible/gateway-known-hosts /srv/rotom/appdata/platform/ansible/gateway-ssh-config /srv/rotom/appdata/platform/ansible/nas-known-hosts /srv/rotom/appdata/platform/ansible/nas-ssh-config
```

**Stop conditions:** Stop if the selected target or PVE executor is not authorized, the playbook has not been reviewed, its one-host assertion or `become` setting changed, the account or file metadata differs, Compose validation fails, or key trust/SSH policy is unexpected. Do not disable host-key checking, substitute `ai` or personal credentials, grant sudo, use a proxy, or broaden access to make the check pass.

Each command executes a module and creates temporary files on the selected target. Run only one command at a time after the above preflight. The Gateway and NAS commands were separately authorized for this task; do not infer authorization for other playbooks or host changes from this information check.

**Changes Rotom**

```bash
sudo docker compose -p ansible-gateway -f /srv/rotom/stacks/platform/ansible/compose.yaml \
  run --rm -T --no-deps ansible-gateway ansible-playbook --limit gateway \
  /work/collect-system-information.yml

sudo docker compose -p ansible-nas -f /srv/rotom/stacks/platform/ansible/compose.yaml \
  run --rm -T --no-deps ansible-nas ansible-playbook --limit nas \
  /work/collect-system-information.yml
```

The PVE command is **PVE — authorized operator**:

```bash
sudo docker compose -p ansible-pve -f /srv/rotom/stacks/platform/ansible/compose.yaml \
  run --rm -T --no-deps ansible-pve ansible-playbook --limit pve \
  /work/collect-system-information.yml
```

**Verification and recovery:** On 2026-12-29 the strict, key-only initial checks returned `ansible` and the expected hosts `Cloud-Gateway-Ultra`, `UNAS-2`, and `pve`; the reported systems were Debian 13.7 on Gateway and Debian 13.8 on NAS and PVE. The expanded health playbook then ran in order PVE, Gateway, NAS. Each run reported six successful tasks, `changed=0`, `unreachable=0`, and `failed=0`; a strict SSH check found zero entries in each target account's Ansible temporary-module directory after the run. On 2026-12-30 PVE's single Ansible `authorized_keys` entry was updated to include `restrict`; `sshd -t` passed, and the PVE one-host information check again reported six successful tasks, `changed=0`, `unreachable=0`, and `failed=0`, with zero remaining Ansible temporary directories. The exact previous file is retained at `/root/rollback/2026-12-30-ansible-pve/authorized_keys.before`, root-owned mode `0600` in a root-owned mode `0700` directory. Restore only under a reviewed recovery action, set the file back to `ansible:ansible` mode `0600`, validate with `sshd -t`, and retest the key-only Ansible check. `--rm` removes each one-off container and its Docker logs: retain necessary output securely and avoid storing secrets. The separate retained `ansible-offline` is not a job result; its Homepage status reports only that container. Gateway and NAS account persistence across reboot or UniFi firmware updates remains unverified. No independent backup or restore of the three Rotom runtime keys is verified; if one is lost, an authorized administrator must review targeted rekeying through the independent host administration path. NAS's exact prior allowlist file is preserved at `/root/rollback/2026-12-29-ansible-nas/20-local-access.conf-before`; restore only under a reviewed recovery action, validate `sshd -t`, and reload the service. On failure, stop and preserve sanitized evidence; do not broaden access or remove unrelated accounts, keys, containers, or data. Revalidate after any playbook, identity, key, trust, mount, image, network, or lifecycle change.

### Use Semaphore UI for the Ansible Information Check

**Outcome and scope:** Start only one saved Gateway, NAS, or PVE manual template for `playbooks/collect-system-information.yml`. This UI is an additional entry point for the existing one-host information check; the pinned CLI workflow remains available. The target-side `ansible` accounts have no sudo access. A template's fixed limit is a guard against accidental broad targeting, not network isolation or a permission boundary against a Semaphore administrator.

**Inputs and preflight:** The service and exact mounts are listed in [Current Service Contracts](#2-current-service-contracts). The direct UI listener is `http://127.0.0.1:3005` on Rotom; the public URL is `https://ansible.rotom.casa`, also linked from Homepage. Review the current HIA `main` branch, production inventory, `ansible.cfg`, exact playbook, matching inventory host, account, and SSH policy before each task. The project uses the public HIA repository; a public repository and one-host inventory do not make code immutable. The app-specific administrator credential is `ROTOM_SEMAPHORE_ADMIN_CREDENTIALS` in Infisical; follow document 07 and never put the password into Compose, task arguments, or a recorded terminal command. Semaphore's administrator can edit templates and run arbitrary code with all credentials and network access available to the service. Keep administrator access limited to the authorized operator and run only reviewed repository code.

**Stop conditions:** Do not start a task if sign-in, the HIA revision, the selected template, production inventory, playbook, exact one-host limit, target account, strict host trust, or cleanup behavior is unexpected. Do not edit a template to make a failed task pass, add another repository or key, enable prompts or schedules, expand the limit, or use `become`. PVE remains task-specific; access to a PVE template is not general PVE authorization. If the UI is unreachable, diagnose the direct Semaphore listener and Caddy route separately before starting a task.

**Changes Rotom**

1. From Rotom, open `http://127.0.0.1:3005` and sign in with the verified administrator account.
2. In the existing project, select exactly `Gateway`, `NAS`, or `PVE` and its matching saved template. Do not change repository, branch, inventory, playbook, or arguments.
3. Start only that task. Wait for completion and inspect its saved output; do not start another host until the first result and target-side temporary-file cleanup have been checked.

The three templates use fixed CLI `--limit` arguments because Semaphore v2.20.26 did not pass the template-native `task_params.limit` into Ansible. The initial test with a blank limit failed; all supported templates were corrected and then verified. Do not remove the fixed CLI arguments.

**Verification and recovery:** On 2026-12-29, the corrected PVE, Gateway, and NAS tasks (Semaphore task IDs 2, 3, and 4) each completed successfully with three successful tasks, `changed=0`, `unreachable=0`, and `failed=0`. A strict SSH cleanup check found no remaining Ansible temporary directories on any target. On 2026-12-30, after Semaphore TOTP and recovery were disabled, public password login succeeded and task IDs 5 (PVE), 6 (Gateway), and 7 (NAS) each completed against HIA `main` at `3b3c29ab256117fd32031008b025b4457fac620c`. Each task reported six successful tasks, `changed=0`, `unreachable=0`, and `failed=0`; the selected host matched the one-target group and no target-side Ansible temporary entries remained. These checks predate HIA PR #3's merge at `7af7a63cdefb6779cc2326ca14728cb9a43ba072`; no Semaphore task has run since that merge. The three templates still referenced the `HIA Production Inventory` file `inventories/production.yml`, the reviewed playbook, and their fixed `--limit` arguments. Task ID 1 records the earlier blank-limit failure and is retained as task history. If a later run fails or reports an unexpected host or limit, preserve the sanitized task output and stop; do not retry with broader arguments or alternate credentials. App authentication does not establish the public route: CaddyUI authentication is still required by document 03 before route creation.

## Current Reference

<a id="1-current-docker-runtime-and-deployment-state"></a>

### Current Docker Runtime and Deployment State

**Evidence date:** 2026-11-10 for the baseline runtime count; Audiobookshelf addition and Master Interview retirement verified 2026-12-07; stopped-container dates verified 2026-12-08.

The reviewed deployment had 22 Compose definitions on 2026-11-10, 23 after the 2026-12-04 Master Interview addition, and 24 after the 2026-12-07 Audiobookshelf addition; Master Interview retirement later that day left 23. Replacing legacy proxy with Caddy preserved 23; adding Infisical raised the total to 24, and adding Ansible CLI raised it to 25 on 2026-12-29. Semaphore UI was added to that same Ansible Compose definition; it did not add another Compose definition. The 2026-11-10 observed runtime had 29 containers total, 26 running, 22 networks including Docker defaults, 14 volumes, and 22 unique image IDs. Seerr added one healthy Libraries container at that baseline; Audiobookshelf is the newer Libraries service. All three were stopped at the 2026-10-20 observation. Palworld Jared later restarted and last exited on 2026-10-29 13:17 PDT; Palworld Fran and Jared Wines last exited on 2026-10-20 18:02 and 18:01 PDT respectively (Docker inspection, 2026-12-08). The unused `arcane-backups` and `arcane-rustic-cache` volumes were created on 2026-10-21 and are not mounted by Arcane. The observed 14-volume inventory conflicts with the prior two-named-volume record and requires a separately authorized ownership/desired-state review; do not delete, recreate, or assign ownership to a volume merely to reconcile documentation.

| Domain | Compose definitions | Supported services |
|---|---:|---|
| Platform | 10 | Caddy with CaddyUI, Homepage with Glances, Arcane, Command Center, Cloudflare DDNS, Infisical, Rotom Support, Seafile, Sambee, Ansible CLI and Semaphore UI |
| Libraries | 9 | Jellyfin, Radarr, Sonarr, Prowlarr, qBittorrentVPN, RomM, Paperless, Seerr, Audiobookshelf |
| Hosted Websites | 2 | Aloha Millworks, Jared Wines |
| Game Servers | 2 | Palworld Jared, Palworld Fran |
| Smart Home | 2 | Home Assistant, Homebridge |

The runtime uses local Docker root `/var/lib/docker`. Supported mutable state is under `/srv/rotom/appdata/<domain>`; protected inputs are under `/srv/rotom/secrets/<domain>`; declarative Compose definitions are under `/srv/rotom/stacks/<domain>`. The nested `/srv/rotom/stacks` Git repository retains only the reviewed non-secret definitions and necessary support files; see the update procedure above.

Master Interview was retired on 2026-12-07. Its RC definition, container, image, network, local appdata and secrets, Homepage entry, and loopback listener are absent. RC commit `0797c68` records the reviewed removal. Do not recreate it from older Git or backup history.

<a id="2-current-service-contracts"></a>

### Current Service Contracts

| Service | Status | Important contract |
|---|---|---|
| Ansible CLI | Offline version check, one-host Gateway/NAS/PVE information checks, and isolated one-unit staging | `/srv/rotom/stacks/platform/ansible/compose.yaml`; deployed file SHA-256 `b0211fd21e75b2d0d89a3133103457b45ca043342a4afd43ebe7bd8f21e24d4e`. Pinned `ghcr.io/ansible-community/community-ee-minimal@sha256:38cc13b57bd251b48290cd00354d62bb1a54cc15e8b91f060973445bc7c75821`; UID:GID `1100:1100`, read-only root and synthetic passwd bind. The retained `ansible-offline` uses network `none`, has no credentials, and exited successfully after `ansible --version`. Separate `ansible-gateway`, `ansible-nas`, and `ansible-pve` services mount one target-specific key, host trust file, SSH config, production inventory, `ansible.cfg`, and exact information playbook read-only; each uses Docker's standard bridge with unrestricted outbound connectivity. Their expanded information checks each passed with six successful tasks and zero changes on 2026-12-29. The on-demand `tools` profile adds a stage-only `ansible` service: HIC source is read-only at `/work/hic`, stage root is read-write at `/work/stage`, and HIA playbook and manifest are read-only under `/work/hia`; it runs with no network, read-only root, dropped capabilities, and no Docker socket. HIA `main` is `7af7a63cdefb6779cc2326ca14728cb9a43ba072`; HIC source and allowlist remain pinned to `1944f6277c355fb44ab61772a5fc92d86cb0d999`. Only `platform/ansible` has been installed from the map. No other mapped unit or Semaphore staging task is installed. Gateway, NAS, and PVE Ansible service keys use OpenSSH `restrict`; PVE's host-wide SSH policy remains unchanged. `ansible.cfg` disables TTY requests. No Docker socket or host ports. Ansible Core 2.22.1; image maintainers advise against production use. [Offline inspection](#inspect-the-offline-ansible-cli); [information check](#run-the-ansible-information-check); [Semaphore UI](#use-semaphore-ui-for-the-ansible-information-check); [identity](07-Users-and-Permissions.md#current-service-identities); [Homepage](06-Maintenance-and-Automation.md#homepage-card-standard). |
| Semaphore UI | Supported active; public HTTPS through Caddy, loopback-only direct listener | Same Compose file; pinned `semaphoreui/semaphore@sha256:354676eb4ccf7e0cf136a68bbe59d1bce1dce63d286af84cb212177eecb6e33e` (v2.20.26, bundled Ansible Core 2.20.12); UID:GID `1100:1100`, Platform group GID `5002`, standard Docker bridge, and `127.0.0.1:3005:3000`. Public URL `https://ansible.rotom.casa` is served by Caddy and linked from the Homepage `Semaphore UI` card. Read-only root, dropped capabilities, no-new-privileges, bounded `/tmp`, no Docker socket. Persistent SQLite data is `/srv/rotom/appdata/platform/ansible/semaphore`; protected config is `/srv/rotom/secrets/platform/ansible/semaphore-config`. It uses the same read-only host identity map, HIA config, strict SSH configuration and known-host records, and the three existing target keys mounted read-only. One project has three manual templates for the existing system-information playbook, fixed to one matching production host with non-overridable `--limit`; no branch/inventory/limit/argument prompts, schedules, automatic runs, or webhooks. Task IDs 2–4 succeeded on HIA commit `276f8d56d9d9862ef6fa2fe87ae24706eb958773`; current HIA public `main` is `7af7a63cdefb6779cc2326ca14728cb9a43ba072`, with the active local information playbook still at SHA-256 `d772404fab9bf37ff0735cfcdd562ea6aabe903c81c89dbd1b8d23a375cb3e3a`. HIA PR #3 is merged and not connected to Semaphore; its separate stage-only workflow has no Semaphore template. After the TOTP change, tasks 5–7 passed on HIA `main` `3b3c29ab256117fd32031008b025b4457fac620c` with six successful tasks and zero changes, unreachable hosts, or failures; those checks predate the merge. The server administrator can edit templates and run code with the service's key/network access; restrict administrator access and run reviewed HIA code only. The administrator login uses the approved Primary tier and is recorded in Infisical under `ROTOM_SEMAPHORE_ADMIN_CREDENTIALS`; encryption material is under the protected service config. Semaphore TOTP and recovery are disabled in RC. Trusted HTTPS `200` and HTTP `308` passed from Rotom; HTTPS `200` also passed from three off-network nodes in Germany, India, and Poland after the TOTP setting change on 2026-12-30 ([check report](https://check-host.net/check-report/64f9f34fkb14)). [Semaphore procedure](#use-semaphore-ui-for-the-ansible-information-check); [route](03-Network-and-Domains.md#2-current-access-paths); [identity](07-Users-and-Permissions.md#current-service-identities); [backup limits](05-Backup-and-Restore.md#2-rotom-restic-backup). |
| Homepage and Glances | Supported active pair | One Compose file at `/srv/rotom/stacks/platform/homepage/compose.yaml`; Homepage explicitly uses LAN DNS `192.168.1.1` for reliable resolution of its monitored `*.rotom.casa` routes; Glances has no host listener |
| Caddy and CaddyUI | Supported active service; Codex route operations use the Caddy CLI and loopback admin API; CaddyUI is for human inspection | `/srv/rotom/stacks/platform/caddy/compose.yaml`; host networking; full RC source `/srv/rotom/stacks/platform/caddy/caddy.json` is mounted read-only at `/etc/caddy/caddy.json`, and Caddy starts with `caddy run --config /etc/caddy/caddy.json`. The protected Cloudflare token file is mounted read-only at `/run/secrets/cloudflare_api_token` and exported as `CF_API_TOKEN` only by the container startup command. Caddy image `applegater/caddyui-caddy:v2.69.12` binds ports 80/443; CaddyUI image `applegater/caddyui:v2.71.0` listens on `127.0.0.1:19081` with ingest on `127.0.0.1:19019`; Caddy admin API remains loopback-only at `127.0.0.1:2019`. **Verified 2026-12-30:** `CADDYUI_SYNC_ON_START="0"`; Caddy and CaddyUI were running, Caddy was healthy, and both restart counts were zero. Caddy CLI validation passed with the protected token read from its mounted file. Live admin API inspection confirmed the Semaphore host matcher and upstream. CaddyUI's `CADDYFILE_PATH` mount still supplies snippet definitions only. Caddy has a non-creating read-only `/mnt/nas-libraries/games` bind for RomM delivery. A boot-time mount failure can leave Caddy exited despite its `unless-stopped` restart policy; document 04 owns its scoped NAS recovery. Persistent data is under `/srv/rotom/appdata/platform/caddy` and `/srv/rotom/appdata/platform/caddyui`. CaddyUI requires sign-in; global TOTP enforcement is off and per-user TOTP remains optional. Its managed wildcard certificate uses Cloudflare DNS-01; credentials remain protected outside RC/RS. Caddy's custom log writer still reports an unresolved `caddyui` hostname lookup error at startup; it is non-fatal to the validated route. Retired proxy appdata and Caddy mounts to it have been removed; the pre-cutover Restic snapshot is the recovery copy. |
| Infisical | Supported active service; bounded isolated recovery verified | `platform/infisical/compose.yaml`; pinned Infisical v0.167.23, PostgreSQL 14.20, and Redis 7.4.6; private Compose network and loopback-only `127.0.0.1:8871:8080`. Database and cache state are under `/srv/rotom/appdata/platform/infisical`; protected backend and bootstrap files are under `/srv/rotom/secrets/platform/infisical`. Its public HTTPS route is `https://secrets.rotom.casa`; Homepage has one HTTPS site monitor. The `prod` environment contains 17 copied Rotom credentials. Jared's 2026-12-08 cellular screenshot supports signed-in access to the organization overview; [document 03](03-Network-and-Domains.md#2-current-access-paths) owns external-access evidence. A scoped isolated restore from Restic snapshot `7be18512` booted the restored app against restored PostgreSQL and Redis and returned health `200`; [document 05](05-Backup-and-Restore.md#6-recovery-critical-historical-evidence) owns the recovery result and limits. Authenticated behavior of the restored app remains untested. |
| Arcane | Supported active service | Canonical URL `https://arcane.rotom.casa`; zero registered Projects. It has writable appdata and Docker socket, read-only Platform secrets, and no host Compose-directory bind or `PROJECTS_DIRECTORY`; this removes Projects UI access to Compose files but Docker-socket control remains root-equivalent. |
| Command Center | Supported active service | Compose path `/srv/rotom/stacks/platform/command-center/compose.yaml`; immutable linux/amd64 image digest `sha256:6f31d2117647d1db593ea1cbd9f5cb9cf2128c93014faf23c77a746fb3d3df01`; container UID `10001`; loopback-only `127.0.0.1:8790:8787`; writable appdata with `library.db` in WAL mode under `/srv/rotom/appdata/platform/command-center` and the exact read-only password-file bind `/srv/rotom/secrets/platform/command-center/password` only; no Docker socket, NAS, Platform-wide secret, or optional AI-provider access. |
| Cloudflare DDNS | Supported active service | Outbound-only DNS updater; explicit container DNS `192.168.1.1`; protected token remains under Platform secrets |
| Seafile | Supported active service | `https://cloud.rotom.casa`; `platform/seafile/compose.yaml`; Seafile, MariaDB, and Redis use VM-local state except `/mnt/nas-cloud/seafile-data`, which is a non-creating NAS bind. `rotom-seafile.service` first activates that existing automount with a read-only directory check, then runs an exact-source, sentinel, and writable-mount guard. Guard failure retries every 30 seconds for up to 15 minutes. |
| Sambee | Supported active service | `platform/sambee/compose.yaml`; pinned image digest `sha256:6eba5da21ec64c4a0b9649645aaeae4f3f9d74d56787c2df5c67c019f8dac70e`; container UID:GID `1000:1000`; loopback-only `127.0.0.1:8010:8000`; writable local appdata only, with its application database under `/srv/rotom/appdata/platform/sambee/data` and no NAS bind or Docker socket. Remote SMB connections are application-managed rather than host mounts. Its SQLite database is staged consistently by Rotom Restic Backup. A read-only persisted asset override forces Sambee's built-in buffered browser-upload fallback; revalidate it before changing the image. |
| Seerr | Supported active service | `libraries/seerr/compose.yaml`; pinned image `ghcr.io/seerr-team/seerr:v3.5.1@sha256:d8fab675b55ad293ded98fd71efcfd46054cbad9746534ae1cc4794a88c0b3be`; image identity UID:GID `1000:1000`; loopback-only `127.0.0.1:5055:5055`; writable VM-local configuration at `/srv/rotom/appdata/libraries/seerr/config`; no NAS bind, Docker socket, privileged mode, or host secret mount. It links to Jellyfin at `http://192.168.1.69:8096` and its public Jellyfin route is `https://jellyfin.rotom.casa`. Its existing Sonarr and Radarr entries are their respective default servers. The sole current Seerr account is an owner, so its requests auto-approve; a separate non-admin requester account is required for a manual-approval queue. |
| Audiobookshelf | Supported active service | `libraries/audiobookshelf/compose.yaml`; pinned `ghcr.io/advplyr/audiobookshelf:2.38.0@sha256:60064c23f32fd9099fd39e82c5132c51701d1221135bbca04cd099b589e1edc3`; UID:GID `127:5000`; loopback-only `127.0.0.1:13378:80`; VM-local `/config` and `/metadata` under `/srv/rotom/appdata/libraries/audiobookshelf`; writable non-creating NAS bind `/mnt/nas-libraries/audiobooks` at `/audiobooks`. The Audiobooks library points to `/audiobooks`. Public HTTPS uses Caddy; Homepage has one HTTPS site monitor. The root account username is `jwines760@gmail.com`; its current password is in a root-only host file under `/srv/rotom/secrets/libraries/audiobookshelf`; no secret is mounted in the container. |
| Rotom Support | Supported active service | Read-only generated site from `/srv/rotom/{stacks,appdata}/platform/mkdocs-rr`; `mkdocs-rr` retains the loopback listener `127.0.0.1:8082` |
| Aloha Millworks | Supported active site | Host publication `7778:80` |
| Jared Wines | Supported active service, verified 2026-12-13 | Nginx serves the read-only VM-local checkout `/srv/rotom/appdata/hosted-websites/jaredwines.com` from `git@github.com:jaredwines/jaredwines.com.git`; loopback-only `127.0.0.1:7777:80`; public HTTPS via Caddy. The container was running with zero restarts and returned direct `200`; the former disabled legacy proxy record was not migrated and remains historical evidence. |
| Libraries applications | Supported active services | Authoritative NAS payload under `/mnt/nas-libraries`; media sources are root-level `games/`, `movies/`, and `shows/`; non-creating binds protect every direct source |
| RomM | Supported active service | Parent game-library bind is read-only; only the nested ROM tree is writable for browser uploads. Protected IGDB variables are present without recording values; IGDB and LaunchBox provider health are verified. |
| Paperless | Supported active service | VM-local database/configuration plus `/mnt/nas-libraries/documents/paperless` media |
| Prowlarr | Supported active service | Explicit container DNS `192.168.1.1` prevents the Docker boot-time resolver race; it supplies the configured Sonarr/Radarr indexers |
| qBittorrentVPN | Supported active service | Libraries torrent/sentinel contract and WireGuard; completed torrents seed for 30 minutes before stopping, with ratio and inactivity stopping disabled; UI/control listener remains at `127.0.0.1:8080` for Caddy and is additionally published at `192.168.1.69:8080` for Sonarr/Radarr |
| Palworld Jared and Fran | Supported services; observed stopped | VM-local state and UDP publications unchanged; Fran last exited on 2026-10-20 18:02 PDT and Jared on 2026-10-29 13:17 PDT, both with code `143` (verified 2026-12-08); Compose restart policy remains `unless-stopped` |
| Home Assistant and Homebridge | Supported active services | VM-local state under Smart Home appdata; host networking retained for discovery; each Compose file explicitly uses DNS `192.168.1.1` |

Container state is time-sensitive. Inspect the exact service and use its applicable task route above rather than relying on an evidence-date count. The website recovery procedure does not cover general application or database recovery.

**Seafile application setting — evidence dated 2026-12-07:** The persistent Seahub configuration enables `ENABLE_GET_AUTH_TOKEN_BY_SESSION`; the setting was checked and the Seafile container restarted healthy. The authenticated profile page was not independently checked. The separate client/sync observations belong to [document 06](06-Maintenance-and-Automation.md).

Home Assistant's ZHA integration is configured for a ConBee II at `/dev/ttyACM0`. PVE VM 100 has USB passthrough for vendor/product `1cf1:0030`, configured by Jared. After the 2026-10-16 PVE reboot, the device was visible on Rotom and in the Home Assistant container. The numbered device path can change, and individual Zigbee device operation was not verified. Historical ConBee disconnection during PVE stability testing did not establish the cause of earlier resets; monitor PVE stability after reconnection.

For a ZHA missing-device error, check the device on Rotom and inside Home Assistant before changing configuration. If absent on Rotom, Jared must inspect the physical adapter and PVE passthrough. If present on Rotom but absent in the container, assess container startup timing and the existing Compose configuration before any targeted recovery. Preserve Zigbee state and avoid replacing the coordinator or resetting its network as a diagnostic step.

<a id="3-docker-networking"></a>

### Docker Networking

Active workloads use private Compose-created networks, documented host networking, or host/loopback listeners. The former shared external bridges `rotom-proxy`, `rotom-arr`, and `rotom-monitoring` are not referenced by active Compose definitions.

Homepage reaches Glances through service DNS on their private Compose network. Caddy remains host-networked and reaches supported upstreams through documented host or loopback listeners. Prowlarr, Radarr, Sonarr, and qBittorrentVPN do not require a cross-project shared Docker bridge.

Homepage resolves `command-center.rotom.casa` to local Caddy through its Compose `extra_hosts` entry. Command Center has its own private default network and no cross-project Docker dependency. Its persistence and secret-mount contract is recorded in the service table above.

Homepage resolves `files.rotom.casa` to local Caddy through its Compose `extra_hosts` entry. Sambee has its own private default network; its application persistence and SMB contract is recorded in the service table above.

Homepage availability policy and the documented Seerr Docker-only choice belong to the [Homepage Card Standard and monitoring reference in document 06](06-Maintenance-and-Automation.md#homepage-card-standard).

<a id="4-nas-backed-container-safety"></a>

### NAS-Backed Container Safety

The qBittorrent media guard accepts an NFS or NFSv4 filesystem and requires the Libraries readiness sentinel. On 2026-12-18, the guard check and qBittorrent web endpoint passed after the NFSv4.1 cutover.

The scoped recovery helper validates the exact configured `/mnt/nas-libraries` NFS source, all required library paths (including Audiobookshelf storage), and the qBittorrent readiness sentinel before considering container recovery. [Document 04](04-NAS-and-Storage.md#diagnose-and-recover-a-configured-nas-mount) owns the current exact path list and helper entry conditions. It may recover only supported NAS-dependent containers with an eligible restart policy and a recorded NAS/mount startup-failure signature. It leaves running and intentionally stopped containers unchanged.

Seafile has an independent fail-closed boot contract. On 2026-11-08, the Cloud automount failed during boot before `RequiresMountsFor` allowed the service to run, so a retry policy on the service alone could not recover it. The corrected unit uses a read-only preflight of `/mnt/nas-cloud/seafile-data` to activate the existing automount before the guard; it then checks the exact source, readiness sentinel, data directory, and a disposable write probe. A guard failure retries every 30 seconds, bounded to 30 attempts over 15 minutes. The successful post-change reboot mounted the exact Cloud NFSv3 export read/write and started healthy Seafile, MariaDB, and Redis containers; direct and local-SNI checks returned `302`. On 2026-12-18, the guard was updated to expect `192.168.1.70:/Cloud` and accept `nfs4` while keeping the exact source, read/write, sentinel and write-probe checks. Seafile became healthy and returned HTTP 302 after the cutover. Do not bypass the unit with `docker start` or `docker compose up`; inspect the Cloud mount through [04 — NAS and Storage](04-NAS-and-Storage.md#diagnose-and-recover-a-configured-nas-mount), then use `systemctl status rotom-seafile.service` and allow its bounded retry to operate. The guard proves safe startup refusal; it is not a runtime NAS-loss recovery mechanism.

Do not recreate a missing bind source as a local directory. Stop if an expected path is not the documented NFS filesystem or if the source, ownership, mode, Compose definition, or recovery intent differs.

<a id="6-reconstruction-critical-information"></a>

### Reconstruction-Critical Information

- Preserve numeric service identities and ownership contracts from document 07.
- Preserve the exact current NFS sources and mountpoints from document 04.
- Preserve non-creating NAS binds, qBittorrent sentinel checks, and current container restart policy.
- Preserve the Caddy configuration, pre-cutover Restic recovery snapshot, Home Assistant/Homebridge state, both Palworld worlds, Paperless VM-local state, and authoritative NAS payload.
- Preserve Sambee's loopback-only listener, local appdata/secrets boundary, consistent SQLite staging, and read-only upload-compatibility override; revalidate the override against any new Sambee image before deployment.
- Preserve Seerr's pinned image, loopback-only listener, rootless image identity, VM-local configuration boundary, and no-NAS/no-Docker-socket/no-secret-mount contract. Preserve its Sonarr/Radarr default-server selection. Its sole owner account auto-approves requests, so a separate non-admin requester account is required before claiming manual approval.
- Do not place secret values in Compose files or the RS.
- Use a selected, verified backup or snapshot rather than reconstructing a retired service from historical prose.

<a id="7-outstanding-needs-verification"></a>

## Outstanding / Needs Verification

- Arcane deliberately has zero registered Projects and no access to host Compose directories. Its Docker socket remains root-equivalent. On 2026-12-08, its authenticated settings API and read-only database inspection both reported image event watching and project-symlink following disabled; document 06 owns the settings detail. Resolve the desired state and verify actual behavior before treating the historical differences as a functional failure or changing settings.
- Determine the desired state of the three intentionally stopped containers (Palworld Jared last exited 2026-10-29; the other two last exited 2026-10-20) and the two unused Arcane-created volumes from 2026-10-21 before changing them.
- The Sambee browser-asset override is version-specific; validate the upstream browser uploader and either retain, update, or remove the override as part of every Sambee image update.
- Seerr's owner-account auto-approval is verified. A separate non-admin requester account, manual-approval queue, destructive cancellation flow, and end-to-end request/import/Jellyfin delivery behavior remain unverified; do not infer them from the healthy container, route, or library match.

## Historical and Retired Material

<a id="5-retired-services-and-deployment-material"></a>

### Retired Services and Deployment Material

Uptime Kuma, Syncthing, Gamarr, JDownloader, the qBittorrent Games importer, Igir automation, and the browser-upload bridge are retired. Their former Compose/appdata roots and dedicated listeners are absent. Do not redeploy them from repository history or dated change-log entries.

Nextcloud AIO is retired as of 2026-11-08. Its tracked RC Compose project, AIO runtime and networks, loopback listeners, Homepage card, and two NFS automount contracts are absent. legacy proxy host `29` was reassigned to Seafile; do not redeploy Nextcloud or delete its retained NAS payload, Borg repository, or eight named volumes without separate destructive authorization.

The former standalone Glances stack is retired, but Glances itself is current as the second service in Homepage's Compose file.

The former Downloader, Documents, Filesync, singular Library, Infra, Media, Web, Gameserver, and Smarthome deployment roots are historical names. Current roots use the five domains in the runtime reference.

The local `/srv/rotom/backup-staging` root is absent. Historical statements about fast local rollback archives below that path do not establish current availability; use document 05 to select and verify a retained recovery point.

**Superseded Command Center monitoring restriction:** The former Homepage `172.18.0.2` IP exception belonged to the retired proxy access-list configuration. The 2026-12-07 Caddy change removed the Command Center IP restriction and unused access lists; current access and local hostname resolution are recorded in [document 03](03-Network-and-Domains.md#3-current-listener-and-docker-network-model). Do not recreate that historical exception as a current requirement.

<a id="8-related-documentation"></a>

## Related Documentation

- [03 — Network and Domains](03-Network-and-Domains.md)
- [04 — NAS and Storage](04-NAS-and-Storage.md)
- [05 — Backup and Restore](05-Backup-and-Restore.md)
- [06 — Maintenance and Automation](06-Maintenance-and-Automation.md)
- [07 — Users and Permissions](07-Users-and-Permissions.md)

## Maintenance and Revalidation Triggers

Follow the canonical [Runbook-First Maintenance Standard](00-Rotom-Change-Log.md#runbook-first-maintenance-standard). Revalidate this document after a Compose path, container, image policy, service identity, bind source, listener, network, restart policy, healthcheck, recovery rule, qBittorrent share limit, completed-download handling rule, Homepage application section or registration contract, supported deployment, Caddy startup source, or route-ownership workflow changes. For HIC staging, also revalidate after a HIC/HIA source revision, deployment-map/helper change, profile or mount change, or change to either locally mounted HIA stage input.
