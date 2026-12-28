# PVE Recovery Tests

## Purpose

This folder contains synthetic checks for the PVE Recovery source in the parent folder. Tests use temporary fixtures and do not perform a real PVE recovery.

## Run

Run the full suite from the Rotom Support checkout:

```bash
set -e
for test in internals/tooling/pve-recovery/tests/test-*.py; do
  python3 "$test"
done
```

## Coverage

- `test-bootstrap.py` checks bootstrap and USB bundle safeguards, including rollback-path preflight ordering, safe creation and verification of `/home/ai/rollback/`, and refusal of unsafe existing paths.
- `test-restic-worker.py` checks PVE rollback-tree validation and metadata-preserving staging, refusal of links or unexpected modes, and recovery of a synthetic rollback bundle from an isolated Restic repository.
- `test-restore-host.py` checks host archive validation and staging.
- `test-bitwarden-inputs.py` checks private recovery-input selection and staging.
- `test-recovery-bundle.py` checks synthetic bundle assembly and refusal cases.
- `test-source-release.py` checks source archive validation.
- `test-online-command.py` and `test-online-launcher.py` check pinned online handoff.
- `test-online-bundle.py`, `test-online-setup.py`, and `test-online-handoff.py` check synthetic online preparation and process handoff.
- `test-zsh-setup.py` checks pinned-source installation for all four PVE administrator accounts, the `username@pve` title hook, idempotent retries, custom-profile preservation, and rejection of modified trees and unsafe links.

## Requirements

The combined synthetic test requires `restic` and `ssh-keygen`. Tests create and remove only their own temporary data. Passing them does not prove a real guest boot, service health, passthrough, or fresh-hardware recovery.
