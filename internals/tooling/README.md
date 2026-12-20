# Rotom Repository Tooling Overview

This directory contains RS tooling: the guarded repository helper, compatibility entry points, and offline validation scripts. These files support repository maintenance and do not become operational runbooks.

## Contents

- [PVE recovery](pve-recovery/README.md): recovery scripts, USB builder, and synthetic tests.
- [Repository maintenance](repository/README.md): `rs`, the `rr` compatibility wrapper, and documentation checks.
- [Rotom Compose credentials](rotom-compose/README.md): the restricted credential bridge and its rejection test.

## Validation and maintenance

The [Required RS Validation](../../runbook/00-Rotom-Change-Log.md#required-rs-validation) checklist determines which checks are required for a change. These checks do not prove factual accuracy or preservation of operational meaning; compare affected guidance and walk through its tasks as the contract requires.

Use `rs` for routine Git operations and do not bypass a safety failure. Tooling changes must follow the root [`AGENTS.md`](../../AGENTS.md), remain compatible with the [canonical maintenance contract](../../runbook/00-Rotom-Change-Log.md#current-documentation-maintenance-rules), and be covered by the relevant CLI or content validation. Installed copies are live-state changes and require separate authorization from repository edits.
