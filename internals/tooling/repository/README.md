# Repository Maintenance Tooling

This folder contains the Rotom Support repository helper, its compatibility wrapper, and documentation checks. The [RS maintenance contract](../../../runbook/00-Rotom-Change-Log.md#current-documentation-maintenance-rules) governs their use and required validation.

## Contents

- [rs](rs) implements the guarded repository workflow; [rr](rr) delegates to it for compatibility.
- [test-rs-cli](test-rs-cli) tests the helper in an isolated fixture; [test-rr-cli](test-rr-cli) delegates to that test.
- [test-rr-runbooks](test-rr-runbooks), [test-guides](test-guides), and [test-rs-docs](test-rs-docs) check the numbered runbooks, guides, and tracked document links and structure.

## Validation and maintenance

Follow the [required RS validation](../../../runbook/00-Rotom-Change-Log.md#required-rs-validation), including the CLI fixture for helper changes and the document checker's self-test when that checker changes. Use `rs` for routine Git operations and do not bypass its safety failures. Changing source here does not install or update a system command.
