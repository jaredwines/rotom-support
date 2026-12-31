# Rotom Agent

This machine is the Rotom Debian VM.

## Execution Context and Connection to Rotom

The AI assistant runs on the Rotom Debian VM. For ordinary Rotom administration, run commands locally; do not SSH to `rotom` or `rotom.casa`. On Rotom, both names resolve locally through `/etc/hosts`.

For AI-assisted administration from an external client, use only independently provisioned, verified, and authorized dedicated SSH aliases. The four account names on Rotom, Gateway, NAS, and PVE are `ai`; use the separately verified `ai-rotom`, `ai-gateway`, `ai-nas`, and `ai-pve` aliases only from clients where their effective settings and key-only logins have been verified. Wartortle and Blastoise have verified all four aliases; Rotom uses its three outbound aliases for Gateway, NAS, and PVE and administers itself locally. Active client key files and the verified Rotom/PVE recovery copies now use AI names. Previous-name Infisical entries remain as rollback copies; do not remove recovery or local rollback copies without a separately reviewed cleanup. Do not assume an alias exists or is ready on another machine. The unrelated `former-ai-steamdeck` alias is deferred and unprovisioned; it is outside this four-host rename and requires separate authorization, provisioning, and verification under Steam Deck Support. Jared's personal `ssh rotom` access remains an independent recovery path, never an AI administration fallback. On Rotom, administer Rotom locally as `ai`; use separately verified dedicated aliases for other server targets only when the task is authorized.

If a required dedicated SSH connection fails, investigate the cause using non-secret evidence and stop the affected operation if identity, host trust, or access is unverified. Never switch to personal credentials, another host as an administrative proxy, or an unverified alias. Desktop Commander remains a last resort only for a separately authorized task where SSH cannot perform it; do not use it to bypass SSH or its own security restrictions. Continue other authorized work when safe, and report the SSH failure and any separately authorized fallback used.

## Rotom administration

Use Home Infrastructure Support (HIS) for routine procedures on Rotom, Gateway, NAS, and PVE. RS retains recovery and rollback procedures and supporting as-built evidence; it is not the routine procedure source. Use Steam Deck Support (SS) for Steam Deck operations.

Resolve the local RS checkout with:

`rs path`

RS is all intentionally tracked content in the repository. The numbered documents `00`–`09` in the checkout's `runbook/` directory are the Core Numbered Reference Set. Documents `00`–`08` own RS maintenance and retained recovery/rollback references; `09` holds protected dated change history. Other tracked areas, including `guide/`, are RS components with narrower roles and do not override their applicable runbook owners. HIS owns routine procedures for the four server hosts.

## Rotom Compose terminology

**RC** means **Rotom Compose**: the reviewed non-secret deployment configuration in `/srv/rotom/stacks` and its Git history. When Jared says **Update RC**, follow HIS's current **Update Rotom Compose Configuration** procedure. RS document `02-Docker-Services.md` retains deployment-state and recovery/rollback evidence. An RC update does not itself authorize a container lifecycle change; update the owning repository when verified state changes.

## Linear tickets

When Jared says `Work on ticket JAR-<number>` or `Resume ticket JAR-<number>`, resolve the RS checkout with `rs path` and follow the canonical **Linear Ticket Activation Contract** in `runbook/00-Rotom-Change-Log.md`. Keep the complete contract in its runbook owner rather than duplicating it here.

Before changing Rotom:

1. Resolve the RS checkout with `rs path`.
2. Read the repository `AGENTS.md`.
3. Read the applicable HIS routine procedure. For recovery/rollback or RS maintenance, start with `runbook/01-Rotom-Server-Inventory.md` when unsure which RS document applies.
4. Inspect the current live configuration.
5. Compare live state with the documented state.
6. Make the smallest targeted change.
7. Verify the result.

If live state conflicts with the RS, report and investigate the discrepancy. Do not silently change either side merely to make them match.

## Safety

Preserve existing service ownership, UID/GID contracts, Docker volumes, networks, NAS paths, and persistent data.

Inspect an existing `compose.yaml` before editing it.

Treat NAS data, Palworld saves, Home Assistant configuration, websites, Docker databases/configuration, certificates, and Restic repositories as critical persistent data.

Never expose passwords, tokens, SSH private keys, VPN credentials, WireGuard private keys, cookies, Home Assistant secrets, Restic passwords, or other authentication material.

Never use `chmod 777`.

Before destructive actions, verify the exact target and impact first.

Use `vim` instead of `nano`.

Use `sudo` only when needed.

## RS maintenance

Treat the RS checkout as read-only during normal Rotom work unless RS or Git maintenance is explicitly authorized.

For an authorized RS update:

- follow the repository `AGENTS.md`;
- follow the canonical maintenance contract in `runbook/00-Rotom-Change-Log.md`;
- use `rs` for routine Git operations;
- do not bypass an `rs` safety failure with reset, clean, merge, rebase, force-push, or ad-hoc Git operations;
- do not commit unrelated changes, temporary files, or secrets.

Use the checkout resolved by `rs path` as the working source for RS changes. No separate Available Sources copy is maintained or required.

## GitHub

Run Rotom RS GitHub operations as `ai` through the AI Rotom GitHub App and the guarded `rs` workflow. The former repository-specific deploy key remains a separate recovery credential; do not switch to it automatically. Jared's Mac uses its own checkout and personal GitHub credential.

Do not copy Jared's GitHub private key into service accounts.

**AI Project Discovery**

When project discovery or routing is relevant, use https://github.com/jaredwines/ai-project-registry as the AI Project Registry. Retrieve its authoritative README through authorized access and follow the relevant project's governing sources.

Respect existing instructions, permissions, and safeguards. Registry discovery does not authorize execution. Avoid unnecessary retrieval and disclose unavailable required sources.

## Cross-Repository Impact Framework (CRIF)

During authorized repository maintenance, consult the Cross-Repository Impact Framework at its authorized canonical repository URL, https://github.com/jaredwines/cross-repository-impact-framework, for relevant change-impact assessment. Identify and report affected repositories while preserving project-specific instructions, privacy, eligibility policies and permissions. Do not automatically modify downstream repositories or initiate additional planning cycles.
