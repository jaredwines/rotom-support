# 07 - Users and Permissions

<a id="8-outstanding--needs-verification"></a>

**Documentation set:** Rotom Support
**Document role:** Canonical source for Linux accounts, UID/GID identities, groups, privileges, ACLs, and access policy
**Hosts:** PVE hypervisor `pve`, Debian VM `rotom`, Cloud Gateway Ultra, and UNAS 2
**Baseline verified:** Current state reconciled through 2026-10-15; SSH client and access evidence updated through 2026-10-24; Command Center exception verified 2026-10-24; Sambee ownership boundary verified 2026-11-09; see outstanding items for remaining verification
**Documentation updated:** 2026-12-17 — Record Codex Seafile ACL boundary
**Related canonical sources:** `01-Rotom-Server-Inventory.md`, `02-Docker-Services.md`, `04-NAS-and-Storage.md`, `06-Maintenance-and-Automation.md`  
**Index:** [01-Rotom-Server-Inventory.md](01-Rotom-Server-Inventory.md)  
**Maintenance rules:** [00 — RS maintenance contract](00-Rotom-Change-Log.md#current-documentation-maintenance-rules)

**Protected dated history:** [09 — RS change history](09-RS-Change-History.md#change-history)

## Navigation and Authority

- Start with **Current Identity and Access Model** and **Ownership and Permission Contracts** for supported accounts, UID/GID contracts, groups, ACLs, and privilege boundaries.
- Treat retired identities and historical evidence as context, not as instructions to recreate retired users, groups, homes, memberships, or permissions.
- Use **Reconstruction-Critical Information** only after reconciling it with sections 1–2 and read-only NSS, ownership, ACL, sudo, and Docker-group evidence.
- Review **Outstanding / Needs Verification** before granting access or changing an identity boundary.
- This file owns identities and access policy; storage mount semantics, Docker deployment, and operational workflow remain canonical in documents 04, 02, and 06.

## Start by Task or Symptom

- Permission denied, unexpected owner/group/mode/ACL, or service identity mismatch: use [Diagnose an Identity, Ownership, or Access Failure](#diagnose-an-identity-ownership-or-access-failure).
- SSH alias, target account, authentication method, or access-policy lookup: use [Rotom-side SSH Client and Access Register](#rotom-side-ssh-client-and-access-register).
- NAS-root or NFS permission behavior: establish the mount/export contract in [document 04](04-NAS-and-Storage.md#diagnose-and-recover-a-configured-nas-mount) and interpret numeric identity here.
- Container process identity: compare Compose/runtime state in [document 02](02-Docker-Services.md#start-by-task-or-symptom).
- Choose a credential source, retrieve a requested Rotom login, or explicitly add/update a credential: use [Choose Infisical or a local secret file](#choose-infisical-or-a-local-secret-file).
- Install a new Docker or non-Docker application with an authenticated Web UI: use [Provision a new authenticated Web UI](#provision-a-new-authenticated-web-ui) before enabling its route.
- Recover Jared's Blastoise or Wartortle SSH client files: use [Personal SSH file recovery](#personal-ssh-file-recovery).
- Recover everything hosted at `secrets.rotom.casa`: use [document 05 — Complete Infisical Recovery Plan](05-Backup-and-Restore.md#complete-infisical-recovery-plan). This document owns the separate project and credential access boundaries.
- Use or repair dedicated `codex` SSH access from Wartortle or Blastoise: use [Wartortle Codex SSH administration](#wartortle-codex-ssh-administration) and [Blastoise Codex SSH administration](#blastoise-codex-ssh-administration).
- Use or repair dedicated `codex` SSH access from Rotom to Gateway, NAS, or PVE: use [Rotom Codex outbound SSH administration](#rotom-codex-outbound-ssh-administration).
- Use ChatGPT Desktop Commander for read-only Rotom, Gateway, NAS, or PVE diagnostics: start with the [ChatGPT Desktop Commander guide](../guide/ChatGPT-Desktop-Commander.md#quick-start-in-chatgpt) and follow the [remote access contract](#remote-desktop-commander-restricted-ssh-diagnostics). For access repair, use that contract directly.
- Configure or recover a `codex` interactive shell: use [Codex interactive shell configuration](#codex-interactive-shell-configuration).

## Diagnose an Identity, Ownership, or Access Failure

### Outcome, entry conditions, and exclusions

Determine whether denial or unexpected access comes from account identity, primary/supplementary groups, parent traversal, ownership, mode, ACL, sudo policy, Docker privilege, or an NFS numeric-ID contract. Exclude recursive normalization, UID/GID renumbering, broad group additions, sudo expansion, SSH-key work, NAS policy changes, and credential access.

### Risk, canonical inputs, and preflight

Read-only diagnosis is authorized. Ownership, mode, ACL, membership, sudo, SSH, or service-identity changes alter security boundaries and require explicit, scoped authorization plus a current owner contract from this document. Docker-group membership is root-equivalent. On NFS, preserve numeric UID/GID and the documented NAS contract.

**Read-only**

```bash
id ACCOUNT
getent passwd ACCOUNT
getent group GROUP
namei -l /exact/path
stat -c '%n %u:%g %a' /exact/path
getfacl -p /exact/path
sudo -u ACCOUNT test -r /exact/path
sudo -u ACCOUNT test -w /exact/path
sudo -u ACCOUNT test -x /exact/path
```

Use the exact account and path from the current identity/path reference. The `test` commands produce status, not file content.

### Stop conditions

Stop if the expected owner/identity is not documented, the path is a NAS mount with a source/mount mismatch, the change would be recursive or cross a filesystem boundary, the target contains credentials/private keys, an application deliberately maintains the metadata, or the proposed fix changes UID/GID, sudo, SSH, Docker membership, or an appliance-side policy.

### Smallest targeted action, verification, and recovery

Prefer running service-specific administration as the established service identity rather than broadening membership:

**Changes Rotom**

```bash
sudo -iu SERVICE_ACCOUNT
```

Any `chown`, `chmod`, `setfacl`, `usermod`, sudoers, or SSH change must be separately reviewed with an exact non-recursive target and recorded prior metadata. Expected immediate result is only the intended access outcome; unrelated identities must remain unchanged. Re-run `stat`, `getfacl`, positive access as the intended identity, negative access as an unrelated identity where safe, application verification, and `systemctl --failed`. If verification fails, restore the recorded owner/mode/ACL or stop before expanding scope. Never use `chmod 777`.

Retain the exact path, numeric and named identity, parent traversal result, prior/final metadata, positive and negative access results, authorization, and application result without recording protected content. Revalidate after any account, UID/GID, group, ownership, mode, ACL, sudo rule, SSH access, service identity, or privilege-boundary change.

## Wartortle Codex SSH administration

**Current, verified 2026-12-14:** Wartortle's `codex-rotom`, `codex-gateway`, `codex-nas`, and `codex-pve` aliases connect by distinct Ed25519 keys to regular `codex` users. Each account has primary group `codex`, supplementary group `sudo`, a `0700` home, and a `0600` `/home/codex/.ssh/authorized_keys`. Local UID:GID is `1003:1003` on Rotom, `1000:1000` on Cloud Gateway Ultra, `1005:1005` on UNAS 2, and `1002:1002` on PVE. PVE's temporary public-key and setup-script staging files were removed after verification; the setup script was not executed because an unrelated pre-existing sudoers permission error failed its full preflight check.

Wartortle's basenames are `id_ed25519_codex_rotom`, `id_ed25519_codex_gateway`, `id_ed25519_codex_nas`, and `id_ed25519_codex_pve`, with `.pub` companions. Each `codex-*` server alias specifies `User codex`, the exact `IdentityFile`, `IdentitiesOnly yes`, `PasswordAuthentication no`, and `KbdInteractiveAuthentication no`. Existing personal aliases and keys remain unchanged. Blastoise was outside this earlier rollout; its later access is recorded below.

### Outcome, boundaries, and preflight

The four active accounts use the standard `sudo` group for full password-prompted sudo, with **no passwordless sudo rule** and no Docker-group membership. `/etc/sudoers.d/codex` sets `timestamp_type=global` and `timestamp_timeout=120` for `codex` only. Jared can SSH to the alias, enter the `codex` password at `sudo -v`, and then use sudo in a separate Codex SSH session during that interval. `sudo -K` clears the ticket. The shared account password came from the temporary `password_for_all_4_codex_users` secret in Rotom Credentials; do not record its value. Jared will delete that secret after the four-host closeout, while retaining the password for later sudo and appliance reconstruction.

Account, sudo, SSH, and appliance-policy changes require explicit scoped authorization under this document's identity contract. **PVE — Jared executes.** Gateway and NAS shell access is an advanced appliance path; ordinary UniFi UI management retains separate roles. Assume a future appliance update may remove these local changes and repair only what is missing after checking. Preserve personal administrator access, do not change backup jobs, do not add `codex` to `unifi-drive-ssh`, and do not copy Jared's private keys into `codex`.

Read-only preflight: Before a repair, check `id codex`, `getent group codex`, `sudo -l -U codex`, the exact home/key/sudoers ownership and mode, `sshd -t`, and `sshd -T -C user=codex,host=HOST,addr=127.0.0.1`. On NAS also confirm the root and UniFi Drive allowlist and the rsync `ForceCommand`. On Wartortle check `ssh -G codex-HOST`. Stop if existing account material or host policy differs unexpectedly; do not overwrite an existing key file without comparing it.

### Targeted repair, verification, and recovery

Targeted change (explicit scoped authorization required; PVE — Jared executes): With the matching Wartortle public key available and a working administrator session kept open, create a missing `codex` account using `useradd -m -U -s /bin/bash -G sudo codex`. Set its password interactively with `passwd codex`; never put it in command arguments or RS. Make `/home/codex/.ssh` owned by `codex:codex` mode `0700`, and install only authorized public keys into a `codex:codex` `authorized_keys` mode `0600`. Do not replace unrelated keys. Root-owned `/etc/sudoers.d/codex`, mode `0440`, contains:

```text
Defaults:codex timestamp_type=global
Defaults:codex timestamp_timeout=120
```

Validate it with `visudo -cf /etc/sudoers.d/codex` and inspect `sudo -l -U codex`. On Rotom, Gateway, and PVE, preserve a metadata-matched backup before editing the `codex` block at the end of `/etc/ssh/sshd_config`. On NAS, preserve the separate `/etc/ssh/sshd_config.d/20-codex.conf` and its `AllowGroups codex` line, which adds `codex` to the existing root and `unifi-drive-ssh` allowlist. The current `codex` Match block on all four servers is:

```text
Match User codex
    PasswordAuthentication yes
    KbdInteractiveAuthentication no
    AuthenticationMethods any
```

**Current four-server policy, verified 2026-12-14:** Jared authorized password-or-key SSH for the existing `codex` account on Rotom, Gateway, and NAS, and explicitly authorized this one PVE SSH change as an exception to the standing Jared-executes boundary. That boundary remains in force for later PVE work. Each `codex` account already had a password; no password, `authorized_keys`, sudo rule, or client key changed. Each host now offers either the account password or an authorized public key wherever its SSH service is reachable. The Wartortle, Blastoise, and Rotom `codex-*` aliases still disable password authentication and select their dedicated keys; a separately configured phone client may choose password authentication. Root-owned, metadata-matched key-only rollback copies remain at `/etc/ssh/sshd_config.codex-key-only-20261214` on Rotom, Gateway, and PVE and `/etc/ssh/sshd_config.d/20-codex.conf.codex-key-only-20261214` on NAS. For any separately authorized change to this policy, compare the live block and corresponding backup first, keep a working local or administrator session, validate with `sshd -t` and effective `sshd -T -C` output for `codex` and the existing administrator, then reload `ssh`. Verify the intended login methods from their actual clients; if validation or access fails, restore the exact prior file, validate, and reload. The phone's password login, independent off-network reachability, and appliance update persistence were not verified in this session.

Check `sshd -t` and effective `sshd -T -C` settings for `codex` and the existing administrator before `systemctl reload ssh`; on NAS also check the UniFi Drive Match. Then verify `ssh codex-HOST` from Wartortle, reject an unrelated key, confirm personal access still works, run `sudo -v` with a password prompt, and confirm `ssh codex-HOST 'sudo -n id -u'` returns `0` from a separate connection. Clear the test ticket with `sudo -K` and check `systemctl --failed`. If SSH validation or access fails, use the retained administrator session to restore the precise prior SSH file or remove only the new drop-in, validate, and reload; preserve the account for targeted diagnosis rather than recursively changing permissions or deleting unrelated keys.

On 2026-12-14 Rotom, Gateway, NAS, and PVE passed those positive and negative key tests, personal/root SSH checks, password-prompted sudo, separate-session sudo, ticket invalidation, and `systemctl --failed` checks. NAS retained the UniFi Drive restricted rsync Match. The full `visudo -c` on Gateway and NAS reported two pre-existing UniFi-owned sudoers files with mode `0644` rather than `0440`; each new `codex` file passed `visudo -cf`, and live sudo worked. Do not silently change vendor-owned files as part of this repair. Revalidate after key, account, sudo, SSH, client-config, or UniFi update changes. Reboot and firmware-update persistence remain untested.

The temporary `jared` global-sudo rules were retired from `/etc/sudoers.d/jared-codex` on Rotom and PVE after all four `codex` accounts passed. Their root-only rollback copies were removed on 2026-12-14; no active `jared-codex` rule remains. `jared` retains ordinary password-prompted sudo through the `sudo` group, and the global tickets were cleared. Keep future Codex administrative work on the dedicated `codex` accounts, while retaining Jared's personal recovery access. PVE's full `visudo -c` also reported a pre-existing `jared-backup-launchers` file with incorrect mode; the new `codex` rule passed targeted validation and live sudo. Do not change that unrelated file as part of this work.

## Blastoise Codex SSH administration

**Current, verified 2026-12-14:** Blastoise has separate Ed25519 pairs in `C:\Users\Jared\.ssh` with the same four `id_ed25519_codex_{rotom,gateway,nas,pve}` basenames as Wartortle. Its active `codex-rotom`, `codex-gateway`, `codex-nas`, and `codex-pve` aliases target `rotom.casa`, `192.168.1.1`, `192.168.1.70`, and `192.168.1.68` as `codex`, respectively. Blastoise local project instructions use the new names, and the old names are absent from those active files. Its Codex handoff showed matching pre-rename and final `ssh -G` settings apart from alias names and strict host-checking, key-only login as `codex` on all four new aliases. Existing personal aliases, keys, host trust, and server policy were preserved. An initial attempt rolled back after an automatic approval review blocked the personal recovery write. A later client-local rename and targeted update of the existing Infisical `SSH_CONFIG` entry completed; the retrieved, decoded value matched the final 1,796-byte Blastoise file byte for byte. A subsequent read-only Blastoise session saw the correct local config and effective settings but briefly could not resolve Rotom or reach port 22 on the other targets. A final strict host-checking, key-only retry succeeded as `codex` on all four new aliases. A subsequent fresh read-only Blastoise AI session selected the new aliases from published HIS and RS with no naming conflict; its noninteractive PowerShell completion check did not offer SSH host aliases. No completion customization was installed.

After comparing the four supplied public keys and fingerprints, each was appended only to its matching existing server `codex` account's `/home/codex/.ssh/authorized_keys`. Readback showed two authorized keys per host, the matching Blastoise key, owner `codex:codex`, mode `0600`, and continued Mac-key login. No account, sudo, or SSH daemon policy changed. Jared's PowerShell 5.1 transcript then showed key-only login as `codex` on all four aliases, an interactive password prompt for `sudo -v`, UID `0` from `sudo -n id -u` in a separate SSH session, and `sudo -K` cleanup. That transcript did not include the Windows host-key prompts or a direct dump of its `known_hosts`; preserve strict host-key checking and stop on an unexpected key.

For a new client, create distinct per-host keys locally, verify each private/public pair, and add only its public key to the matching account after the [identity and access preflight](#outcome-boundaries-and-preflight). Preserve the existing authorized keys and personal access. Verify the new alias selects only its intended key, then repeat key-only login and password-prompted, separate-session sudo checks. PVE server changes remain **Jared executes**. Gateway and NAS reboot/update persistence is untested; recheck after updates and repair only missing access. Recover Blastoise client files through [Personal SSH file recovery](#personal-ssh-file-recovery).

## Rotom Codex outbound SSH administration

**Current, verified 2026-12-14:** Rotom runs locally as the existing `codex` account (`1003:1003`) and does not SSH to itself. Its `/home/codex/.ssh/config` has `codex-gateway` (`192.168.1.1`), `codex-nas` (`192.168.1.70`), and `codex-pve` (`192.168.1.68`) aliases for direct SSH to each destination's existing `codex` account. Each alias selects its own `id_ed25519_codex_{gateway,nas,pve}` Ed25519 key under `/home/codex/.ssh`, with `IdentitiesOnly yes`, no SSH agent, password or keyboard-interactive authentication disabled, strict host-key checking, and agent forwarding disabled. Each private key is `codex:codex` mode `0600`. Rotom's existing RS-scoped GitHub SSH identity and alias remain separate.

The three destination host-key fingerprints were compared with output from Wartortle's existing verified dedicated sessions before adding the matching entries to Rotom's `known_hosts`. Jared's Wartortle transcripts showed the expected destination `codex` identity, home and key-file modes, `sudo` group and password-prompted full sudo with the existing 120-minute global timestamp, `sshd -t` without reported errors, and effective public-key-only `codex` SSH. NAS retained the `root` and `unifi-drive-ssh` allowlist and the restricted rsync `ForceCommand`; Jared's personal `gateway` and `nas` root logins and `pve` login as `jared` worked. Jared executed the PVE-side key append. No destination account, sudo rule, SSH daemon policy, or personal key was changed.

Rotom's direct `ssh -G` checks selected the intended account, address, and single key for each alias. All three key-only logins returned the expected host and `codex` UID; one unrelated Rotom key was rejected on each destination. Each matching public key was present in its destination `authorized_keys`, which retained the two earlier client keys and remained `codex:codex` mode `0600`. From Rotom, Jared entered the existing `codex` password at `sudo -v` on each destination; `sudo -n id -u` returned `0` from a separate connection. After `sudo -K`, a fresh noninteractive sudo attempt required a password on all three. Each host reported zero failed systemd units. Gateway and NAS reboot or firmware-update persistence remains untested.

For a new or repaired Rotom client path, follow the [identity and access preflight](#outcome-boundaries-and-preflight) and the applicable [targeted repair and verification contract](#targeted-repair-verification-and-recovery); change server policy only if separately authorized and the preflight shows it is missing. Verify the destination host key against an independent trusted session before changing Rotom host trust, preserve all existing authorized keys, and append only the matching Rotom public key. Use `ssh -G` and a direct key-only login from Rotom, reject an unrelated key, confirm Jared's independent personal access, and test password-prompted sudo plus separate-session use and ticket clearing. **PVE destination administration remains Jared-executed.** Keep the Gateway and NAS appliance restrictions and personal recovery paths intact. Do not use Jared's credentials or another host as a proxy. Rotom's native `codex` account administers itself locally and must not SSH to itself. Jared's separately requested personal `jared`-to-local-`codex` path is a proposed, unimplemented exception described in [Rotom-side SSH client and access register](#rotom-side-ssh-client-and-access-register); this does not authorize self-SSH by native Codex or the AI assistant.

## Remote Desktop Commander restricted SSH diagnostics

For a four-machine ChatGPT usage walkthrough, see the [supplementary Desktop Commander guide](../guide/ChatGPT-Desktop-Commander.md#quick-start-in-chatgpt). This section remains the authority for remote access, restrictions, verification, and repair.

### Outcome, scope, and current state

ChatGPT's existing Remote Desktop Commander agent runs on Rotom as locked `desktopcmd`, not as `codex`. It may run only the fixed `identity`, `health`, and `resources` diagnostics on each destination through a distinct, source-restricted SSH key. The authoritative dispatcher source is [`internals/tooling/desktopcmd-diagnostics`](https://github.com/jaredwines/rotom-support/blob/main/internals/tooling/desktopcmd-diagnostics). It accepts exact command names only, uses fixed arguments, and rejects all other requests with exit `126`. Do not add arbitrary paths, logs, shell evaluation, sudo, service changes, or credential output to this interface. Desktop Commander's allowed-directory and blocked-command settings are not the SSH security boundary.

When native Codex is unavailable, ChatGPT can and should use its connected, authorized Desktop Commander agent for these three read-only diagnostics on a destination whose restricted path is verified and reachable. The Codex CLI does not need to run for this path; `codex` is the destination SSH account name. If the agent, host trust, or destination access is unavailable or unverified, report the limitation and use only separately authorized monitoring or guidance. This path does not grant administrative work, arbitrary commands, or a substitute for independent recovery if Rotom is unavailable.

**Current, verified 2026-12-15:** Gateway, NAS, and PVE have root-owned, mode `0755` copies at `/usr/local/sbin/desktopcmd-diagnostics` whose SHA-256 matches the tracked source. Each existing `codex` account has one `from="192.168.1.69",restrict,command="/usr/local/sbin/desktopcmd-diagnostics"` public-key entry in its mode `0600` `authorized_keys`, alongside preserved prior entries. Metadata-matched pre-append copies are `/home/codex/.ssh/authorized_keys.before-desktopcmd` on all three hosts. Rotom `desktopcmd` has a private mode `0700` `/opt/desktop-commander/.ssh` with three distinct Ed25519 key pairs, mode `0600` private keys, mode `0600` `config` and `known_hosts`, and direct `codex-gateway`, `codex-nas`, and `codex-pve` aliases. Its host keys matched the already independently verified Rotom trust entries before installation. Jared explicitly directed Codex to perform this PVE installation as a task-specific exception to the standing **PVE — Jared executes** boundary; that boundary remains for later PVE work.

Rotom's `desktop-commander.service` is active as `desktopcmd` with `NoNewPrivileges=yes` and `PrivateTmp=yes`. Its root-owned `/etc/systemd/system/desktop-commander.service.d/20-filesystem-sandbox.conf` adds `ProtectSystem=strict`, `ProtectHome=yes`, and `ReadWritePaths=/opt/desktop-commander`. The agent can write its own state and workspace under `/opt/desktop-commander` and private temporary files, while `/home`, `/root`, and `/run/user` are hidden and the non-API host filesystem outside the write allowance is mounted read-only within the unit. These systemd controls do not reduce the agent's access to its own SSH private keys or replace destination forced-command restrictions. An isolated transient-unit probe passed before activation. The actual agent reconnected after restart; from the connected ChatGPT Desktop Commander tool, all three approved diagnostics returned output on all three destinations, unknown requests were denied on all three, `/home/codex` was hidden, `/etc` was read-only, and `/opt/desktop-commander` remained writable. This was tested while native Codex was running; a separate ordinary ChatGPT session with Codex stopped remains unverified.

### Routine ChatGPT use and agent recovery

**Read-only**

In an authorized ChatGPT conversation with the connected Remote Desktop Commander agent, select the online Rotom device and run `ssh -o ConnectTimeout=8 codex-gateway identity`, `ssh -o ConnectTimeout=8 codex-nas identity`, or `ssh -o ConnectTimeout=8 codex-pve identity` as appropriate. Confirm that `identity` names the intended host; then replace `identity` only with `health` or `resources` for the same exact alias and check the expected output. The Codex CLI need not be running, but that independence has not been tested by stopping Codex during an ordinary ChatGPT session. Do not use this path as a Rotom-outage recovery route.

If the Rotom device is offline, first check the agent service through an independent authorized Rotom administrator path. If the destination is unreachable, inspect network and service status from an independently verified path; if a host key changes, stop and verify it independently before changing trust. Do not use a personal credential, proxy, unrestricted key, or looser host-key setting to make a failed diagnostic work. After an agent restart, Rotom or destination reboot, SSH/key change, or Gateway/NAS firmware update, repeat the allowed-command checks and one denied request on each affected destination. Reboot and firmware persistence remain untested; do not force a reboot or update solely for this check.

**Changes Rotom**

For a separately authorized repair of the systemd sandbox, compare the live unit and drop-in to this recorded contract, verify that the agent's required writable state remains under `/opt/desktop-commander`, and test candidate settings with an isolated transient unit before activation. Validate the merged unit with `systemd-analyze verify desktop-commander.service`, then restart only this service and verify the online device, all three destinations, and the filesystem restrictions. If the new drop-in prevents startup or diagnostics, remove only `/etc/systemd/system/desktop-commander.service.d/20-filesystem-sandbox.conf`, reload systemd, restart this service, and verify its previous behavior; preserve the original main unit and all SSH keys. A future application update may require a new writable path and must be checked before changing this allowlist.

### Entry conditions, preflight, and stop conditions

Use this procedure only for a separately authorized change to this restricted interface. The existing `codex` outbound paths and Jared's personal access remain separate. Before changing an endpoint, inspect the live agent identity and service, exact key/config ownership and mode, destination `codex` account and `authorized_keys`, `sshd -t` and effective `sshd -T -C` policy, the destination dispatcher and its source hash, Rotom's route source address, and independently trusted destination host key. On NAS, preserve the `root`, `unifi-drive-ssh`, and `codex` allowlist and the UniFi Drive restricted rsync Match. Record exact prior files and metadata. Do not proceed if a key or dispatcher already exists unexpectedly, host trust differs, source IP differs, authorization or sudo is unavailable, or independent recovery is unverified. Never borrow `codex` private keys, run the agent as `codex`, or use a proxy or personal credential fallback.

### Targeted change, verification, and recovery

**Changes Rotom**

Keep the existing `desktopcmd` systemd service identity and hardening. Place a separate key per target under its private `.ssh` directory. Configure each alias for its exact destination `codex` account and key, `IdentitiesOnly yes`, `BatchMode yes`, password and keyboard-interactive authentication disabled, `StrictHostKeyChecking yes`, the independently checked Ed25519 host key, no forwarding or proxy, and no requested TTY. Inspect `ssh -G` as `desktopcmd` before connecting. Preserve `/home/codex/.ssh` untouched.

**Credential-sensitive**

On Gateway and NAS, install the reviewed dispatcher source as root-owned mode `0755` at the exact path above. After comparing the current key file and retaining a metadata-matched backup, append only the matching `desktopcmd` public key with the `from`, `restrict`, and forced-command options shown above. Preserve existing keys, account groups, sudo, SSH daemon policy, and UniFi vendor rules. The dispatcher executes as the destination `codex` account, which retains full password-prompted sudo; the forced-command key restriction is essential and must never be replaced by an unrestricted entry.

**PVE — Jared executes**

For a later PVE repair, review the Rotom PVE key and dispatcher source, repeat the PVE preflight from an independently verified administrator path, then repair only the missing root-owned dispatcher or matching restricted public-key entry under separate authorization. Retain the prior key file and session, and verify from the actual Desktop Commander agent. The 2026-12-15 installation was a one-task exception explicitly authorized by Jared; it does not expand future PVE authority.

**Read-only**

From Desktop Commander, run each allowed diagnostic on an activated host and check the exact output. Verify that an unknown request, empty shell request, sudo request, SFTP, PTY allocation, and forwarding are denied; confirm an unrelated key is rejected and the previous Rotom `codex` connection still works. Confirm `desktopcmd` cannot read `/home/codex/.ssh/config`, the agent still runs only as `desktopcmd`, active dispatcher hashes match the tracked source, and no protected value was returned. Gateway and NAS passed the allowed, denied, unrelated-key, existing-client, and service-isolation checks on 2026-12-14. PVE passed the allowed diagnostics through the actual Desktop Commander agent and the command, empty-shell, sudo, SFTP, PTY, and forwarding denials on 2026-12-15; its existing Rotom `codex-pve` connection worked, and an unrelated Gateway-only key was rejected at authentication. Independent Wartortle/Blastoise client sessions were documented earlier on 2026-12-14 but were not retested in this implementation.

If a new key fails, remove only its exact added line and compare `authorized_keys` to the retained backup; if a dispatcher fails, restore its exact prior file or remove only the newly installed copy after the key is removed. Do not reset or replace unrelated SSH policy. Recheck after an agent, key, account, sudo, SSH, network, Rotom reboot, destination reboot, or Gateway/NAS firmware update. Reboot persistence on all hosts and Gateway/NAS key and dispatcher persistence across firmware updates remain untested; inspect and repair only what is missing through an independently verified path.

## Codex interactive shell configuration

### Outcome, entry conditions, and exclusions

The current Zsh and user-scoped [Oh My Zsh](https://github.com/ohmyzsh/ohmyzsh) standard applies to the existing `codex` accounts on Rotom and PVE: `robbyrussell`, the `git` plugin, and automatic updates disabled. Jared accepted `/bin/bash` as the final interactive login shell for the existing Gateway and NAS `codex` accounts. The active server implementation is complete with those host-specific shells; appliance Zsh installation is not an outstanding requirement. Explicit Bash shebangs and Bash automation remain Bash. This procedure does not change personal users, credentials, SSH or sudo policy, service accounts, or appliance firmware. Any further Gateway or NAS shell change requires separate authorization. PVE administration remains **Jared-executed** under the existing identity contract.

### Read-only preflight and stop conditions

**Read-only**

Confirm the target `codex` identity and current NSS shell with `id codex` and `getent passwd codex`; inspect its home, existing `.zshrc`, `.zprofile`, `.zshenv`, and `.oh-my-zsh` before writing. Check `command -v zsh`, `zsh --version`, `/etc/shells`, package availability, user home ownership and persistence, Git and upstream access, and the independent personal or console recovery path. Keep an existing Bash or administrator session open. For an appliance, establish firmware compatibility and package and account persistence through updates before installing or selecting Zsh. An APT candidate alone does not establish appliance support or persistence. Stop the affected host on an unsupported package path, unavailable package, ambiguous pre-existing configuration, unverified recovery, or permission failure. Do not force a UniFi appliance overlay or change package sources to satisfy this procedure.

### Smallest targeted action and verification

**Changes Rotom**

Reuse a working Zsh binary and compatible Oh My Zsh checkout. For a new checkout, clone only the official upstream repository into `codex`'s home, verify the Git origin and revision, and confirm the selected theme and plugin exist. Preserve any existing shell configuration before editing. Configure `.zshrc` with `ZSH="$HOME/.oh-my-zsh"`, `zstyle ':omz:update' mode disabled`, `ZSH_THEME="robbyrussell"`, `plugins=(git)`, and `source "$ZSH/oh-my-zsh.sh"`. Test `zsh -n ~/.zshrc` and a fresh interactive Zsh for the theme, plugin, update mode, Codex path, sudo path, and Bash path **before** changing the NSS login shell. Use the verified path from `/etc/shells` for the targeted `codex` shell change; never alter another account. Test a fresh interactive login, a noninteractive shell, explicit Bash scripts, Codex CLI, `rs`, sudo entitlement and password requirement, and independent recovery. Restore the recorded prior shell from the retained administrator session if the new login fails; preserve the user configuration for diagnosis. Recheck after Zsh, Oh My Zsh, login, firmware, or appliance updates.

**Current, verified 2026-12-14:** Rotom `codex` has `/usr/bin/zsh` 5.9 as its NSS login shell. Its new `/home/codex/.oh-my-zsh` is a `codex`-owned checkout of official upstream commit `119916dfc2629d3878b9b7ab33282249ac1856e1`; `.zshrc` is `codex:codex` mode `0644` with the settings above. A fresh local interactive login loaded the theme, git alias, and disabled update mode; Codex CLI `0.163.0`, `rs`, sudo, and Bash were reachable. A noninteractive Zsh and an explicitly invoked Bash command ran. Inbound SSH from an independent client, reboot persistence, and a fresh password-prompted sudo test after ticket clearing were not observed in this session. The prior shell was `/bin/bash`; an existing Bash session was retained during the change.

**Gateway and NAS — Bash accepted 2026-12-14:** Both `codex` accounts remain `/bin/bash`, with no Zsh or Oh My Zsh installed. The earlier read-only compatibility preflight stopped an appliance Zsh installation; Jared's final decision accepts this Bash configuration and closes that proposed installation. Gateway firmware reported `6.0.19`; its overlay-backed root and home and APT metadata showed Zsh candidate `5.9-8+b25`. A read-only APT simulation would add `zsh` and `zsh-common`, but did not install either. NAS also uses an overlay-backed root and home; its current APT metadata has no Zsh candidate, and its firmware version remains unestablished. On both appliances, the enabled `/sbin/ubnt-dpkg-restore` post-firmware-update hook selects packages from `/etc/default/ubnt-dpkg-support`, which excludes Zsh. That vendor mechanism does not establish a supported persistence path for Zsh or the `codex` shell across firmware updates. No appliance package, shell, account, or user configuration was changed. Any future Gateway or NAS shell change needs separate authorization and a recheck of firmware, supported package method, persistence, and recovery. Retain the existing Bash and personal administrator paths.

PVE current, verified 2026-12-14: Jared explicitly authorized direct Phase 5 PVE shell work through `pve-codex` as a task-specific exception to the standing Jared-executed administration rule. The `codex` NSS login shell is now `/usr/bin/zsh` 5.9. Its previously absent `.oh-my-zsh` was cloned from official upstream at commit `119916dfc2629d3878b9b7ab33282249ac1856e1`, and `.zshrc` is `codex:codex` mode `0644` with the standard settings above. The private `0700` home is on PVE's ext4 root filesystem; newly cloned startup code was made non-group-writable. A Bash SSH session was retained during the change. A fresh interactive `pve-codex` login loaded `robbyrussell`, the git alias, and disabled update mode. Noninteractive SSH used Zsh 5.9; an explicit Bash script ran. Existing sudo policy still allowed UID `0` with a prior ticket and required a password after `sudo -K`; zero failed systemd units were reported. The Codex CLI is not installed on PVE; Rotom's Codex reached PVE through the verified alias. Reboot persistence, a fresh password-prompted sudo authorization, and independent personal recovery were not rechecked in this session. Standing PVE administration remains Jared-executed outside this explicit Phase 5 exception.

## Infisical Credential Workflow

**Current, verified 2026-12-07:** Use the self-hosted Infisical **Rotom Credentials** project, `prod` environment, for the 17 migrated Rotom secrets. The separate personal vault is outside this project. The Infisical machine identity **Rotom AI Assistant** has organization role `no-access` and project role `member` (read/write). Its Universal Auth credential is in `/srv/rotom/secrets/rotom-codex/infisical-machine.env`, owned `root:jared`, mode `0640`. The Infisical CLI is installed at `/usr/bin/infisical`. No MCP server or custom lookup helper is used.

### Choose Infisical or a local secret file

| Need | Source |
|---|---|
| An AI assistant needs a Rotom login or API credential for an authorized task | Retrieve the matching exact secret from Infisical. Add a missing credential only when the task explicitly includes adding it, after identifying the account and scope; otherwise report the missing key. Do not import every service secret by default. |
| A service, Compose definition, backup job, or Infisical CLI bootstrap reads a protected host file | Keep the exact required file under `/srv/rotom/secrets` (or its documented system path), with its existing owner, mode, and mount. Add a local file only when the consumer requires one. Infisical does not currently inject these runtime inputs. |
| Both need the same credential | Keep both deliberate copies. Identify the actual account and whether the local file is a runtime input or recovery copy; similar service names do not prove two values are the same credential. |

For an authorized credential change, inspect the consumer and its service-specific procedure first. Change the account or runtime input through that procedure, then update each deliberate copy and verify the intended login or service without displaying values. A change in Infisical alone does not change a running service; a local-file edit may require a separately authorized reload or restart. If copies disagree or the authoritative value is unclear, stop and report the exact service and key or path; do not overwrite, rotate, delete, or widen access merely to make them match. Keep service-runtime files even when a matching Infisical copy exists.

When a Rotom task reaches a login prompt or clear authentication failure, look up only the matching exact key in Infisical. Routine retrieval needs no additional approval. A connection, service availability, TLS, or certificate error alone is not a reason to retrieve credentials. If the key is missing or incomplete, or login is rejected, report the service and key name; do not rotate a password unless Jared explicitly directs it. Keep values out of RS, chat, recorded terminal output, command arguments, and logs. A credential may enter the AI assistant's context when needed for the authorized login; do not claim otherwise. Existing service-runtime secret files, owners, modes, and mounts stay unchanged.

Keep one secret per application login with name `ROTOM_<SERVICE>[_<ACCOUNT>]_CREDENTIALS`, uppercase with underscores. Its value has separate `User:` and `Password:` lines. Use a concise secret description for the service and login context without values. For a non-login secret use `ROTOM_<SERVICE>[_<ACCOUNT>]_<FIELD>`, such as `ROTOM_RESTIC_REPOSITORY_PASSWORD`. Do not change or rotate the Restic repository password as routine work; it may be copied when authorized.

### Provision a new authenticated Web UI

**Outcome and scope:** For each newly installed Docker or non-Docker application with an authenticated operator-facing Web UI, establish and verify its administrator login before enabling a public route. Intentionally public websites, background-only workloads, and existing application accounts are outside this first-install procedure. This procedure does not authorize installing an application, resetting an existing password, changing another user's access, or creating a Caddy route. Use the application's owning deployment procedure and [document 03](03-Network-and-Domains.md#add-and-verify-a-web-ui-route-in-caddyui) for those separately intended actions.

**Current inputs and authorization:** In the **Rotom Credentials** project, `prod` environment, the ordered installation choices are `ROTOM_PRIMARY_CREDENTIALS`, `ROTOM_SECONDARY_CREDENTIALS`, then `ROTOM_TERTIARY_CREDENTIALS`. Each is a protected `User:` and `Password:` pair. Password reuse across applications is an accepted owner decision; it means compromise or rotation of one pair can affect every application using it. The verified application login is recorded separately under the existing `ROTOM_<SERVICE>[_<ACCOUNT>]_CREDENTIALS` rule. A ticket or available credential alone does not authorize a service or account change. Preserve the application's supported recovery path and existing users.

**Read-only**

**Preflight:** Identify the exact new application, its service owner, installation authorization, Web UI listener, intended public or private hostname, persistence, first-run account mechanism, vendor default accounts, and administrator/recovery behavior. Inspect its current state and supported documentation before any write. Confirm the selected Infisical entries exist and have nonempty `User:` and `Password:` fields through the protected single-secret workflow below; do not print values or broadly export secrets. Check whether `ROTOM_<SERVICE>[_<ACCOUNT>]_CREDENTIALS` already exists and whether the account already exists in the app. If either exists, reconcile it as an existing credential rather than replaying first-run setup. Keep a new Web UI on a loopback or otherwise restricted listener until authentication is verified; a Homepage card or hostname does not establish access control.

**Stop conditions:** Stop before account or route changes if a required source credential is unavailable or malformed, all three pairs fail the app's documented rules, the app has an existing account or data whose ownership is uncertain, an installation step may reset an account, recovery access is unverified, the intended exposure is unclear, the direct listener is unintentionally reachable, or the app would require weakening its authentication policy. Do not turn a failed setup candidate into repeated login attempts that could lock an account. Do not infer that a healthy container or HTTP response proves authentication.

**Credential-sensitive**

**Smallest targeted action:** Use the application's native first-run configuration, CLI, or API when its account-creation semantics are documented and safe. Try the ordered pairs only as new-account choices, moving to the next when the app rejects the preceding pair's username or password rules. Keep values out of command arguments, logs, RS, RC, and chat. Do not add a broad secret mount or put a credential in Compose. When no safe automated method exists, keep the route disabled and use the supported manual first-run UI with the same ordered choices. If all three are unsuitable, stop for a service-specific compatible credential decision rather than weakening policy or inventing a fourth shared pair. An application-required local runtime file remains under its established protected service path and ownership contract; Infisical does not inject runtime inputs by default.

**Verification and recording:** Sign in with the selected account and verify its administrator role and recovery access before changing any default account. Then replace, remove, or disable insecure vendor defaults through the application's supported mechanism and verify those defaults no longer authenticate, without deleting an unrelated user. Record the exact working `User:` and `Password:` pair in the per-application Infisical entry and verify an exact-key retrieval without displaying the value. In that protected entry's description, record the selected tier and account context without values so a later tier change can identify affected applications. Verify unauthenticated direct access is limited to the expected login or denial, and only then follow document 03 to enable and test the intended route. Confirm the app, existing users, and unrelated routes still work.

**Safe stop, recovery, and evidence:** If account setup or Infisical recording fails, leave the route disabled and preserve the app's state for its owning recovery procedure; do not reset, delete, or overwrite an uncertain account or secret. If route verification fails, preserve the previous route state and use document 03 diagnosis. Changing a shared tier later requires identifying every dependent per-app entry and coordinating each application's credential update and verification before retiring the old pair; changing the Infisical source alone does not update app accounts or deliberate copies. Retain only the application, account role, selected tier name, exact secret key name, method, sanitized sign-in/default-account results, exposure decision, verification vantage point, and unresolved checks. Revalidate this procedure after changes to Infisical access, credential format, installation flow, application authentication, Caddy policy, or shared-tier values.

### Find and read one requested secret

**Credential-sensitive**

In a private terminal session with tracing off, load the protected environment file, capture a short-lived Infisical token, and retrieve one exact key with the installed CLI. The commands contain no credential value. Capture output in memory if it should not appear on screen, then clear the session variables. `infisical secrets get` emits the value, including both `User:` and `Password:` for a login. Never run a broad export or print the environment file.

```bash
set +x
source /srv/rotom/secrets/rotom-codex/infisical-machine.env
INFISICAL_TOKEN=$(infisical login --method universal-auth --plain --silent)
export INFISICAL_TOKEN
credential=$(infisical secrets get ROTOM_EXACT_NAME --env prod --plain --silent)
# Use the captured credential only for the requested task; do not echo it.
unset credential INFISICAL_TOKEN INFISICAL_UNIVERSAL_AUTH_CLIENT_SECRET
```

Replace `ROTOM_EXACT_NAME` with the one requested key. For an authorized create or update, preserve the same naming, value, and description rules and verify by key name without displaying its value. Do not use the machine identity to edit another project. A disposable key was created, read, updated, and deleted through this identity; one direct CLI lookup matched the migrated source value in memory. Project listing showed only **Rotom Credentials**. The free edition rejected a trusted-IP restriction, so this identity has no IP allowlist; keep the local credential file protected and use its one-hour access tokens.

### Personal SSH file recovery

**Current checks and earlier evidence, 2026-12-14:** In Rotom Personal Recovery `prod`, `/ssh/Wartortle` contains 23 secrets and `/ssh/Blastoise` has 27 accessible names. A broad Blastoise export listed 25, but direct personal CLI lookups succeeded for both omitted `UNASSIGNED_ID_ED25519_ROTOM_WINDOWS_{PRIVATE,PUBLIC}` names; this task did not edit that folder. Wartortle `SSH_CONFIG` was updated for `codex-*` aliases, retrieved, decoded, and byte-compared with its final file. `/ssh/Rotom` previously contained the existing RS GitHub key pair and a newly added `SSH_CONFIG` for `/home/codex/.ssh/config`; its retrieved and decoded bytes matched that file. Blastoise completed its client-local rename after an earlier blocked write and rollback. The existing `SSH_CONFIG` entry was updated through Jared’s personal Infisical access, then retrieved and decoded on Blastoise; its 1,796 bytes matched the final client file exactly, with SHA-256 `78025A14AE0F6215C4F391C2D17173EBA84182C8760FE935A957102303A523CE`. The update modified the existing secret rather than deleting or recreating it; 27 entries were reported at that earlier check. The eight `ID_ED25519_CODEX_{ROTOM,GATEWAY,NAS,PVE}_{PRIVATE,PUBLIC}` values and updated `SSH_CONFIG` in each folder are Base64 of the client files' exact bytes. Wartortle's original upload reported eight new and one updated secret; a later authenticated Jared personal CLI retrieval decoded and matched all nine to the Mac files byte for byte. Jared's Blastoise Codex handoff reports the official Infisical CLI installation, personal CLI login, eight new key secrets and updated `SSH_CONFIG`, and retrieval/decode comparison of all nine values against the Windows files byte for byte. Its owner-only temporary import file and directory were removed and their absence verified. The Blastoise upload and byte checks are owner-supplied results, not independently repeated from this Mac. The historical 2026-12-09 recovery validation below covers only the then-existing files. A newer scheduled backup of either folder has not been verified.

**Expansion completed and verified 2026-12-14:** After an initial stop on absent destinations, Jared authorized creating production `/ssh/Gateway` and `/ssh/NAS` in Rotom Personal Recovery. The final folders contain 30 Rotom, 11 Gateway, and 13 NAS entries. Fifty entries were added; the three prior Rotom entries and the one Gateway entry were byte-checked against their sources before upload and retained unchanged. All 54 final values decoded from Base64 to the exact source bytes. Fifteen private/public key pairs parsed and matched their public files; all source files matched their pre-upload bytes afterward. The one-at-a-time owner-only staging files were removed from memory-backed storage. Jared's personal CLI could read the entries, while the separate Rotom AI Assistant machine identity was denied a read from the personal project after upload. This is a direct project-access check, not a full membership audit.

The source inventory includes two Jared-owned and four `codex`-owned Rotom Ed25519 client pairs, plus three root-owned SSH host identity pairs on each of Rotom, Gateway, and NAS. Rotom's distinct Jared and `codex` client configs, known-host files, authorized-key files, and applicable historical copies are included. Gateway and NAS include their separate root and `codex` authorized-key files; Gateway's root known-host file and NAS's three server configuration fragments are included. Each folder also includes its server and system client SSH configs. Generic `/etc/ssh/moduli` was excluded; it is neither a host identity key nor a host-specific recovery configuration. The dedicated Gateway and NAS aliases logged in as `codex` with strict host-key checking. These checks do not prove that every stored key is still authorized by a destination or that the appliance files survive firmware updates.

**Historical, verified 2026-12-09:** Jared's separate Secrets Management project **Rotom Personal Recovery** (`rotom-personal-recovery`, ID `bd665810-118c-46a6-bb40-785996c7c260`) contains `prod` folders `/ssh/Blastoise` (19 files) and `/ssh/Wartortle` (15 files). Each secret is Base64 of the exact original file bytes, not a ready-to-use plaintext key. An authenticated personal CLI session retrieved all 34 values; decoding them into temporary `0700` `.ssh` directories produced byte-for-byte matches and 13 matching private/public key pairs. The **Rotom AI Assistant** machine identity was not granted this project's access as part of the import; a read attempt with its Universal Auth token was denied. Do not use its Rotom Credentials token for these files. Project membership should be rechecked before relying on that access boundary. After a second exact-byte comparison, the 34 protected staging files under `/home/jared/.local/share/rotom-recovery/ssh-keys` and their now-empty staging directories were removed. The old `/home/jared/seafile/shared-folder/ssh-keys` sync path was absent. Jared then authorized clearing the entire `shared-folder` library history because Seafile's supported cleanup is library-wide. The cleanup removed 12 entries visible through the older trash interface; 16 rows persisted in the newer `FileTrash` table, including three key-folder matches, so those exact-library rows were also deleted. Both trash views then reported zero entries, the live key folder remained absent, and the current file remained present with the client synchronized. This was a Seafile logical-history cleanup, not a garbage-collection or backup deletion; older storage blocks and NAS/Restic recovery points were not checked or altered. Originals on the client machines were reported by Jared but not independently rechecked.

Names are uppercase with underscores: `config` → `SSH_CONFIG`, `known_hosts` → `KNOWN_HOSTS`, and `id_ed25519_<target>` plus its `.pub` → `ID_ED25519_<TARGET>_PRIVATE` and `_PUBLIC`. Blastoise has targets `GATEWAY`, `GITHUB`, `NAS`, `PVE`, `ROTOM`, and `STEAMDECK`; Wartortle has `GATEWAY`, `GIT`, `NAS`, `PVE`, `ROTOM`, and `STEAMDECK`. Blastoise's unused `id_ed25519_rotom_windows` pair is `UNASSIGNED_ID_ED25519_ROTOM_WINDOWS_PRIVATE` and `_PUBLIC`. Historical files are `HISTORY_CONFIG_BEFORE_USER_FIX`, `HISTORY_CONFIG_TXT` (Blastoise only), and `HISTORY_KNOWN_HOSTS_OLD` (both). The empty Wartortle `.ssh/agent` directory is not stored. These names identify the source files, not a promise that every target still accepts the key.

For Rotom, Gateway, and NAS server recovery, names retain the uppercase convention and distinguish source accounts. Rotom `codex` keys use `CODEX_ID_ED25519_CODEX_<TARGET>_{PRIVATE,PUBLIC}`; Jared's use `JARED_ID_ED25519_<TARGET>_{PRIVATE,PUBLIC}`. The pre-existing Rotom RS GitHub pair retains `ID_ED25519_ROTOM_CODEX_RS_GITHUB_{PRIVATE,PUBLIC}`. Each root-owned host identity pair uses `SSH_HOST_<TYPE>_KEY_{PRIVATE,PUBLIC}`, with `TYPE` `ECDSA`, `ED25519`, or `RSA`. `SSH_CONFIG` remains Rotom `codex`'s client config; `JARED_SSH_CONFIG` is Jared's. `SSH_CONFIG_SYSTEM` and `SSHD_CONFIG` identify `/etc/ssh/ssh_config` and `/etc/ssh/sshd_config`. Authorized-key and known-host entries carry `CODEX_`, `JARED_`, or `ROOT_` prefixes. Historical Rotom client copies carry `CODEX_HISTORY_` or `JARED_HISTORY_`; NAS server fragments use `SSHD_CONFIG_D_<UPPERCASE_FILENAME>`. Decode to the documented original path and owner in an isolated recovery area before any separately authorized replacement.

A 2026-12-09 read-only check on Rotom retrieved `SSH_CONFIG` and `ID_ED25519_ROTOM_PRIVATE` from each personal folder without displaying values. A representative `ROTOM_RESTIC_REPOSITORY_PASSWORD` read through the existing machine identity succeeded, and the local Rotom Restic password file, Cloudflare API-token file, and Caddy certificate storage were present. Jared then reported that direct client-side recovery access to PVE and the NAS worked; the client command transcript and an actual Rotom-outage test were not supplied. Infisical is hosted on Rotom, so these live checks do not make its secrets available before Rotom or Infisical is restored. Jared accepted this level of evidence for the selected on-site checklist; preserve the surviving client keys and independent Rotom recovery access.

For recovery, first use a surviving client or server copy if available. If recovering from Infisical, sign in as Jared to the restored or live `https://secrets.rotom.casa` instance, select **Secrets Management → Rotom Personal Recovery → Production → ssh**, then choose the source host folder. Decode each Base64 value into an isolated owner-only recovery directory and compare it byte for byte with any surviving source before replacement. Restore the original filename, account ownership, and private/public modes only under a separately authorized host recovery procedure; do not replace a working `.ssh` tree or SSH host identity in place from the vault alone. The CLI example below retrieves one Blastoise private key into an isolated directory on Rotom without displaying its value. It requires a current personal CLI login and writes the recovered private key; change the folder, name, and output path for other files.

**Credential-sensitive**

```bash
set -o pipefail
umask 077
mkdir -m 700 -p "$HOME/ssh-recovery-check"
infisical secrets get ID_ED25519_ROTOM_PRIVATE --env prod --path /ssh/Blastoise \
  --projectId bd665810-118c-46a6-bb40-785996c7c260 \
  --domain https://secrets.rotom.casa/api --expand=false --plain --silent | \
  base64 --decode > "$HOME/ssh-recovery-check/id_ed25519_rotom"
chmod 600 "$HOME/ssh-recovery-check/id_ed25519_rotom"
ssh-keygen -y -P '' -f "$HOME/ssh-recovery-check/id_ed25519_rotom" > /dev/null
```

If retrieval, decoding, or key validation fails, keep the working client files unchanged and remove only the exact failed recovery output. A successful key parse does not prove server authorization; test the intended SSH alias separately before replacement. Do not expose key text in RS, chat, terminal output, logs, or command arguments. Revalidate this inventory and retrieval path after key rotation, project permissions, Infisical restore, or client SSH config changes. Infisical runs on Rotom, so an unavailable Rotom cannot serve these keys until Infisical is restored; preserve independent access to Rotom recovery credentials.

<a id="1-current-identity-and-access-model"></a>

## Current Identity and Access Model

### Human administrators

| Host | Account | Current access |
|---|---|---|
| Rotom | `jared` | Primary human administrator; ordinary password-prompted sudo and personal GitHub access. The former `jared`-specific global sudo timestamp rule was retired on 2026-12-14 |
| Rotom | `codex` (`1003:1003`) | Regular account with password-prompted sudo and password-or-key SSH login on Rotom; dedicated key-based SSH access from Wartortle and Blastoise, direct dedicated outbound SSH to Gateway, NAS, and PVE, and the active `/home/codex/projects/rotom-support` checkout. Its RS GitHub operations use the AI Rotom App; the former RS-scoped deploy key remains a recovery credential |
| Rotom | `fran` (`1002:1002`) | Full sudo; groups include `users` and Docker GID `989` |
| PVE | `jared` | Primary administrator |
| PVE | `fran` (`1001:1001`) | Sudo, `users`, `systemd-journal`, and propagated PVE Administrator role |

On 2026-10-18, Jared verified key-authenticated SSH from Windows workstation Blastoise: `ssh rotom` connects as `jared`, `ssh pve` as `jared`, and `ssh nas` and `ssh gateway` as appliance `root`. The gateway and NAS root consoles are for targeted troubleshooting; routine appliance administration uses UniFi roles. These tests did not establish key persistence across appliance updates or reboots. A Blastoise key was initially authorized for PVE root in error; its subsequent removal was not confirmed. Inspect and resolve that specific authorization through the Jared-executed PVE workflow without removing unrelated keys.

Docker group membership is root-equivalent. Fran is the sole listed human Docker-group member; Jared and service identities remain outside it.

### Rotom-side SSH client and access register

Jared's current SSH client configuration on Rotom is `/home/jared/.ssh/config`, mode `0600`. These aliases are local to that file and do not define the separate Mac, Blastoise, or other-client configurations:

| Alias | Target | Account | Verified authentication from Rotom |
|---|---|---|---|
| `github.com` | `github.com` | `git` | Existing key pair `~/.ssh/id_ed25519_jared_github` and `.pub`; `IdentityFile` is explicit and `IdentitiesOnly yes` |
| `gateway` | `192.168.1.1` | `jared` | Dedicated `id_ed25519_jared_gateway` key; login verified |
| `nas` | `192.168.1.70` | `jared` | Dedicated `id_ed25519_jared_nas` key; login verified |
| `pve` | `192.168.1.68` | `jared` | Dedicated `id_ed25519_jared_pve` key; login verified |

The GitHub private key and public key have modes `0600` and `0644`, respectively. On 2026-12-17 the existing pair was renamed to `id_ed25519_jared_github` and the SSH config updated; the public/private pair matched and the effective configuration selected the renamed key. GitHub authentication was not retested after the rename. On 2026-10-20 the existing GitHub pair was corrected from the misspelled basename `d_ed25519_github` to `id_ed25519_github`; no key was regenerated and no GitHub authorization was changed. `ssh -T git@github.com` then authenticated as GitHub account `jaredwines`. The three infrastructure aliases select their dedicated Jared keys with `IdentitiesOnly yes`; key-only login was verified on 2026-12-17. Gateway and NAS appliance-account persistence across updates remains unverified. The separate `id_ed25519_codex_rotom` pair remains present and was not changed.

This register records access, not expanded authority: ordinary administration on Rotom remains local; appliance root consoles remain limited to targeted troubleshooting; and PVE work remains Jared-executed. Rotom's `codex` account runs RS GitHub operations with the AI Rotom App; its former repository-specific key remains a recovery credential; Jared's personal GitHub key stays under his account. Never copy Jared's private key into `codex` or record key contents in RS.

**Proposed 2026-12-17, owner-directed:** Jared requested `codex-rotom`, `codex-gateway`, `codex-nas`, and `codex-pve` aliases in `/home/jared/.ssh/config`, each connecting as destination user `codex` and using the Mac and Windows key basenames `id_ed25519_codex_<target>`. The existing Rotom `id_ed25519_codex_rotom` pair is present, mode `0600`/`0644`, and its public key matches its private key; its fingerprint was absent from Rotom `codex`'s `authorized_keys` during the read-only preflight. The Gateway, NAS, and PVE pairs and Jared's four requested aliases were absent. Strict dedicated Codex connections to Gateway and NAS passed the preflight; their existing `codex` homes and authorized-key files had the documented ownership and modes, public-key authentication was enabled, and Jared's Rotom key was not among their existing authorized keys. **PVE preflight, verified 2026-12-17:** Under Jared's task-specific direction, the strict `codex-pve` alias returned host `pve` and account `codex` (UID 1002). The account's home, `.ssh`, and `authorized_keys` had the expected ownership and modes; `sudo -l -U codex` showed full sudo, `sshd -t` passed, and effective policy allowed public-key and password authentication with keyboard-interactive authentication disabled. Four existing public keys were listed by fingerprint; Jared's PVE pair was absent on Rotom, so no match was present. No files, keys, or access controls changed. This was a proposed, narrowly scoped exception for Jared's personal client connection from local account `jared` to local account `codex`; it does not authorize native Codex self-SSH, proxying, agent forwarding, or broader account access. PVE destination administration remains Jared-executed outside task-specific exceptions.

**Implemented 2026-12-17; login verification outstanding:** At Jared's direction, his Rotom SSH config now has the four requested `codex-*` aliases and target-specific Ed25519 keys. The pre-existing Rotom key was retained; the three other pairs were generated as `jared`. The matching public keys were appended to each destination `codex` authorized-key file, including PVE under Jared's explicit task direction. Rotom uses `127.0.0.1` and its local Ed25519 host public key; the external hosts use the previously trusted Rotom Codex host entries. Effective `ssh -G` settings selected each intended user, address and identity with strict host checking and password authentication disabled. Jared must verify key-only logins from his account, including the local alias; the assistant did not use Jared's private credentials or self-SSH. Host trust for the local alias has not been independently confirmed, and existing recovery access and negative-key rejection were not rechecked. Preserve existing recovery paths and revalidate after key, host identity or SSH policy changes.

**Verified 2026-12-17:** At Jared’s explicit direction, key-only SSH from local account `jared` succeeded for all four aliases, returning `rotom`/UID 1003, `Cloud-Gateway-Ultra`/UID 1000, `UNAS-2`/UID 1005, and `pve`/UID 1002, each as `codex`. Strict host checking was enabled. The local host key was taken from Rotom’s own host public key; an independent host trust comparison, rejection of unrelated keys, and recovery access checks remain unverified. This task-specific verification does not change the standing native Codex self-SSH or PVE administration boundaries.

Rotom's separate `codex` SSH client aliases and verified direct Gateway, NAS, and PVE connections are recorded in [Rotom Codex outbound SSH administration](#rotom-codex-outbound-ssh-administration). Jared's personal alias table above remains specific to `/home/jared/.ssh/config`.

### Fran's Mac SSH access

On 2026-10-24, Fran's Mac was configured with a dedicated Ed25519 key at `~/.ssh/id_ed25519_pve` for PVE. Its public key is authorized only for PVE account `fran`; the client alias `pve` targets `192.168.1.68`, uses that explicit identity with `IdentitiesOnly yes`, and does not request root access. A key-only batch-mode verification with password authentication disabled returned hostname `pve` and account `fran`. `pve` was not resolvable by that Mac, so the alias deliberately uses PVE's documented LAN address rather than its hostname.

Fran's separate Rotom key and alias remain pending verification. Do not infer Rotom authorization from the verified PVE result, reuse the PVE key for Rotom, or replace existing client configuration or keys without a separately authorized, targeted change.

### Current service identities

| Domain | UID:GID | NSS home field | Active roots |
|---|---:|---|---|
| Platform | `997:5002` | `/home/platform` | `/srv/rotom/{stacks,appdata,secrets}/platform` |
| Libraries | `127:5000` | `/home/libraries` | `/srv/rotom/{stacks,appdata,secrets}/libraries` |
| Hosted Websites | `902:5004` | `/home/hosted-websites` | `/srv/rotom/{stacks,appdata}/hosted-websites` |
| Game Servers | `995:5001` | `/home/game-servers` | `/srv/rotom/{stacks,appdata,secrets}/game-servers` |
| Smart Home | `126:5003` | `/home/smart-home` | `/srv/rotom/{stacks,appdata}/smart-home` |
| Remote Desktop Commander | `1001:1001` | `/opt/desktop-commander` | Native application and workspace below `/opt/desktop-commander` |

The five `/home/<service>` directories are absent even though NSS retains those fields. Do not recreate them as deployment or recovery roots. All service accounts are locked.

<a id="2-ownership-and-permission-contracts"></a>

## Ownership and Permission Contracts

`/srv/rotom` is root-administered. Declarative `stacks/` content and any separately present script location, mutable `appdata/`, protected `secrets/`, and any explicitly retained recovery material have different ownership and exposure requirements. Preserve existing owners, modes, ACLs, and default ACL inheritance.

On 2026-10-17 named ACL entries were applied recursively under `/srv/rotom` for `jared` and `fran`: read and directory traversal, with execute also granted on files already executable. Directory default ACLs carry both named entries for new children. This includes `/srv/rotom/secrets`; it does not change service ownership. ACL masks were recalculated, potentially making pre-existing group entries effective; do not infer unchanged group access from unchanged ownership. A check found both default entries on all 5,934 directories then present, and spot checks verified access; it did not establish effective read access for every file.

Default ACLs are limited by the creation mode and later permission changes: a file created as `0600` or directory as `0700` can mask inherited named access. Use the diagnosis procedure above and authorized sudo when ordinary access is denied; no automatic ACL repair is installed or implied. The earlier recursive change under `/home` was reversed for entries in the saved pre-change ACL snapshot. Files created after that snapshot were not included in the restore. Spot checks confirmed the original home-directory ACLs and private-key modes; a complete audit of post-snapshot home items was not performed.

Smart Home Compose files retain their service ownership; check current modes and effective ACLs rather than relying on historic restrictive modes. Historical Game Servers ACL cleanup predates the 2026-10-17 named grants.

<a id="3-nas-numeric-identity"></a>

## NAS Numeric Identity

NFSv3 `sec=sys` uses numeric identity. Current storage GIDs are Platform `5002`, Libraries `5000`, Hosted Websites `5004`, Game Servers `5001`, and Smart Home `5003`.

The NAS commonly displays owner UID `988` on export roots. Rotom may map that number to an unrelated local name; interpret it numerically. Do not recursively rewrite NAS ownership merely to make displayed names look familiar.

Use the owning service identity for ordinary service-specific administration. Root, sudo, and Docker administrators remain privileged across these boundaries.

<a id="4-application-specific-boundaries"></a>

## Application-Specific Boundaries

- Command Center runs as image identity UID `10001`; no host NSS account owns that number. Its exact appdata root is `10001:5002`, mode `2770`, so the container owner can write while the Platform GID remains the owning service domain. Its secret directory is `root:5002`, mode `2750`; the exact password file is `10001:5002`, mode `0400`, and is mounted read-only. Do not normalize this exception to Platform UID `997`, broaden the secret mount, or grant Docker/NAS access.
- Sambee runs as image identity UID:GID `1000:1000`. Its Platform parent root is `platform:platform`, mode `2750`; mutable `data/` and the read-only browser compatibility override are `jared:jared`, and the protected Sambee secret directory is `root:platform`, mode `2750`. Preserve the exact application-owned database and individual protected credential files; never document or expose their contents, grant the container a host SMB mount, or broaden the secret bind.
- Seerr runs as image identity UID:GID `1000:1000` without a Compose user override. Its Libraries configuration root is `/srv/rotom/appdata/libraries/seerr/config`, created as numeric `1000:1000`, mode `0750`. Preserve that rootless boundary and the image-managed configuration ownership; do not grant it a NAS bind, Docker socket, privileged mode, or a host secret mount. Its saved integration configuration can contain protected values, so do not print or record its contents.
- Audiobookshelf runs as Libraries UID:GID `127:5000`. Its VM-local `/config` and `/metadata` roots are owned by that identity, and its only NAS write root is `/mnt/nas-libraries/audiobooks`, mode `2770`. Its root account username is `jwines760@gmail.com`; a root-only host copy of its password remains under `/srv/rotom/secrets/libraries/audiobookshelf` for private local recovery and is not mounted in the container. Use Infisical for routine AI assistant login; never record the value. Changing its username invalidates existing login sessions.
- Paperless application processes use Libraries identity; authoritative media is `/mnt/nas-libraries/documents/paperless`.
- **Seafile synchronized client data:** The enabled `seafile-client-jared.service` remains the sole sync client and owns `/home/jared/seafile/shared-folder`. Verified 2026-12-17, `/home/jared` grants `codex` traversal only (`--x`); `/home/jared/seafile` grants read/traverse (`r-x`) with a matching default ACL for descendants. The shared-folder tree grants `codex` read/write/traverse on existing directories and read/write on existing files, with default read/write/traverse ACLs on its directories for newly synchronized content. `/home/codex/seafile/shared-folder` is a Codex-owned symlink to the synchronized folder. No access to Jared's Seafile CLI state or unrelated home content is granted. Preserve Jared ownership and the sole-client arrangement. Verification confirmed tree reads and shortcut create/delete, and denied a write at the Seafile root; revalidate after ACL, client path, service identity, or symlink changes.
- qBittorrentVPN uses Libraries storage identity and a fail-closed NFS/sentinel contract.
- RomM has no Compose user override. Its broader game-library bind is read-only, while the nested ROM-upload bind is writable; browser-uploaded ROM files were observed as `root:5000`, mode `0644`. Preserve that narrow boundary and observed ownership unless an explicit ownership change is authorized and verified.
- Palworld uses Game Servers identity and VM-local state.
- Home Assistant and Homebridge use Smart Home identity and VM-local state.
- Aloha's and Jared Wines' site content is owned within Hosted Websites roots; this ownership contract is independent of whether a site container is running.

<a id="5-administrative-and-credential-boundaries"></a>

## Administrative and Credential Boundaries

- RC Git remains under `jared`; its narrow root-owned credential wrapper issues only an RC-scoped AI Rotom App token through the `codex` helper. The App private key stays `codex`-restricted. See [02 — Update Rotom Compose Configuration](02-Docker-Services.md#update-rotom-compose-configuration) for the authentication and recovery procedure.

- Rotom RS GitHub operations run as `codex` through the AI Rotom App; the former repository-specific key remains a recovery credential; Jared's Mac retains its independent RS checkout and personal GitHub access. Do not copy Jared's private key into `codex`.
- Jared's Rotom Personal Recovery project holds Base64 recovery copies of the Rotom `codex` RS GitHub key pair in production `/ssh/Rotom`, named `ID_ED25519_ROTOM_CODEX_RS_GITHUB_PRIVATE` and `ID_ED25519_ROTOM_CODEX_RS_GITHUB_PUBLIC`. The two retrieved values matched the source file bytes after decoding on 2026-12-14; no key bytes belong in RS. Recheck project membership before relying on the access boundary.
- Protected local Restic credential files remain root-only and their values are never documented. Do not change or rotate a repository password as routine work; an authorized copy may be stored in the dedicated Rotom Infisical project.
- Service secrets remain under `/srv/rotom/secrets`; the named ACL policy above gives Jared and Fran read/traverse access where effective. Preserve service ownership and avoid exposing credential contents.
- Remote Desktop Commander remains locked, has no sudo or Docker membership, and uses its existing outbound service registration without exposing its device state.
- Fran's PVE SSH key is authorized for her own `fran` account and was verified with key-only authentication on 2026-10-24. Rotom SSH authorization remains separate and unverified; password/sudo and PVE browser access do not establish it.

<a id="7-reconstruction-critical-information"></a>

## Reconstruction-Critical Information

- Preserve numeric UID/GID contracts rather than names alone.
- Preserve locked service-account status.
- Preserve root-only local secret and backup credential files. An authorized protected Infisical copy does not change local ownership or permissions; never document credential values.
- Preserve setgid and ACL behavior on service storage.
- Preserve Docker-group membership as an explicit root-equivalent grant.
- Preserve Jared's RS/GitHub identity separation from service accounts.
- Verify selected recovery material before changing an account, ownership, or home path.

<a id="8-outstanding-needs-verification"></a>

## Outstanding / Needs Verification

- Fran's separate Rotom SSH-key authorization and key-only verification.
- Blastoise's key was initially authorized for PVE root in error during the 2026-10-18 work; its removal was not confirmed. Preserve that uncertainty from the [human-administrator access record](#human-administrators). Any targeted verification or correction follows the Jared-executed PVE workflow and must preserve unrelated keys.
- The October 15 root-only pre-change NAS-recovery helper and matching shared-bridge archives were not found on the guest root filesystem in the December 9 read-only audit. Do not treat historical records of their creation as proof of current availability; document 05 owns the recovery limitation.
- NAS-side metadata persistence after a future NAS reconfiguration or update.
- Any proposed new service identity, storage GID, or privilege grant.
- The 2026-12-14 Rotom, Gateway, and NAS SSH recovery entries were uploaded and byte-checked, but the latest listed Restic snapshot preceded that upload; verify a later scheduled recovery point before claiming backup coverage. The earlier 2026-12-09 personal SSH import and later Blastoise/Wartortle updates have not been individually checked in a later Restic recovery point. The Blastoise folder's broad export omitted two entries that direct personal lookups found; do not use export count alone as a complete inventory. Seafile's `shared-folder` trash was cleared after the protected Rotom staging files and live Seafile key folder were removed or found absent. Seafile's underlying blocks, NAS snapshots, and Restic recovery points may retain older copies; no physical-erasure claim was verified. Recheck full project membership before relying on its access boundary; the client-side recovery check was owner-reported without an outage rehearsal.
- A second read-only audit on 2026-12-14 with Jared's temporary personal CLI profile found `dev`, `prod`, and `staging`; only `prod` contained SSH recovery entries. Folder listing returned 102 names across five host folders, while direct lookup found both omitted Blastoise `UNASSIGNED_ID_ED25519_ROTOM_WINDOWS_{PRIVATE,PUBLIC}` names, for 104 accessible names total. The 102 listed values decoded as nonempty Base64 file copies; the two unassigned values did not. Direct comparison with live Rotom, Gateway, and NAS sources matched 50 of 54 entries. Rotom `CODEX_KNOWN_HOSTS` contained all 12 stored lines plus one live-only line; Rotom `SSHD_CONFIG`, Gateway `SSHD_CONFIG`, and NAS `SSHD_CONFIG_D_20_CODEX_CONF` also differed. PVE had live SSH files but no personal-project folder. No vault or source file was changed. The temporary CLI profile was revoked and removed. These discrepancies need investigation before any replacement or removal; they do not establish database corruption.
- Authenticated sign-in or secret retrieval from a recovered Infisical instance remains untested. The live machine identity's disposable retrieval/write test passed on 2026-12-07; three external nodes received HTTPS `200` on 2026-12-08, and Jared supplied a cellular screenshot of the signed-in Rotom organization overview ([document 03](03-Network-and-Domains.md#2-current-access-paths)). A scoped isolated restore booted the recovered app against recovered PostgreSQL/Redis and returned health `200` ([document 05](05-Backup-and-Restore.md#6-recovery-critical-historical-evidence)); these separate checks do not establish authenticated behavior of the restored app.

<a id="6-retired-identities-and-paths"></a>

## Retired Identities and Paths

Legacy local identities and homes named `documents`, `downloaders`, `filesync`, `customapps`, `auth`, `infra`, `web`, `gameserver`, `smarthome`, `media`, and `game` are absent. Their historical numeric mappings and paths remain available through Git history and the protected change log.

Do not recreate a legacy account or home from historical documentation. First identify the current owning domain, storage GID, Compose path, recovery source, and whether NAS-side data still exists.

<a id="9-related-documentation"></a>

## Related Documentation

- [02 — Docker Services](02-Docker-Services.md)
- [04 — NAS and Storage](04-NAS-and-Storage.md)
- [05 — Backup and Restore](05-Backup-and-Restore.md)
- [06 — Maintenance and Automation](06-Maintenance-and-Automation.md)

## Maintenance and Revalidation Triggers

Follow the canonical [Runbook-First Maintenance Standard](00-Rotom-Change-Log.md#runbook-first-maintenance-standard). Revalidate after an account, group, UID/GID, home, shell, lock state, sudo rule, Docker membership, ACL, ownership, service process identity, secret boundary, SSH authorization, or NAS permission contract changes.
