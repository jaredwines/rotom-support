# PVE Recovery: Tools and Validation

This folder contains the PVE recovery implementation, USB bundle builder, and tests. The [PVE Recovery guide's start path](../../../guide/PVE-Recovery-Online-and-USB-Methods.md#start-here) owns the operator sequence, safety gates, and rehearsal limits. The scripts are recovery components, not general installation commands. The USB bundle contains unencrypted credentials and must stay under the owner's control.

**PVE account rename and recovery USB, verified 2026-12-24:** The live account is `ai` (`1002:1002`), and the current client alias is `ai-pve`. The guarded bootstrap and bundle builders prepare account `ai` and read `/ssh/pve/users/ai/authorized_keys/authorized_keys`. The Infisical entries and exact Bitwarden notes for the four server `ai` authorized_keys files and PVE `root` were updated and privately read back; decoded contents match the live files. The PVE SSH daemon recovery value was also updated from live `/etc/ssh/sshd_config`, passed exact decoded readback in the builder's Base64 format, and passed live `sshd -t`. The active USB bundle was rebuilt from clean committed RS `5e5a94a`; the offline RS archive, AI and PVE-root authorization files, daemon config, and pinned package hashes matched their expected sources. A scan of the active bundle's filenames, contents, and archive members returned zero legacy-marker matches. The replaced active bundle remains preserved at `pve-recovery.before-rs-name-audit-20261225T051952Z`. The USB filesystem is `vfat`; mount options restrict access while attached, and the unencrypted media remains under the owner's control. The separate PVE host-snapshot archive has 15 selected service files, all matching live PVE byte for byte; it contains no account or SSH configuration paths, so no rename-driven refresh is needed. Rebuild and verify the bundle after any subsequent RS changes. Use the standard `pve-recovery` directory.

**Rollback-directory recovery support, updated 2026-12-27:** The shared `bootstrap.sh` creates `/home/ai/rollback/` as `ai:ai` mode `0700` when absent and verifies an existing directory without changing its contents. It stops on a symlink, another object type, or unexpected ownership or mode. It does not copy local rollback bundles onto the recovery USB or PVE host. Synthetic test coverage is in `tests/test-bootstrap.py`. The owner formatted the recovery USB; rebuilding it remains explicitly deferred and the earlier media verification is historical.

**PVE Restic rollback scope, configured 2026-12-27:** The tracked worker source at `internals/tooling/pve-recovery/pve-restic-backup.sh` stages PVE's validated local rollback tree under `files/home/ai/rollback/`. This is a separate server backup path; the USB/Online Recovery bootstrap still does not restore these task bundles. The first scheduled PVE snapshot after deployment must succeed before this new scope is treated as present in a recovery point.

**PVE administrator Zsh recovery, updated 2026-12-27:** Both Online and USB Recovery use the shared bootstrap setup to verify pinned Debian Zsh packages and a pinned official Oh My Zsh source archive, then configure `root`, `jared`, `fran`, and `ai` with `/usr/bin/zsh`, the `robbyrussell` theme, the `git` plugin, disabled automatic updates, and a Zsh prompt hook that sets the terminal title to `username@pve`. The interactive startup check verifies the hook is registered. Custom existing profiles and trees that differ from the pinned source stop for review. Service and non-administrator accounts are not changed. A fresh replacement PVE run has not exercised this setup. Rebuild and verify recovery media after publishing the source and online pins.

**USB status, checked 2026-12-27:** Jared later reported formatting the 128GB recovery USB. Rotom currently sees no recovery USB attached, so its contents are unavailable and the 2026-12-24 verification is historical. Rebuild and verify the media before relying on it.

## Operator entry points

| File | Use |
| --- | --- |
| [ONLINE-COMMAND.txt](ONLINE-COMMAND.txt) | Preferred route when internet and private Bitwarden access are available. Save it, including its launcher checksum, on a separate trusted device before an outage. |
| [START-HERE.txt](START-HERE.txt) | USB Recovery offline-fallback checklist for the replacement PVE console. |
| [bootstrap.sh](bootstrap.sh) | Interactive recovery flow shared by USB and Online Recovery. Follow the guide and prompts; do not run it as a general PVE installer. |

Keep these filenames and locations easy to find. The Online Recovery launcher path and checksum are pinned in [ONLINE-COMMAND.txt](ONLINE-COMMAND.txt).

## Recovery and bundle components

| File | Responsibility |
| --- | --- |
| [restore-ssh.py](restore-ssh.py) | Restores the selected PVE SSH identities, authorizations, and trust files. |
| [restore-host.py](restore-host.py) | Stages the selected PVE host recovery files and Restic setup. |
| `pve-restic-backup.sh` | Tracked source for PVE's `/usr/local/sbin/pve-restic-backup` worker; validates and stages the approved local rollback tree. The script is not a general recovery launcher. |
| [assemble-host-archive.py](assemble-host-archive.py) | Builds the pinned host archive from an already isolated restore; it does not access the NAS or Bitwarden. |
| [prepare-bitwarden-inputs.py](prepare-bitwarden-inputs.py) | Privately stages the selected Bitwarden SSH inputs and Restic password. It does not build a complete bundle or launch recovery. |
| [assemble-recovery-bundle.py](assemble-recovery-bundle.py) | Assembles already staged inputs and verified assets, checking keys, package pins, and the host archive. |
| [build-usb-bundle.py](build-usb-bundle.py) | Builds the credential-bearing USB bundle from the committed RS and reviewed packages. Its output stays outside Git. |

## Online Recovery components

| File | Responsibility and limits |
| --- | --- |
| [render-online-command.py](render-online-command.py) | Renders the short command with an exact launcher revision and independently checked SHA-256. Run from a trusted checkout. |
| [online-recovery-launcher.sh](online-recovery-launcher.sh) | Downloads the source release pinned inside it, verifies its SHA-256 before running source, and removes its private temporary workspace at exit. |
| [verify-source-release.py](verify-source-release.py) | Stages a source archive only after checking an independently saved SHA-256. The verifier itself must already be trusted. |
| [setup-online-recovery.py](setup-online-recovery.py) | Sets up temporary tools in executable tmpfs, obtains the pinned temporary Bitwarden CLI, privately captures login, and starts bundle preparation. A fresh PVE 9.2 rehearsal found `/run` mounted `noexec`, so these tools cannot run directly there. The setup still requires a trusted source, internet, operator authentication, and the existing isolation checks. |
| [prepare-online-bundle.py](prepare-online-bundle.py) | Verifies source and packages, stages inputs, and assembles the bundle. It offers either the expected read-only NAS Restic repository or the prepared host archive on a read-only local partition. The NAS path uses Restic without a lock and requires confirming that no repository writer can run. LVM sources are rejected to avoid duplicate PVE volume-group conflicts. |

[ONLINE-COMMAND.txt](ONLINE-COMMAND.txt) holds the current launcher and source pins. Online Recovery is preferred when internet and private Bitwarden access are available; USB Recovery is its offline fallback. Synthetic checksum tests pass. A direct local restore of the real archive and an existing `former-ai-pve` SSH check passed on current PVE before the 2026-12-24 rename. The earlier full online preparation used an older source release; neither the current full Online Recovery flow nor the USB bootstrap has completed a full first run on fresh replacement hardware.

## Tests

The tests are grouped in [`tests/`](tests/README.md). That folder's README lists coverage and prerequisites. Run the full suite from the RS checkout:

```bash
set -e
for test in internals/tooling/pve-recovery/tests/test-*.py; do
  python3 "$test"
done
```

The host test includes synthetic assembly and refusal cases. The combined synthetic test requires `restic` and `ssh-keygen`; it creates and removes only its own temporary repository. Passing these tests does not prove a real guest boot, service health, passthrough, or fresh-hardware recovery.

## Rehearsal evidence and limits

- On 2026-12-20, the host assembler passed a verified isolated restore from snapshot `c5476883`. Separate fresh-PVE tests exercised synthetic bundle preparation over a read-only NFS mount, the bootstrap handoff, and a synthetic restore and activation. The tests used synthetic vault items, repositories, archives, and host data; they did not establish live Bitwarden authentication, fresh-PVE internet downloads, real NAS operation, or real Rotom health.
- On 2026-12-22, the earlier full command used actual Bitwarden authentication and verified read-only copies of the PVE Restic repository and Rotom VM archive on a fresh test PVE. The unmodified bootstrap restored VM 100 stopped and disconnected and staged host files, then stopped at the absent virtual PCI/IOMMU guard. After test-incompatible passthrough was removed and a minimal isolated shell booted, the existing `former-ai-pve` key authenticated to the test PVE. The actual Mac, Windows, Fran, and intended root clients were not independently tested on that host; normal guest health, activation, direct NAS access, and replacement hardware remain unverified.
- Also on 2026-12-22, the actual prepared host snapshot on the recovery USB passed its local-source check while mounted read-only. The real Rotom VM archive passed Zstandard and VMA checks, was restored with direct `qmrestore` to a temporary VM on the T-FORCE, and its existing `former-ai-pve` key authenticated to current PVE over a private bridge with no physical uplink. The test copy's PCI and USB passthrough were removed first; the temporary VM and copied archive were removed afterward. This did not exercise the bootstrap's local-source prompts or the current full Online Recovery flow on fresh PVE.

For the complete operator sequence and current recovery limits, use the [PVE Recovery guide's start path](../../../guide/PVE-Recovery-Online-and-USB-Methods.md#start-here). For required repository checks, use the [RS maintenance contract](../../../runbook/00-Rotom-Change-Log.md#required-rs-validation). Repository changes do not automatically update the recovery USB; refresh and verify it when an affected recovery file changes.
