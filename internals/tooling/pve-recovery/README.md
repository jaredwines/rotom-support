# PVE Recovery Tooling

This folder contains the candidate operator-run PVE recovery scripts, USB bundle builder, and synthetic tests. The [PVE bootstrap guide](../../../guide/PVE-Bootstrap.md) owns the operator sequence, safety checkpoints, and rehearsal limits.

## Contents

- [bootstrap.sh](bootstrap.sh) runs the interactive recovery flow; [restore-ssh.py](restore-ssh.py) and [restore-host.py](restore-host.py) handle selected SSH and host recovery stages.
- [build-usb-bundle.py](build-usb-bundle.py) prepares the credential-bearing USB bundle. Its output contains unencrypted private material and must stay outside Git.
- [test-bootstrap.py](test-bootstrap.py) and [test-restore-host.py](test-restore-host.py) exercise synthetic fixtures and stop conditions.

## Validation and maintenance

From the RS checkout, run:

```bash
python3 internals/tooling/pve-recovery/test-bootstrap.py
python3 internals/tooling/pve-recovery/test-restore-host.py
```

Also follow the [RS validation contract](../../../runbook/00-Rotom-Change-Log.md#required-rs-validation). Synthetic tests do not establish real guest health, passthrough, or replacement-hardware recovery. Rebuild and verify the USB after relevant changes using the bootstrap guide; a repository edit does not update the USB.
