# Rotom Repository Tooling Overview

This directory contains RS tooling: the guarded repository helper, compatibility entry points, and offline validation scripts. These files support repository maintenance and do not become operational runbooks.

## Commands and checks

- [`pve-bootstrap`](pve-bootstrap) and [`pve-recovery-bundle`](pve-recovery-bundle) are the candidate operator-run PVE recovery and USB preparation tools; use the [PVE bootstrap guide](../../guide/PVE-Bootstrap.md) and its test limitations. [`test-pve-bootstrap`](test-pve-bootstrap) checks offline negative paths without accessing credentials.
- [`rs`](rs) implements the supported repository workflow, including path resolution, status, lint, synchronization checks, diffs, history, commits, and pushes.
- [`rr`](rr) is the compatibility wrapper for `rs`.
- [`test-rs-cli`](test-rs-cli) exercises the helper in an isolated fixture; [`test-rr-cli`](test-rr-cli) delegates to it for compatibility coverage.
- [`test-rr-runbooks`](test-rr-runbooks) validates the permanent structure, links, safety markers, and membership assumptions of the numbered runbooks.
- [`test-guides`](test-guides) validates the supplementary RS material under [`guide/`](../../guide/README.md) separately from the numbered runbook.
- [`test-rs-docs`](test-rs-docs) checks local links, heading fragments, explicit legacy anchors, and code fences in every intentionally tracked Markdown/text document. Run it with `python3`; `--self-test` checks isolated success and failure fixtures. During review, `--include PATH` explicitly includes a proposed new file before it is tracked; run again without that option after committing.

The [Required RS Validation](../../runbook/00-Rotom-Change-Log.md#required-rs-validation) checklist determines which checks are required for a change. These checks do not prove factual accuracy or preservation of operational meaning; compare affected guidance and walk through its tasks as the contract requires.

Use `rs` for routine Git operations and do not bypass a safety failure. Tooling changes must follow the root [`AGENTS.md`](../../AGENTS.md), remain compatible with the [canonical maintenance contract](../../runbook/00-Rotom-Change-Log.md#current-documentation-maintenance-rules), and be covered by the relevant CLI or content validation. Installed copies are live-state changes and require separate authorization from repository edits.
