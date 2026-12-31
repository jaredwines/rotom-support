# Rotom Support Agent

> **Deprecated — do not use as an operating authority.** RS is retained as historical evidence only. Its recovery procedures, including PVE recovery, are not currently validated operating instructions. The PVE material may be used as a source for future HIA Ansible recovery work after independent review. Route routine procedures to HIS and automation to HIA. Do not infer recovery readiness from this repository's contents.

This repository is the Git working copy for the Rotom Support (RS).

## Documentation authority

**Terminology:** Within Rotom work, **RC** means **Rotom Compose**: the reviewed non-secret deployment configuration in `/srv/rotom/stacks` and its Git history. “Update RC” means follow the current HIS **Update Rotom Compose Configuration** procedure; RS document 02 retains delivery, recovery, rollback, and as-built evidence. It does not itself authorize a service lifecycle change. Update the owning repository when verified state or procedure changes.

- Rotom Support (RS) is all intentionally tracked content in this repository. Local untracked files, ignored files, temporary artifacts, generated output, and Git's internal metadata are not part of RS merely because they exist inside the checkout.
- HIS (`jaredwines/home-infrastructure-support`, repository ID `1496725896`) is the accepted routine-procedure authority for Rotom, Gateway, NAS, and PVE. Use its current applicable procedure for routine work and report/correct verified gaps there.
- RS is deprecated and retained as historical evidence only. Do not use its recovery or rollback procedures as current instructions. Existing PVE recovery content is unverified historical material that may inform future HIA Ansible work.
- `runbook/00-Rotom-Change-Log.md` is the canonical RS maintenance contract.
- `runbook/01-Rotom-Server-Inventory.md` is the starting index when unsure which RS document applies.
- Follow HIS for current procedures and HIA for authorized automation. Do not route recovery or rollback to RS.
- Preserve historical entries as historical evidence. Do not silently rewrite old records to match current state.

The current numbered runbook files `00`–`09` live under `runbook/` in the checkout resolved by `rs path`. They are the Core Numbered Reference Set within RS. Document `00` owns the maintenance contract and indexes the protected dated history in `09`. Relative links between these files remain within that directory.

Other tracked repository areas are RS components with narrower roles:

- `architecture/` explains system relationships and orientation; it does not replace current runbook facts or procedures.
- `guide/` contains supplementary task and recovery guidance; it is outside the Core Numbered Reference Set and does not become a canonical operational fact owner. Validate it with `internals/tooling/repository/test-guides`.
- `internals/` contains agent support, repository tooling, validation, and publication implementation; it is not an operational runbook collection.
- Optimize `runbook/` for AI assistants, with human readability supporting oversight. Optimize every other RS area, including future additions, for both AI assistants and humans. Preserve accuracy, completeness, safety, evidence, useful context, and authority boundaries when improving RS content.
- Root-level tracked files provide repository governance, navigation, and Git metadata or configuration appropriate to their individual purpose.

Do not infer authority from RS membership alone. If another RS component conflicts with the applicable current runbook about Rotom's operation or documented current state, preserve and report the discrepancy, investigate it, and resolve the current guidance in favor of the runbook authority rather than silently rewriting either source.

Use the checkout resolved by `rs path` as the working source for Rotom Support. Commit and push RS changes through `rs`; no separate Available Sources copy is maintained or required.

## Linear tickets

When Jared says `Work on ticket JAR-<number>` or `Resume ticket JAR-<number>`, follow the canonical [Linear Ticket Activation Contract](runbook/00-Rotom-Change-Log.md#linear-ticket-activation-contract). Keep the complete contract in its runbook owner rather than duplicating it here.

## RS Git workflow

Use the `rs` helper for normal RS Git operations.

On Rotom, when the sandbox restricts `.git` or GitHub access, request the needed execution access **before** running `rs check`, `rs commit`, `rs push`, or other affected Git operations. Do not first run them in the restricted sandbox. Follow the stop-on-failure rules in `runbook/00-Rotom-Change-Log.md`.

- Use `rs path` to resolve the active local checkout.
- Use `rs status`, `rs check`, `rs pull`, `rs diff`, `rs log`, `rs commit`, and `rs push` rather than bypassing the helper's guardrails.
- Do not hard-code Mac or Rotom checkout paths in shared workflow instructions.
- Do not commit unrelated changes, temporary files, or secrets.
- If an `rs` safety check fails, stop and report it; for divergence, follow the canonical [recovery workflow](runbook/00-Rotom-Change-Log.md#recover-an-rs-branch-divergence), including any required exception. Do not reset, clean, rebase, force-push, or bypass other guardrails.

When an RS update is authorized, follow `runbook/00-Rotom-Change-Log.md` for the environment-specific completion workflow.

## Safety

Never place passwords, API tokens, SSH private keys, VPN credentials, WireGuard private keys, cookies, Home Assistant secrets, Restic passwords, or other authentication material in this repository.

Use `vim` instead of `nano` for command-line text editing.
