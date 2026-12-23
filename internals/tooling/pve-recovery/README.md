# PVE Recovery Tooling

This folder contains the candidate operator-run PVE recovery scripts, USB bundle builder, and synthetic tests. The [PVE Recovery guide](../../../guide/PVE-Bootstrap.md) owns the operator sequence, safety checkpoints, and rehearsal limits.

## Contents

- [bootstrap.sh](bootstrap.sh) runs the interactive recovery flow; [restore-ssh.py](restore-ssh.py) and [restore-host.py](restore-host.py) handle selected SSH and host recovery stages.
- [assemble-host-archive.py](assemble-host-archive.py) builds the pinned host archive from an already isolated restore; it does not access the NAS or Bitwarden. It is a candidate component, not a complete online recovery path.
- [prepare-bitwarden-inputs.py](prepare-bitwarden-inputs.py) is a candidate that privately stages selected Bitwarden SSH inputs and the Restic password. It does not create a complete bundle or launch recovery; [test-bitwarden-inputs.py](test-bitwarden-inputs.py) uses synthetic items.
- [assemble-recovery-bundle.py](assemble-recovery-bundle.py) is a candidate assembler for already staged Bitwarden inputs and separately verified assets. It validates keys, package pins and the host archive; [test-recovery-bundle.py](test-recovery-bundle.py) uses synthetic inputs. Trusted asset distribution, automatic retrieval and recovery handoff are not implemented.
- [verify-source-release.py](verify-source-release.py) is a candidate for staging a source archive after checking a SHA-256 value independently saved by the operator. The verifier itself must already be trusted; a checksum obtained alongside a download does not establish independent trust. [test-source-release.py](test-source-release.py) tests safe staging and rejection cases. This is not a complete online launcher.
- [prepare-online-bundle.py](prepare-online-bundle.py) connects those candidates: it verifies the source archive, downloads and pins packages, stages Bitwarden inputs, and assembles a bundle in private tmpfs. Choose the PVE host snapshot from either the expected read-only NAS Restic repository or the already prepared archive on a read-only local partition. LVM sources are rejected to avoid duplicate PVE volume-group conflicts. The NAS path uses Restic without a lock and requires confirming that no writer can run. The bundle then offers an explicitly confirmed handoff to the interactive bootstrap after stripping the vault session and Restic environment. [test-online-bundle.py](test-online-bundle.py) checks both source validation paths with synthetic inputs and an isolated Restic repository; [test-online-handoff.py](test-online-handoff.py) checks the handoff with an inert executable. The new local-source path has synthetic coverage only.
- [setup-online-recovery.py](setup-online-recovery.py) is a candidate interactive setup that mounts a private executable tmpfs, obtains a pinned temporary Bitwarden CLI, offers the NAS or a prepared local host snapshot, privately captures an interactive Bitwarden login, and runs the bundle preparer. A fresh PVE 9.2 rehearsal found `/run` itself mounted `noexec`, so it cannot execute these tools directly. The candidate requires an independently verified source archive, working internet and operator authentication and isolation checks. It never mounts or unmounts the operator-selected local source. It attempts CLI logout and removes the temporary bundle after the recovery process exits; an unmount failure preserves the workspace. [test-online-setup.py](test-online-setup.py) covers both source selections and synthetic login and cleanup failures.
- [bootstrap.sh](bootstrap.sh) offers NAS or a VM 100 `.vma.zst` archive from a read-only local Linux partition. It rejects network, writable and LVM sources, validates the archive and VM configuration, and restores to the selected PVE destination stopped and disconnected. The NAS path keeps the existing storage checks. Local VM source selection has shell syntax validation but has not yet completed an isolated PVE restore rehearsal.
- [online-recovery-launcher.sh](online-recovery-launcher.sh) downloads the exact source release pinned inside it, checks the independent SHA-256 before extracting or executing source, and removes its private temporary workspace at exit. [test-online-launcher.py](test-online-launcher.py) verifies acceptance and rejection using synthetic archives and commands.
- [render-online-command.py](render-online-command.py) renders a short command that downloads a launcher from an exact RS commit, checks its independent SHA-256 before running it, and removes its temporary workspace. Run it from a trusted checkout; save the complete result and checksum on an independent trusted device before the outage. [test-online-command.py](test-online-command.py) confirms that an altered launcher never runs.
- `ONLINE-COMMAND.txt` holds the shortened command pinned to launcher commit `691822a8a0c0b5e090b46a5223aa05484c3b308d` and its independently checked SHA-256. The launcher verifies source release `df032c52877aae91c1ac5c4ef011707311599f91` against its independently checked archive SHA-256. Synthetic checksum tests pass. This release adds local-source choices but has not repeated the earlier real-input preparation and restore rehearsal.
- [build-usb-bundle.py](build-usb-bundle.py) prepares the credential-bearing USB bundle. Its output contains unencrypted private material and must stay outside Git.
- [test-bootstrap.py](test-bootstrap.py) and [test-restore-host.py](test-restore-host.py) exercise synthetic fixtures and stop conditions.

