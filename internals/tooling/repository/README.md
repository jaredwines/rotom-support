# Repository Maintenance Tooling

This folder contains the Rotom Support repository helper, its compatibility wrapper, and documentation checks. The [RS maintenance contract](../../../runbook/00-Rotom-Change-Log.md#current-documentation-maintenance-rules) governs their use and required validation.

## Contents

- [rs](rs) implements the guarded repository workflow; [rr](rr) delegates to it for compatibility.
- [test-rs-cli](test-rs-cli) tests the helper in an isolated fixture; [test-rr-cli](test-rr-cli) delegates to that test.
- [test-rr-runbooks](test-rr-runbooks), [test-guides](test-guides), and [test-rs-docs](test-rs-docs) check the numbered runbooks, guides, and tracked document links and structure.

## How to use

From the RS checkout:

```bash
rs status  # Show local repository state without contacting GitHub
rs diff    # Show uncommitted changes
rs check   # Validate the checkout and compare it with GitHub
rs help    # Show supported commands and safeguards
```

See [document 06](../../../runbook/06-Maintenance-and-Automation.md#6-documentation-and-synchronization-workflow) for the installed commands and recovery guidance.

The installed `rs` and `rr` commands are separate from these source files. Review their documented configuration before any separately authorized installation or update.

## Validation and maintenance

Start with the [required RS validation](../../../runbook/00-Rotom-Change-Log.md#required-rs-validation), including the CLI fixture for helper changes and the document checker's self-test when that checker changes. Use `rs` for routine Git operations and do not bypass its safety failures. For guide changes, run `bash internals/tooling/repository/test-guides`; for helper or CLI changes, run `bash internals/tooling/repository/test-rs-cli`. Run `python3 internals/tooling/repository/test-rs-docs --self-test` when the document checker changes. The canonical checklist specifies all required checks.

Changing source here does not install or update a system command.
