# ChatGPT Desktop Commander diagnostics for Rotom and its servers

**Artifact class:** Supplementary RS guide; outside the Core Numbered Reference Set

Use this guide in an authorized ChatGPT conversation when the connected Rotom Remote Desktop Commander device is available. It gives a short, read-only path to Rotom, Gateway, NAS, and PVE. The native Codex CLI is not required for this path; the destination `codex` accounts are still required for remote checks. [Document 07](../runbook/07-Users-and-Permissions.md#remote-desktop-commander-restricted-ssh-diagnostics) owns the current access contract, restrictions, recovery procedure, and verification limits; check it before relying on this guide after an access change. This guide does not grant broader commands or infrastructure changes.

The agent runs on Rotom as `desktopcmd`. Rotom checks run **locally on that device**, without SSH. Gateway, NAS, and PVE use three distinct direct `codex-*` SSH aliases from Rotom to each destination's existing `codex` account. Their keys enforce a destination forced command that accepts only `identity`, `health`, and `resources`. The Rotom local shell is **not** subject to those destination forced-command restrictions; its `desktopcmd` account and systemd sandbox provide different controls. Use only the scoped local checks below for this diagnostic task.

## Quick start in ChatGPT

1. Confirm the task is authorized and select the **online Rotom** device in Remote Desktop Commander. If it is offline, stop this path; it depends on Rotom and cannot recover a Rotom outage.
2. For Rotom, run the local checks below. Confirm `hostname -s` returns `rotom` and `id -un` returns `desktopcmd` before interpreting the other output. Do not SSH to `rotom` or `rotom.casa` from Rotom.
3. For a remote target, run only its `identity` command first. Confirm the expected destination in the table. Then run that target's `health` or `resources` command as needed, using the same exact alias. Each command is a separate Desktop Commander terminal call.
4. Report the result and its limits. Treat a changed host key, wrong identity, missing alias, failed authentication, unavailable device, or unreachable destination as a stop for that target. Do not loosen host-key checking or switch to a personal credential, another key, proxy, or unrestricted command. Use only a separately authorized independent path for further investigation or repair.

For example, ask ChatGPT: “Use the connected Rotom Remote Desktop Commander device to check NAS read-only. Run `ssh -o ConnectTimeout=8 codex-nas identity` first. If it identifies `UNAS-2`, run the same alias with `health` and `resources`, then summarize the output. Stop if identity or access is unverified.”

### Rotom: local read-only checks

**Read-only**

```bash
hostname -s
id -un
uptime
free -h
df -h /opt/desktop-commander
```

`uptime` gives load and uptime; `free -h` gives memory and swap; `df -h /opt/desktop-commander` gives usage of the filesystem holding the agent's workspace. These are focused examples for this task, not an enforced local command allowlist or a complete Rotom health assessment. Use the owning [runbook task router](../runbook/01-Rotom-Server-Inventory.md#start-by-task-or-symptom) and separate authorization for any broader diagnosis or action.

### Gateway, NAS, and PVE: restricted remote checks

**Read-only**

| Target | `identity` first | Expected identity | Follow-up commands |
|---|---|---|---|
| Gateway | `ssh -o ConnectTimeout=8 codex-gateway identity` | `Cloud-Gateway-Ultra` | `ssh -o ConnectTimeout=8 codex-gateway health` or `ssh -o ConnectTimeout=8 codex-gateway resources` |
| NAS | `ssh -o ConnectTimeout=8 codex-nas identity` | `UNAS-2` | `ssh -o ConnectTimeout=8 codex-nas health` or `ssh -o ConnectTimeout=8 codex-nas resources` |
| PVE | `ssh -o ConnectTimeout=8 codex-pve identity` | `pve` | `ssh -o ConnectTimeout=8 codex-pve health` or `ssh -o ConnectTimeout=8 codex-pve resources` |

The fixed remote diagnostics report host identity, basic health, and resources. Interpret their actual output before drawing a conclusion; an SSH connection alone does not prove a service or backup is healthy. A message that a pseudo-terminal will not be allocated can accompany a successful noninteractive request. The remote interface rejects other commands, including sudo and an interactive shell. Never treat a failed restricted request as permission to use a broader path.

## Evidence and recheck points

On 2026-12-15, the connected Rotom device returned the expected local `rotom` and `desktopcmd` identities and output for all five local checks above. The same device returned the expected `identity` output from Gateway, NAS, and PVE. Document 07 records earlier connected-agent `identity`, `health`, `resources`, and denial checks for all three remote targets. These dated checks do not guarantee later availability. An ordinary ChatGPT session with the native Codex CLI stopped, reboot persistence, and Gateway/NAS firmware persistence have not been tested. After an agent restart, host reboot, SSH/key change, or appliance firmware update, follow [document 07's recheck and stop rules](../runbook/07-Users-and-Permissions.md#routine-chatgpt-use-and-agent-recovery) before relying on the affected path.
