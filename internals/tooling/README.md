# Rotom Repository Tooling Overview

This directory contains RS tooling: the guarded repository helper, compatibility entry points, and offline validation scripts. These files support repository maintenance and do not become operational runbooks.

## Contents

### PVE recovery

See the [PVE recovery tooling overview](pve-recovery/README.md).

- [`bootstrap.sh`](pve-recovery/bootstrap.sh) is the candidate operator-run recovery flow. It invokes [`restore-ssh.py`](pve-recovery/restore-ssh.py) for selected SSH identity and trust, and [`restore-host.py`](pve-recovery/restore-host.py) for selected host files, services, and reviewed backup settings. [`build-usb-bundle.py`](pve-recovery/build-usb-bundle.py) prepares the credential-bearing USB bundle. Use the [PVE bootstrap guide](../../guide/PVE-Bootstrap.md) for instructions and limitations.
- [`test-bootstrap.py`](pve-recovery/test-bootstrap.py) tests the bundle builder and SSH recovery with synthetic credentials; [`test-restore-host.py`](pve-recovery/test-restore-host.py) tests selected host-file staging and synthetic activation. Run each with `python3`. These offline tests do not replace a full isolated rehearsal or prove recovery on replacement hardware.

### Repository workflow and validation

See the [repository tooling overview](repository/README.md).

- [`rs`](repository/rs) implements the supported repository workflow, including path resolution, status, lint, synchronization checks, diffs, history, commits, and pushes.
- [`rr`](repository/rr) is the compatibility wrapper for `rs`.
- [`test-rs-cli`](repository/test-rs-cli) exercises the helper in an isolated fixture; [`test-rr-cli`](repository/test-rr-cli) delegates to it for compatibility coverage.
- [`test-rr-runbooks`](repository/test-rr-runbooks) validates the permanent structure, links, safety markers, and membership assumptions of the numbered runbooks.
- [`test-guides`](repository/test-guides) validates the supplementary RS material under [`guide/`](../../guide/README.md) separately from the numbered runbook.
- [`test-rs-docs`](repository/test-rs-docs) checks local links, heading fragments, explicit legacy anchors, and code fences in every intentionally tracked Markdown/text document. Run it with `python3`; `--self-test` checks isolated success and failure fixtures. During review, `--include PATH` explicitly includes a proposed new file before it is tracked; run again without that option after committing.

### Rotom Compose credential bridge

See the [Rotom Compose tooling overview](rotom-compose/README.md).

- [`ai-rotom-rc-credential`](rotom-compose/ai-rotom-rc-credential) is the restricted credential bridge source; [`test-ai-rotom-rc-credential`](rotom-compose/test-ai-rotom-rc-credential) checks rejected requests. The installed copy and access contract are owned by [document 02](../../runbook/02-Docker-Services.md). Repository edits do not install it.

## Validation and maintenance

The [Required RS Validation](../../runbook/00-Rotom-Change-Log.md#required-rs-validation) checklist determines which checks are required for a change. These checks do not prove factual accuracy or preservation of operational meaning; compare affected guidance and walk through its tasks as the contract requires.

Use `rs` for routine Git operations and do not bypass a safety failure. Tooling changes must follow the root [`AGENTS.md`](../../AGENTS.md), remain compatible with the [canonical maintenance contract](../../runbook/00-Rotom-Change-Log.md#current-documentation-maintenance-rules), and be covered by the relevant CLI or content validation. Installed copies are live-state changes and require separate authorization from repository edits.