## How to use

Follow [USB Recovery: Prepare the USB](../../../guide/PVE-Bootstrap.md#usb-recovery-prepare-the-usb-while-rotom-and-secrets-are-available) to verify inputs and build the recovery bundle, then follow [Run the recovery bootstrap at the replacement PVE console](../../../guide/PVE-Bootstrap.md#run-the-recovery-bootstrap-at-the-replacement-pve-console) for the bootstrap command and recovery checkpoints. The USB holds unencrypted credentials; keep it under the owner's control. The helper scripts are invoked by the bootstrap and are not general installation commands.

## Validation and maintenance

From the RS checkout, run:

```bash
python3 internals/tooling/pve-recovery/test-bootstrap.py
python3 internals/tooling/pve-recovery/test-restore-host.py
python3 internals/tooling/pve-recovery/test-bitwarden-inputs.py
python3 internals/tooling/pve-recovery/test-recovery-bundle.py
python3 internals/tooling/pve-recovery/test-source-release.py
python3 internals/tooling/pve-recovery/test-online-command.py
python3 internals/tooling/pve-recovery/test-online-launcher.py
python3 internals/tooling/pve-recovery/test-online-bundle.py
python3 internals/tooling/pve-recovery/test-online-setup.py
python3 internals/tooling/pve-recovery/test-online-handoff.py
```

The host test includes synthetic assembly and refusal cases. The candidate assembler also passed a verified isolated restore from snapshot `c5476883` on 2026-12-20; that does not establish an end-to-end online launcher or its independent trust and credential sources. The combined synthetic test requires `restic` and `ssh-keygen` on the test machine; it creates and destroys only its own temporary repository.

On 2026-12-20, an isolated fresh PVE 9.2 test prepared a synthetic bundle over a real read-only NFS mount and synthetic Restic repository, then successfully unmounted and cleaned its workspace. The harness supplied synthetic vault items, local copies of verified downloads and test-only snapshot and host-data pins, and bypassed the interactive shell; it did not test real Bitwarden authentication, fresh-PVE internet downloads, the production NAS, the recovery bootstrap or real hardware recovery. The online path remains a candidate.

A separate isolated handoff test on the disposable PVE prepared a synthetic bundle using fixture substitutions, launched the actual bootstrap from that bundle and declined its first `REBUILD` prompt. This tests the handoff and initial stop; it does not establish an end-to-end online restore or activation.

A later isolated test on 2026-12-20 continued the combined flow through synthetic VM restore and activation. The bootstrap was byte-identical to the candidate, but the fixture used a test-only host-helper data pin, synthetic vault items and services, locally staged downloads, a runtime snapshot override, and an automated shell handoff. Synthetic SSH succeeded from a separate network namespace on the same test PVE. The restored guest had no operating system or guest agent; the CPU governor was deferred. This does not verify live Bitwarden login, fresh-PVE internet downloads, the real NAS or real Rotom health and passthrough.

On 2026-12-22, the earlier full command downloaded and checked its source on fresh test PVE, prompted for actual Bitwarden authentication, and assembled a bundle using verified read-only copies of the PVE Restic repository and Rotom VM archive. The external network interface was removed before installing the real SSH identity. Jared authorized a test-only exception at the separate-client SSH checkpoint. The unmodified bootstrap verified and restored VM 100 stopped and disconnected, staged host files, then stopped at the absent virtual PCI/IOMMU guard. After removing test-incompatible passthrough and booting a minimal isolated shell, the restored Rotom authenticated to the test PVE with its existing `codex-pve` key. The actual Mac, Windows, Fran and intended root clients were not independently tested on that host. The copied sources stayed read-only; no production backup job was changed. Normal guest service health, production activation, direct NAS access and replacement-hardware recovery remain unverified. A synthetic test later proved the shortened command rejects a changed launcher and the launcher rejects a corrupt source archive before setup.

Also follow the [RS validation contract](../../../runbook/00-Rotom-Change-Log.md#required-rs-validation). Synthetic tests do not establish real guest health, passthrough, or replacement-hardware recovery. Rebuild and verify the USB after relevant changes using the PVE Recovery guide; a repository edit does not update the USB.
