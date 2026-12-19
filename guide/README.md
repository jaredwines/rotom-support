# Rotom Guide Overview

**Artifact class:** Supplementary RS guide; outside the Core Numbered Reference Set

This directory is an RS component containing supplementary guides. The guides remain outside the Core Numbered Reference Set, use guide-specific validation, and may explain or orchestrate material owned by the numbered runbooks, but they do not become authoritative operational fact owners.

Guides are optimized for both AI assistants and humans. Preserve their task guidance, safety, context, and links to canonical runbook owners. Follow the [RS Audience and Quality Standard](../runbook/00-Rotom-Change-Log.md#rs-audience-and-quality-standard) when maintaining them.

## Contents

- [ChatGPT Desktop Commander diagnostics for Rotom and its servers](ChatGPT-Desktop-Commander.md) records the retirement of the former diagnostics. Document 07 owns the remaining-state evidence.
- [Editing Docker Compose on Rotom](Editing-Docker-Compose.md) maps Compose paths, workloads, and website addresses and provides an editing walkthrough linked to the authoritative runbooks.
- [PVE Bootstrap from Recovery USB](PVE-Bootstrap.md) describes the operator-run candidate, its unencrypted SSH-key bundle, synthetic test limits, and handoff to total-loss recovery.
- [PVE and Rotom Total-Loss Recovery](PVE-and-Rotom-Total-Loss-Recovery.md) coordinates blank-hardware disaster recovery across the authoritative subject runbooks. Start with its emergency path and incident-control sheet, follow the preparation and numbered recovery phases, and use the optional AI bootstrap after the manual workflow when useful. The guide preserves human execution boundaries for backup changes and a complete manual fallback. It is also included in the public Rotom Support portal after the RS revision is pushed.

Maintain guide-specific structure and links with [`internals/tooling/test-guides`](../internals/tooling/README.md). RS membership and portal publication do not give a guide runbook authority or make it part of numbered-runbook validation. If a guide change also changes a runbook-owned fact or procedure, update its canonical numbered owner under the [RS maintenance contract](../runbook/00-Rotom-Change-Log.md#current-documentation-maintenance-rules) and validate the two scopes separately. This tracked README is RS navigation, not a numbered runbook or canonical operational source; the checkout resolved by `rs path` is the working source for all RS content.
