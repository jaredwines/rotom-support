# Rotom Support Overview

> **Deprecated — historical reference only.** The owner has retired RS as an operating authority. Use [HIS](https://github.com/jaredwines/home-infrastructure-support) for routine infrastructure procedures and [HIA](https://github.com/jaredwines/home-infrastructure-automation) for authorized automation. RS's PVE recovery material is **unverified historical source material** that may inform future HIA Ansible work; it is not a validated recovery procedure and does not need to pass a rehearsal before RS retirement. Do not use this repository as current operational instructions. GitHub archival and removal of Rotom's write access are separate completion steps.

This repository is the Git working copy for **Rotom Support** (**RS**). RS is all intentionally tracked repository content; local untracked files, ignored files, temporary artifacts, generated output, and Git's internal metadata are not RS merely because they exist inside the checkout.

The RS describes supported state. It distinguishes **Current**, **Historical**, **Retired**, **Proposed**, and **Needs Verification** information so that plans and old evidence are not mistaken for live configuration.

## New to RS? Start here

This path is for people and AI assistants. For an administration or recovery task:

1. If an AI assistant is doing the work, load its active instructions and this repository's [AGENTS.md](AGENTS.md) first. They define execution and safety boundaries; they do not replace the runbook.
2. For all current Rotom, Gateway, NAS, and PVE procedures, use [Home Infrastructure Support (HIS)](https://github.com/jaredwines/home-infrastructure-support). Use [Home Infrastructure Automation (HIA)](https://github.com/jaredwines/home-infrastructure-automation) for authorized automation.
3. RS's recovery and rollback documents are historical only. The PVE recovery content is unverified and may inform future HIA Ansible work after independent review; it does not authorize recovery action.
4. Before any operational action, follow the current owning procedure, verify current state and prerequisites, and act only within authorization.
5. Treat architecture and guides as explanatory or recovery-supporting material. The RS numbered runbook owns RS maintenance and retained recovery/rollback references; HIS owns routine server procedures. Treat historical and retired material as evidence, not current instructions.

For routine service, storage, or access issues on Rotom, Gateway, NAS, or PVE, use the current HIS procedure. If the task requires recovery or rollback, open [01's RS task router](runbook/01-Rotom-Server-Inventory.md#start-by-task-or-symptom) and follow the applicable RS reference. Read its preflight and stop conditions before using any action command.

For an RS documentation change, follow [00 - RS Governance and Change Control](runbook/00-Rotom-Change-Log.md#current-documentation-maintenance-rules), the canonical maintenance contract. It covers content ownership, evidence, validation, and delivery. Read the [dated change history](runbook/09-RS-Change-History.md) when the task needs provenance.

## Documentation map

The Core Numbered Reference Set preserves historical RS documentation. It no longer owns current maintenance, recovery, or rollback procedures:

| Document | Purpose |
| --- | --- |
| [00 - RS Governance and Change Control](runbook/00-Rotom-Change-Log.md) | Canonical maintenance contract and history index |
| [01 - Rotom Server Inventory](runbook/01-Rotom-Server-Inventory.md) | Task router, symptom index, architecture overview, and source map |
| [02 - Docker Deployment and Application Operations](runbook/02-Docker-Services.md) | Compose deployment, application workflows, recovery, and service contracts |
| [03 - Network and Domains](runbook/03-Network-and-Domains.md) | Listener, routing, DNS, proxy, TLS, and access operations |
| [04 - NAS and Storage](runbook/04-NAS-and-Storage.md) | NAS/NFS diagnosis, mount recovery, and storage reference |
| [05 - Backup and Restore](runbook/05-Backup-and-Restore.md) | Backup protection rules, assurance, repositories, and restore operations |
| [06 - Rotom Operations, Monitoring, and Automation](runbook/06-Maintenance-and-Automation.md) | Homepage cards, monitoring, timers, automation, updates, and publication |
| [07 - Users and Permissions](runbook/07-Users-and-Permissions.md) | Identity, ownership, permission, privilege, and access operations |
| [08 - Rotom Directory Tree](runbook/08-Rotom-Directory-Tree.txt) | Current filesystem reference with historical paths clearly separated |
| [09 - RS Change History](runbook/09-RS-Change-History.md) | Protected dated documentation and system-change history |

HIS is the accepted current procedure authority for Rotom, Gateway, NAS, and PVE. HIA owns authorized automation. RS remains a frozen historical record; PVE recovery content is unverified and is not a current runbook. The repository-area model and source map are preserved in [01 - Rotom Server Inventory](runbook/01-Rotom-Server-Inventory.md). Historical RS quality guidance says: “Every other RS area, including areas and document types added in the future, is optimized for both AI assistants and humans.” Historical comparison guidance says: “Compare documented state with read-only live evidence.” Neither sentence makes this deprecated repository an operational authority.

## Repository map

- [`runbook/`](runbook/README.md) contains the authoritative Core Numbered Reference Set for RS maintenance and retained recovery/rollback references. HIS owns routine server procedures.
- [`architecture/`](architecture/README.md) contains explanatory system architecture and orientation.
- [`guide/`](guide/README.md) contains supplementary task and recovery guides that do not replace runbook authority.
- [`internals/`](internals/README.md) contains agent support, repository tooling, validation, and publication implementation.
- Root-level tracked files provide repository governance, navigation, and Git configuration or metadata according to each file's purpose.

All intentionally tracked files in these areas are RS components. Membership does not give supplementary, internal, or navigational material authority over the applicable current runbook.

## Supplementary guides

Every tracked file under `guide/` is an RS component but remains outside the Core Numbered Reference Set and is validated separately. Use [PVE and Rotom Total-Loss Recovery](guide/PVE-and-Rotom-Total-Loss-Recovery.md) for blank-hardware disaster-recovery orchestration and acceptance. HIS publishes a staged copy of this guide; RS retains the recovery and rollback reference while recovery packaging, recovery-media verification, and fresh-hardware rehearsal remain incomplete.

The [Rotom Architecture System](architecture/Rotom-Architecture-System.md) is an explanatory RS component. It helps readers understand the system but does not override current runbook facts or procedures.

Use the checkout resolved by `rs path` as the working source for Rotom Support. Commit and push RS changes through `rs`; no separate Available Sources copy is maintained or required.

## Using this repository

- Treat dated evidence and explicit state labels as more authoritative than unstated assumptions.
- Use the current runbook documents for operational reference; do not use older change-log entries as instructions to recreate prior state.
- Read the canonical maintenance contract in [00 - RS Governance and Change Control](runbook/00-Rotom-Change-Log.md) before preparing an RS change.
- Use the guarded `rs` helper for normal repository operations. `rs path` resolves the active checkout.
- Place new content using [Content Placement and Document Layout](runbook/00-Rotom-Change-Log.md#content-placement-and-document-layout).
- Follow the single [Required RS Validation](runbook/00-Rotom-Change-Log.md#required-rs-validation) checklist; the [tooling index](internals/tooling/README.md) explains each check.

## Safety

Never commit passwords, tokens, private keys, VPN credentials, cookies, Home Assistant secrets, Restic passwords, or other authentication material. Do not publish or share repository contents without reviewing them for sensitive operational, personal, or infrastructure information.

## Keeping the RS current

The canonical RS maintenance contract is [00 - RS Governance and Change Control](runbook/00-Rotom-Change-Log.md). It defines content ownership, required evidence and validation, dated change-history entry rules, and the supported publication workflow. The protected entries are in [09 - RS Change History](runbook/09-RS-Change-History.md). This README is repository navigation and does not replace that contract.
