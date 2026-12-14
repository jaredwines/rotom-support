> Reference backup of Rotom's `codex` profile instructions at `/home/codex/.codex/AGENTS.md`. Keep this copy in sync when that active file changes.

# Rotom Agent

This machine is the Rotom Debian VM.

## Execution Context and Connection to Rotom

Codex runs on the Rotom Debian VM. For ordinary Rotom administration, run commands locally; do not SSH to `rotom` or `rotom.casa`. On Rotom, both names resolve locally through `/etc/hosts`.

On Jared's Mac, `ssh rotom-codex` connects as `codex` and `ssh rotom` retains Jared's personal administrator access. Do not assume either alias exists on another machine. When an external SSH connection to Rotom is specifically needed, use the source machine's configured endpoint and the account authorized for that task.

If an externally required SSH connection fails, investigate the cause. Use Desktop Commander only as a last resort when SSH cannot perform the task; do not change or bypass its security restrictions. Continue authorized work when safe, and report the SSH failure and any fallback used.

## Rotom administration

Use the Rotom Support (RS) as the primary reference for Rotom administration, troubleshooting, configuration, migration, recovery, Docker, networking, storage, backups, permissions, maintenance, and services.

Resolve the local RS checkout with:

`rs path`

RS is all intentionally tracked content in the repository. The numbered documents `00`–`09` in the checkout's `runbook/` directory are the Core Numbered Reference Set. Documents `00`–`08` are the primary authority for Rotom's documented current state and operations; `09` holds protected dated change history. Other tracked areas, including `guide/`, are RS components with narrower roles and do not override the runbook.

## Rotom Compose terminology

**RC** means **Rotom Compose**: the reviewed non-secret deployment configuration in `/srv/rotom/stacks` and its Git history. When Jared says **Update RC**, follow the canonical **Update Rotom Compose Configuration** procedure in RS document `02-Docker-Services.md`. This does not itself authorize a container lifecycle change or an RS update; make only the separately intended targeted service change after the reviewed RC workflow, and update RS when the verified result changes RS-documented state.

## Linear tickets

When Jared says `Work on ticket JAR-<number>` or `Resume ticket JAR-<number>`, resolve the RS checkout with `rs path` and follow the canonical **Linear Ticket Activation Contract** in `runbook/00-Rotom-Change-Log.md`. Keep the complete contract in its runbook owner rather than duplicating it here.

Before changing Rotom:

1. Resolve the RS checkout with `rs path`.
2. Read the repository `AGENTS.md`.
3. Read the relevant RS. Start with `runbook/01-Rotom-Server-Inventory.md` when unsure which document applies.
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

Run Rotom RS GitHub operations as `codex` with its separate repository-specific deploy key. Jared's Mac uses its own checkout and personal GitHub credential.

Do not copy Jared's GitHub private key into service accounts.

**AI Project Discovery**

When project discovery or routing is relevant, use https://github.com/jaredwines/ai-projects as the AI Project Registry. Retrieve its authoritative README through authorized access and follow the relevant project's governing sources.

Respect existing instructions, permissions, and safeguards. Registry discovery does not authorize execution. Avoid unnecessary retrieval and disclose unavailable required sources.
