# Rotom Guide Overview

**Artifact class:** Supplementary RS guide; outside the Core Numbered Reference Set

<a id="contents"></a>

## What are you trying to do?

- **Change a Docker Compose service.** Find the right Compose file, check what the change affects, and validate the edit before applying it. [Edit Docker Compose step by step](Editing-Docker-Compose.md#edit-docker-compose-step-by-step).
- **Prepare or use Online or USB Recovery.** Save the recovery materials before an outage, or choose a method and follow the checkpoints at the replacement Proxmox VE (PVE) console. [Recover PVE step by step](PVE-Recovery-Online-and-USB-Methods.md#recover-pve-step-by-step).
- **Rebuild PVE and Rotom after losing the original host.** Use the surviving NAS and backups to plan the rebuild, restore Rotom in isolation, and verify it before returning it to service. This guide includes the manual path if the Online and USB methods are unavailable. [Rebuild PVE and Rotom with a surviving NAS](PVE-and-Rotom-Total-Loss-Recovery.md#rebuild-pve-and-rotom-with-a-surviving-nas).

For other tasks, use the [runbook task index](../runbook/01-Rotom-Server-Inventory.md#start-by-task-or-symptom). The numbered runbooks own the current procedures and configuration.

## Maintaining these guides

Guides are optimized for both AI assistants and humans. Preserve their task guidance, safety, context, and links to canonical runbook owners. Follow the [RS Audience and Quality Standard](../runbook/00-Rotom-Change-Log.md#rs-audience-and-quality-standard) when maintaining them.

Maintain guide-specific structure and links with [`internals/tooling/repository/test-guides`](../internals/tooling/README.md). RS membership and portal publication do not give a guide runbook authority or make it part of numbered-runbook validation. If a guide change also changes a runbook-owned fact or procedure, update its canonical numbered owner under the [RS maintenance contract](../runbook/00-Rotom-Change-Log.md#current-documentation-maintenance-rules) and validate the two scopes separately. This tracked README is RS navigation, not a numbered runbook or canonical operational source; the checkout resolved by `rs path` is the working source for all RS content.
