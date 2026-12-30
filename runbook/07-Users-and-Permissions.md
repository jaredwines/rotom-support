# 07 - Users and Permissions

<a id="8-outstanding--needs-verification"></a>

**Documentation set:** Rotom Support
**Document role:** Canonical source for Linux accounts, UID/GID identities, groups, privileges, ACLs, and access policy
**Hosts:** PVE hypervisor `pve`, Debian VM `rotom`, Cloud Gateway Ultra, and UNAS 2
**Baseline verified:** Current state reconciled through 2026-10-15; SSH client and access evidence updated through 2026-10-24; Command Center exception verified 2026-10-24; Sambee ownership boundary verified 2026-11-09; see outstanding items for remaining verification
**Documentation updated:** 2026-12-30 — Record Semaphore's public password-only access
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
- Bring up SSH on a verified fresh replacement PVE host: use [Enable SSH on a fresh PVE install](#enable-ssh-on-a-fresh-pve-install).
- Prepare existing PVE SSH identities for USB Recovery: see the [PVE Recovery guide's USB preparation section](../guide/PVE-Recovery-Online-and-USB-Methods.md#usb-recovery-prepare-the-usb-while-rotom-and-secrets-are-available). Jared authorized unencrypted host and root SSH-key recovery copies on that USB, not in RS. The expanded builder and automated restoration have separate verification and deployment status in that guide.
- Recover everything hosted at `secrets.rotom.casa`: use [document 05 — Complete Infisical Recovery Plan](05-Backup-and-Restore.md#complete-infisical-recovery-plan). This document owns the separate project and credential access boundaries.
- Use or repair dedicated SSH access from Wartortle or Blastoise: use [Wartortle AI SSH administration](#wartortle-ai-ssh-administration) and [Blastoise AI SSH administration](#blastoise-ai-ssh-administration).
- Use or repair Rotom `ai` SSH access to Gateway, NAS, or PVE: use [Rotom AI outbound SSH administration](#rotom-ai-outbound-ssh-administration).
- Review the retired Desktop Commander interface and retained files: see [retirement evidence](#remote-desktop-commander-restricted-ssh-diagnostics).
- Configure or recover an `ai` interactive shell: use [AI interactive shell configuration](#ai-interactive-shell-configuration).

## Enable SSH on a fresh PVE install

The authorized recovery operator signs in as `root` at the physical console of the verified standalone replacement PVE 9.2 host, using the password set during installation. The bootstrap creates or verifies `jared`, `fran`, and `ai` later, at `REBUILD`. Confirm the original PVE and Rotom cannot return with conflicting identities and limit SSH reachability to the trusted management network. Record the previous unit state before changing it. The procedure brings up the installed SSH daemon using the existing configuration. Restore keys and test client access separately at the [bootstrap SSH checkpoint](../guide/PVE-Recovery-Online-and-USB-Methods.md#verify-recovery-ssh).

**Read-only**

```bash
systemctl status ssh.service ssh.socket --no-pager
systemctl is-enabled ssh.service
systemctl is-enabled ssh.socket
ss -ltnp '( sport = :22 )'
```

Stop on a missing, masked, or failed service unit, active or enabled `ssh.socket`, or an unexpected listener. Use `journalctl -u ssh.service -b --no-pager` and inspect locally. Resolve a missing package using the reviewed fresh PVE installation path. Keep the current authentication directives, key files, and firewall policy intact. If the preflight passes and `ssh.service` is already active and enabled, go straight to verification. Otherwise start and enable the installed service.

**PVE — authorized operator**

```bash
systemctl enable --now ssh.service
```

**Read-only**

```bash
systemctl is-active ssh.service
systemctl is-enabled ssh.service
/usr/sbin/sshd -t
ss -ltnp '( sport = :22 )'
```

Expect `active`, `enabled`, a clean daemon configuration check, and an SSH listener reachable only as intended by the management network policy. A listener check alone does not establish client authentication or firewall reachability. Keep the console open for recovery. On failure, stop before restoring accounts or host keys. If reverting this procedure, disable the service only if this procedure enabled it and stop it only if this procedure started it. Check the unit and listener against their recorded initial state and record the result. Review this procedure when the PVE version, SSH unit layout, management network, or bootstrap identity checks change. [Debian OpenSSH server files](https://packages.debian.org/trixie/amd64/openssh-server/filelist) · [sshd configuration check](https://manpages.debian.org/trixie/openssh-server/sshd.8.en.html) · [systemctl options](https://manpages.debian.org/trixie/systemd/systemctl.1.en.html).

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

## New SSH key naming

For new Ed25519 SSH keys managed under Rotom Support, use the private-key basename `id_ed25519_<local-user>_<source-host>_to_<destination-user>_<destination-host>`; the matching public key uses the same basename with `.pub` appended. For example, `id_ed25519_fran_rotom_to_ai_pve` identifies Fran's Rotom client key for the PVE `ai` account. Use distinct keys per client and destination. This naming standard does not authorize access or key provisioning. Preserve a verified rollback copy until the replacement alias, live file, and recovery copies have been checked.

## Wartortle AI SSH administration

### Wartortle macOS SSH key filenames

Jared's macOS directory listing shows nine Ed25519 key pairs in `/Users/jared/.ssh`. Each filename below has a public companion with `.pub` appended. Destination labels reflect the filenames.

| Destination account and host | Private key filename |
| --- | --- |
| `ai` on Gateway | `id_ed25519_jared_wartortle_to_ai_gateway` |
| `ai` on NAS | `id_ed25519_jared_wartortle_to_ai_nas` |
| `ai` on PVE | `id_ed25519_jared_wartortle_to_ai_pve` |
| `ai` on Rotom | `id_ed25519_jared_wartortle_to_ai_rotom` |
| `git` on GitHub | `id_ed25519_jared_wartortle_to_git_github` |
| `jared` on Gateway | `id_ed25519_jared_wartortle_to_jared_gateway` |
| `jared` on NAS | `id_ed25519_jared_wartortle_to_jared_nas` |
| `jared` on PVE | `id_ed25519_jared_wartortle_to_jared_pve` |
| `jared` on Rotom | `id_ed25519_jared_wartortle_to_jared_rotom` |

**Historical identity note:** The dated evidence below uses `former-ai` as a generic placeholder for previous account, alias, and key-file names. It is not a current account or valid route. Use the current `ai` accounts and `ai-*` aliases for operations.

The four current Wartortle aliases are `ai-rotom`, `ai-gateway`, `ai-nas`, and `ai-pve`, each using user `ai`, its destination-specific existing key, public-key-only batch login, and strict host-key checking. **Client rename, transcript supplied 2026-12-24:** After Jared confirmed the Infisical and Bitwarden copies had been byte-checked, the four private/public pairs were renamed from `to_former-ai` to `to_ai`, and the SSH config identity paths were updated. The supplied terminal transcript shows BatchMode login passing as `ai` on `rotom`, `Cloud-Gateway-Ultra`, `UNAS-2`, and `pve`. Jared later supplied the updated current Mac config after removing its three stale `former-ai-*` blocks. Read-only `ssh -G -F` checks confirm all four `ai-*` aliases resolve to user `ai`, their expected destination and key, and strict host checking; the matching Infisical `config` entry matches the attachment byte for byte. This did not repeat live SSH connections. No key material was regenerated. A timestamped config backup was created; its exact personal path is retained in the supplied terminal transcript rather than this public runbook. Jared later reported deleting the Seafile SSH recovery copies because he no longer needs them; Rotom's synchronized `shared-folder` is empty and `seaf-cli` reports `synchronized` (verified 2026-12-24). Seafile is no longer a current recovery source. The current Infisical and Bitwarden verification status is recorded under [Personal SSH file recovery](#personal-ssh-file-recovery).

**Owner-reported, 2026-12-17:** Jared confirmed that all nine aliases authenticated from Wartortle: `rotom`, `gateway`, `nas`, `pve`, `former-ai-rotom`, `former-ai-gateway`, `former-ai-nas`, `former-ai-pve`, and `github.com`. He also confirmed that the live Mac SSH files match [the Infisical recovery copies](#personal-ssh-file-recovery). The report did not include per-alias transcripts. After any key or alias change, use `ssh -G <alias>` on Wartortle to check destination, user, and identity, repeat key-only login with strict host checking, and compare the live files against the recovery copies.

### Earlier verified access

**Verified 2026-12-14:** Wartortle's `former-ai-rotom`, `former-ai-gateway`, `former-ai-nas`, and `former-ai-pve` aliases connected by distinct Ed25519 keys to regular `former-ai` users. The aliases then selected the `id_ed25519_former-ai_{rotom,gateway,nas,pve}` basenames with `User former-ai`, `IdentitiesOnly yes`, `PasswordAuthentication no`, and `KbdInteractiveAuthentication no`. Each account had primary group `former-ai`, supplementary group `sudo`, a `0700` home, and a `0600` `/home/former-ai/.ssh/authorized_keys`. Local UID:GID was `1003:1003` on Rotom, `1000:1000` on Cloud Gateway Ultra, `1005:1005` on UNAS 2, and `1002:1002` on PVE. PVE's temporary public-key and setup-script staging files were removed after verification. A pre-existing sudoers permission error blocked the setup script's full preflight, so the script was skipped.

### Outcome, boundaries, and preflight

All four host accounts now use the login name `ai`. Their numeric IDs remain Rotom `1003:1003`, Gateway `1000:1000`, NAS `1005:1005`, and PVE `1002:1002`; the remote homes are `/home/ai`. Each account is in `sudo`; NAS also retains supplementary `unifi-drive`, and PVE retains `/usr/bin/zsh`. No account is in Docker or `unifi-drive-ssh`. On Gateway, NAS, and PVE, `/etc/sudoers.d/ai` is root-owned mode `0440` and retains the global 120-minute timestamp settings. The existing account passwords and authorized key bytes were preserved.

Jared explicitly authorized this four-host rename on 2026-12-24, including a task-specific exception to the ordinary **PVE — Jared executes** boundary. That exception covers this account migration only. Future PVE work remains Jared-executed unless separately authorized. Gateway and NAS shell access remains an advanced appliance path; ordinary UniFi UI roles remain separate. Appliance updates may remove local changes; verify current state before repair. Preserve personal administrator access and backup jobs. Keep NAS's separate `root` and `unifi-drive-ssh` allowlist and its restricted rsync command unchanged. Never copy Jared's private keys to a server.

For future account or access repair, use `ai`, `getent group ai`, `sudo -l -U ai`, `/home/ai`, `/home/ai/.ssh/authorized_keys`, and `/etc/sudoers.d/ai`; confirm `sshd -t` and `sshd -T -C user=ai,host=HOST,addr=127.0.0.1`. On NAS, also verify the full allowlist and `unifi-drive-rsync.conf`. On client machines, check the `ai-*` alias with `ssh -G` and verify key-only access from that client. Stop on unexpected account material, key fingerprints, host trust, or policy. Do not recreate a `former-ai` account. Jared supplied updated Wartortle and Blastoise configs without `former-ai-*` Host blocks on 2026-12-24; verify the live config after any future client-side edit.

### Targeted repair, verification, and recovery

### Current repair and access verification contract

Do not create or restore a server account under the previous username. If a future recovery is authorized, preserve the existing `ai` account name and numeric UID/GID, home path, shell, group membership, authorized keys, and sudo policy. For a new replacement PVE, use the current AI account definition in the guarded recovery bootstrap. Set passwords only interactively and never record them in RS.

Validate the root-owned `/etc/sudoers.d/ai` file with `visudo -cf /etc/sudoers.d/ai` and inspect `sudo -l -U ai`. On Rotom, Gateway, and PVE, back up the exact active SSH config before editing. On NAS, back up the exact active files `10-allow-group.conf`, `20-local-access.conf`, `21-ai-auth.conf`, and `unifi-drive-rsync.conf` with their metadata. Current NAS policy uses `AllowGroups root unifi-drive-ssh` in the first file and `AllowGroups ai jared fran` in the second; the `ai` Match block is in `21-ai-auth.conf`, and the restricted rsync `ForceCommand` remains in `unifi-drive-rsync.conf`.

Before reload, check `sshd -t` and effective `sshd -T -C` settings for `ai`, Jared, and the applicable NAS restricted account. Verify the `ai-*` key-only login from Wartortle, Blastoise, and Rotom where configured. Then verify password-prompted `sudo -v`, a separate-session `sudo -n id -u`, clear the ticket with `sudo -K`, and check `systemctl --failed`. Preserve an independent administrator path and exact rollback files until all intended clients work. If validation or access fails, restore the exact backed-up policy and account state; do not broaden key, group, or filesystem access.

**Pre-rename SSH policy baseline, verified 2026-12-14:** Jared authorized password-or-key SSH for the then-`former-ai` account on Rotom, Gateway, and NAS, and explicitly authorized this one PVE SSH change as an exception to the standing Jared-executes boundary. That boundary remains in force for later PVE work. Each `former-ai` account already had a password; no password, `authorized_keys`, sudo rule, or client key changed. Each host then offered either the account password or an authorized public key wherever its SSH service was reachable. At that verification, the Wartortle, Blastoise, and Rotom `former-ai-*` aliases disabled password authentication and selected their dedicated keys. A separately configured phone client may choose password authentication. Root-owned, metadata-matched key-only rollback copies remain at `/etc/ssh/sshd_config.former-ai-key-only-20261214` on Rotom, Gateway, and PVE and `/etc/ssh/sshd_config.d/20-former-ai.conf.former-ai-key-only-20261214` on NAS. For any separately authorized change to this policy, compare the live block and corresponding backup first, keep a working local or administrator session, validate with `sshd -t` and effective `sshd -T -C` output for the current target account and the existing administrator, then reload `ssh`. Verify the intended login methods from their actual clients; if validation or access fails, restore the exact prior file, validate, and reload. The phone's password login, independent off-network reachability, and appliance update persistence were not verified in that session.

**Pre-rename NAS SSH configuration, verified 2026-12-23:** The post-reset NAS had `/etc/ssh/sshd_config.d/10-allow-group.conf`, `20-local-access.conf`, `21-former-ai-auth.conf`, and `unifi-drive-rsync.conf`. `sshd -t` passed. Effective `sshd -T -C user=former-ai,host=localhost,addr=127.0.0.1` included `root`, `unifi-drive-ssh`, `former-ai`, `jared`, and `fran`; `unifi-drive-rsync.conf` retained `Match Group unifi-drive-ssh` and `ForceCommand /usr/local/bin/rsync-shell`. The former `20-former-ai.conf` and its `20-former-ai.conf.former-ai-key-only-20261214` rollback copy were absent. On 2026-12-24, the `former-ai` allowlist entry and account Match were changed to `ai`; the Match drop-in was renamed to `21-ai-auth.conf`, then `sshd -t`, effective policy and the live `ai` login were verified. The restricted rsync Match remains unchanged. Firmware-update persistence remains unverified.

The 2026-12-14 verification steps above are historical. Use the current `ai` verification contract immediately above for new changes. The appliance-update and reboot persistence checks remain separate revalidation items.

On 2026-12-14 Rotom, Gateway, NAS, and PVE passed those positive and negative key tests, personal/root SSH checks, password-prompted sudo, separate-session sudo, ticket invalidation, and `systemctl --failed` checks. NAS retained the UniFi Drive restricted rsync Match. The full `visudo -c` on Gateway and NAS reported two pre-existing UniFi-owned sudoers files with mode `0644` rather than `0440`; each new `former-ai` file passed `visudo -cf`, and live sudo worked. Do not silently change vendor-owned files as part of this repair. Revalidate after key, account, sudo, SSH, client-config, or UniFi update changes. Reboot and firmware-update persistence remain untested.

The temporary `jared` global-sudo rules were retired from `/etc/sudoers.d/jared-former-ai` on Rotom and PVE after the 2026-12-14 verification. Their root-only rollback copies were removed on that date; no active `jared-former-ai` rule remains. `jared` retains ordinary password-prompted sudo through the `sudo` group. On 2026-12-24, the PVE `ai` sudo rule passed targeted validation and live sudo. Full `visudo -c` still reports the pre-existing PVE `jared-backup-launchers` permissions warning and NAS UniFi-owned sudoers permission warnings; the `ai` rule passes `visudo -cf`. Do not change those unrelated/vendor-owned files as part of the rename.

## Blastoise AI SSH administration

### Blastoise Windows SSH key filenames

Jared's Windows directory listing shows these Ed25519 key pairs in `C:\Users\Jared\.ssh`. Each private filename below has a public companion with `.pub` appended.

| Destination account and host | Private key filename |
| --- | --- |
| `ai` on Gateway | `id_ed25519_jared_blastoise_to_ai_gateway` |
| `ai` on NAS | `id_ed25519_jared_blastoise_to_ai_nas` |
| `ai` on PVE | `id_ed25519_jared_blastoise_to_ai_pve` |
| `ai` on Rotom | `id_ed25519_jared_blastoise_to_ai_rotom` |
| `deck` on Steam Deck | `id_ed25519_jared_blastoise_to_deck_steamdeck` |
| `git` on GitHub | `id_ed25519_jared_blastoise_to_git_github` |
| `jared` on Gateway | `id_ed25519_jared_blastoise_to_jared_gateway` |
| `jared` on NAS | `id_ed25519_jared_blastoise_to_jared_nas` |
| `jared` on PVE | `id_ed25519_jared_blastoise_to_jared_pve` |
| `jared` on Rotom | `id_ed25519_jared_blastoise_to_jared_rotom` |

The current aliases are `ai-rotom`, `ai-gateway`, `ai-nas`, and `ai-pve`. **Owner-reported client rename, 2026-12-24:** Jared reported renaming the four private/public pairs from `to_former-ai` to `to_ai`, updating the SSH config paths, and passing all four BatchMode logins as `ai` on the expected hosts. Jared later supplied the updated current Windows config after removing its four stale `former-ai-*` blocks. Read-only `ssh -G -F` checks confirm all four `ai-*` aliases resolve to user `ai`, their expected destination and key, and strict host checking; the matching Infisical `config` entry matches the attachment byte for byte. This did not repeat live SSH connections. A timestamped config backup was created; its exact personal path is retained in the supplied terminal report rather than this public runbook. Jared later reported deleting the Seafile SSH recovery copies because he no longer needs them; Rotom's synchronized `shared-folder` is empty and `seaf-cli` reports `synchronized` (verified 2026-12-24). Seafile is no longer a current recovery source. The current Infisical and Bitwarden verification status is recorded under [Personal SSH file recovery](#personal-ssh-file-recovery). The separate Steam Deck key and deferred status are unchanged.

### Alias verification and provisioning

**Windows alias test, reported 2026-12-17:** Jared supplied a Windows test summary in which `former-ai-gateway`, `former-ai-nas`, `former-ai-pve`, `former-ai-rotom`, `gateway`, `nas`, `pve`, and `rotom` each returned the expected `SSH_OK` remote-command marker. `github.com` authenticated as `jaredwines` and rejected the shell command, consistent with GitHub's lack of shell access. The personal `steamdeck` alias timed out twice at `192.168.1.67:22` before authentication; Jared said the Steam Deck was powered off. The test date, target account and authentication method for each server alias were not supplied, and the results were not independently repeated on Rotom. This does not verify Steam Deck access or change the separate deferred, unprovisioned `former-ai-steamdeck` status.

**Earlier alias migration, verified 2026-12-14:** At the time of the alias migration, Blastoise used the same four `id_ed25519_former-ai_{rotom,gateway,nas,pve}` basenames as Wartortle. Its `former-ai-rotom`, `former-ai-gateway`, `former-ai-nas`, and `former-ai-pve` aliases target `rotom.casa`, `192.168.1.1`, `192.168.1.70`, and `192.168.1.68` as `former-ai`, respectively. Blastoise local project instructions use the new names, and the old names are absent from those active files. Its AI assistant handoff showed matching pre-rename and final `ssh -G` settings apart from alias names and strict host-checking, key-only login as `former-ai` on all four new aliases. Existing personal aliases, keys, host trust, and server policy were preserved. An initial attempt rolled back after an automatic approval review blocked the personal recovery write. A later client-local rename and targeted update of the existing Infisical `SSH_CONFIG` entry completed; the retrieved, decoded value matched the final 1,796-byte Blastoise file byte for byte. A subsequent read-only Blastoise session saw the correct local config and effective settings but briefly could not resolve Rotom or reach port 22 on the other targets. A final strict host-checking, key-only retry succeeded as `former-ai` on all four new aliases. A subsequent fresh read-only Blastoise AI session selected the new aliases from published HIS and RS with no naming conflict; its noninteractive PowerShell completion check did not offer SSH host aliases. No completion customization was installed.

After comparing the four supplied public keys and fingerprints, each was appended only to its matching existing server `former-ai` account's `/home/former-ai/.ssh/authorized_keys`. Readback showed two authorized keys per host, the matching Blastoise key, owner `former-ai:former-ai`, mode `0600`, and continued Mac-key login. No account, sudo, or SSH daemon policy changed. Jared's PowerShell 5.1 transcript then showed key-only login as `former-ai` on all four aliases, an interactive password prompt for `sudo -v`, UID `0` from `sudo -n id -u` in a separate SSH session, and `sudo -K` cleanup. That transcript did not include the Windows host-key prompts or a direct dump of its `known_hosts`; preserve strict host-key checking and stop on an unexpected key.

For a new client, create distinct per-host keys locally, verify each private/public pair, and add only its public key to the matching account after the [identity and access preflight](#outcome-boundaries-and-preflight). Preserve the existing authorized keys and personal access. Verify the new alias selects only its intended key, then repeat key-only login and password-prompted, separate-session sudo checks. PVE server changes remain **Jared executes**. Gateway and NAS reboot/update persistence is untested; recheck after updates and repair only missing access. Recover Blastoise client files through [Personal SSH file recovery](#personal-ssh-file-recovery).

## Rotom AI outbound SSH administration

**Verified 2026-12-24:** Rotom's local account is `ai` (`1003:1003`) and administers Rotom locally. `/home/ai/.ssh/config` now uses strict, key-only `ai-gateway`, `ai-nas`, and `ai-pve` aliases to the `ai` accounts on `192.168.1.1`, `192.168.1.70`, and `192.168.1.68`. Each active alias selects a destination-specific key named `id_ed25519_ai_rotom_to_ai_<host>` with private mode `0600`; the key contents and comments were preserved from the previous files. Direct logins returned `Cloud-Gateway-Ultra`/UID 1000, `UNAS-2`/UID 1005, and `pve`/UID 1002, and `sudo -n id -u` returned `0` on each. The previous-name host-login files are now dated AI-named rollback copies under `/home/ai/.ssh`; each is byte-identical to its active AI-named pair and current Infisical/Bitwarden copies. Stale `former-ai-gateway`, `former-ai-nas`, and `former-ai-pve` client blocks were removed. The separate RS GitHub recovery/deploy key now uses `id_ed25519_ai_rotom_to_github_rotom_support`; its private/public fingerprints are unchanged, its local comment is `rotom-ai-rs-2026-12-24`, and the GitHub SSH config selects the AI-named file. Its Infisical and Bitwarden copies match the local files; the external GitHub key label remains unchanged. It is separate from the three host login keys.

The account rename preserved numeric IDs, primary groups, passwords, and the exact authorized-key bytes. The remote `/home/former-ai` homes were moved to `/home/ai`; the SSH files remain mode `0700`/`0600` and owned by `ai:ai`. Gateway, NAS, and PVE have root-owned `/etc/sudoers.d/ai` files with the global 120-minute timestamp settings. Rotom initially retained `/etc/sudoers.d/former-ai`, so those account-specific defaults did not apply to `ai`; standard sudo access still worked after authentication in the same terminal. On 2026-12-24, the exact two prior defaults were moved to `/etc/sudoers.d/ai`, and the old file was preserved as a root-only rollback copy. Full `visudo -c` passed, the active file is root-owned mode `0440`, and a separate assistant execution session returned `0` from `sudo -n id -u` after Jared authenticated in his terminal. Gateway and PVE now use `Match User ai` with their prior account authentication policy. NAS uses `AllowGroups ai jared fran` alongside the existing root/UniFi Drive allowlist and retains the restricted rsync `ForceCommand`; `unifi-drive` remains supplementary membership for `ai`.

On 2026-12-27, Jared cleared the staged copy of Rotom's prior-policy sudoers file from `/tmp`; the staging directory is absent. `/tmp` is a `tmpfs`, so this staged copy is no longer retained. A post-cleanup `visudo -c` passed, and the active `/etc/sudoers.d/ai` remained root-owned mode `0440`; no active sudo policy changed. Other possible copies were not searched for.

Wartortle and Blastoise each have strict `ai-*` aliases for all four hosts; Jared reported successful key-only logins to all four from both clients on 2026-12-24, including after the `to_ai` filename and config-path migration. Jared later reported deleting the Seafile SSH recovery copies because he no longer needs them; Rotom's synchronized `shared-folder` is empty and `seaf-cli` reports `synchronized` (verified 2026-12-24). Seafile is no longer a current recovery source. The Infisical and Bitwarden state is recorded under [Personal SSH file recovery](#personal-ssh-file-recovery). Appliance reboot and firmware-update persistence remains untested.

For future Rotom access work, follow the current [AI identity and access preflight](#outcome-boundaries-and-preflight). Preserve each destination-specific key and host trust, reject unrelated keys, and confirm personal recovery paths. Rotom must not SSH to itself. PVE work remains Jared-executed outside the explicit 2026-12-24 account-rename exception. The existing personal `jared` aliases are separate and unchanged.

## Remote Desktop Commander restricted SSH diagnostics

**Retired 2026-12-17:** Jared requested removal. The Rotom service was stopped, disabled, and removed with its application, device registration, and dedicated SSH keys. Gateway's matching restricted key and dispatcher were removed; NAS reset removed its dispatcher and its rebuilt `former-ai` authorization contains no Desktop Commander entry. Jared removed the PVE restricted key and dispatcher; the direct `former-ai-pve` login and absence of both were verified. Do not use or reconstruct this retired interface without separate authorization.

The locked `desktopcmd` identity and residual home/workspace remain on Rotom. Its numeric UID 1001 is also used by the running Infisical container; do not delete or renumber it without investigating that contract. Before the account rename, the PVE pre-removal authorized-keys backup was recorded at `/home/former-ai/.ssh/authorized_keys.before-desktopcmd-removal`; its post-rename location has not been rechecked. It is not an active authorization file. Other retained home contents and earlier destination backups have not been inventoried for removal. The tracked dispatcher source is historical, not an installed service.

The NAS reset and reconstruction changed the access baseline: `former-ai` UID/GID 1005 and `jared`/`fran` 1006/1007 were rebuilt, and the dedicated Rotom-to-NAS `former-ai` key login was verified after independent host-key comparison. The new global allowlist retains root, UniFi Drive, former-ai, jared and fran; the rsync forced command was checked before reload. The rebuilt `former-ai` also remains in `unifi-drive`, an unresolved post-reset difference. Jared's Blastoise-to-NAS and Wartortle-to-NAS personal key logins were subsequently verified below; other client keys and personal logins, password authentication policy, sudo policy, and full NAS storage verification remain outstanding. Historical pre-reset access claims elsewhere in this document must not be treated as proof of the current NAS configuration.

## AI interactive shell configuration

**Current PVE state, observed 2026-12-27:** PVE administrator accounts `root`, `jared`, `fran`, and `ai` already have `/usr/bin/zsh`, an Oh My Zsh checkout, and the standard profile with automatic updates disabled. PVE package versions are `zsh 5.9-8+b25` and `zsh-common 5.9-8`. Before this recovery update, the PVE recovery bootstrap created the three named users with Bash and did not provision Oh My Zsh; it also left root's shell and profile untouched. Optional [post-recovery Zsh setup](../guide/PVE-Recovery-Online-and-USB-Methods.md#optional-zsh-setup-after-service-verification) applies the observed administrator shell standard after Rotom services are verified. No PVE live configuration was changed by this RS work.

**Four-host account update, verified 2026-12-24:** Rotom, Gateway, NAS, and PVE now use account `ai` with their prior UID/GID, home contents, shell, and intended groups preserved. Rotom and PVE retain `/usr/bin/zsh`; Gateway and NAS retain `/bin/bash`. Their current shell settings are described below; dated observations retain the name that was active at the time.

**Terminal tab title, verified 2026-12-27:** The Zsh profiles for `root`, `jared`, `fran`, and `ai` on Rotom and PVE each register a `precmd` hook that emits the terminal title as `username@short-host`. All eight profiles passed `zsh -n`; ownership and modes remained intact. PVE recovery now generates the same hook for all four PVE administrator accounts and verifies its registration in the interactive startup check. The title escape sequence was not tested in a fresh replacement-PVE recovery session.

**Gateway and NAS Bash terminal titles, verified 2026-12-27:** `jared` and `fran` on both appliances use `.bashrc` prompt settings that emit an OSC title with `username@host: working-directory` when `TERM` begins with `xterm` or `rxvt`. Gateway `ai` uses the same setting; Gateway `root` sets `username@short-host` through `PROMPT_COMMAND`. NAS `ai` now has a `.profile` that sources a new `.bashrc` with the same interactive title setting, and NAS `root`'s `.bashrc` now has that setting. Fresh interactive Bash startup checks with `TERM=xterm-256color` found title-setting code for all four accounts on both hosts. The NAS root `.bashrc` was backed up with metadata preserved before editing. NAS root and home use the ext4-backed overlay at `/mnt/.rwfs`; no reboot or firmware update was performed, and firmware-update persistence remains unverified. `/etc/version` was absent, so the current NAS firmware version remains unestablished. A Windows Terminal profile can still set or override its visible tab label.

### Rotom PATH history and current rename repair

**Historical fix, verified 2026-12-20:** An existing SSH Zsh session could not resolve `bw` because its PATH omitted `/home/former-ai/.local/bin`. The then-`former-ai` `.zshrc` was updated; `zsh -n` and a fresh interactive Zsh with a minimal inherited PATH resolved `bw` 2026.11.2, `rs`, `sudo` and Bash. The 2026-12-23 home rename then left the `bw` symlink pointing at the old home; the symlink correction is recorded below. An independent SSH retest and reboot were not observed in the 2026-12-20 session. The prior `.zshrc` was preserved temporarily under `/dev/shm`; it is not a persistent recovery backup.

**Decision and observed configuration, 2026-12-20:** Jared intentionally adopted `auto` for Rotom `former-ai`, accepting the existing `.zshrc` setting. The installed Oh My Zsh update code describes `auto` as updating when due in an eligible terminal session; no update was triggered or observed during this review. The checkout remained at `119916dfc2629d3878b9b7ab33282249ac1856e1`; its reflog showed the initial clone and no later update. The origin of the change from the December 14 disabled setting remains unknown. PVE retains its separately documented disabled-update standard; no PVE configuration was inspected or changed by this decision.

### Outcome, entry conditions, and exclusions

The current Zsh and user-scoped [Oh My Zsh](https://github.com/ohmyzsh/ohmyzsh) standard uses `robbyrussell` and the `git` plugin. Rotom uses automatic update mode `auto`; PVE retains `disabled`. On Rotom and PVE, each administrator profile registers a `precmd` hook that emits OSC 0 with `$USER@$(hostname -s)`, producing `username@short-host` terminal titles. On PVE, the four administrator login accounts `root`, `jared`, `fran`, and `ai` use `/usr/bin/zsh`, and PVE recovery installs the pinned Zsh packages, Oh My Zsh source snapshot, and title hook for all four. PVE service accounts and other non-administrator users are outside this shell change. Gateway and NAS `ai` accounts use `/bin/bash`; appliance Zsh installation is not an outstanding requirement. Explicit Bash shebangs and Bash automation remain Bash. This procedure does not change credentials, SSH or sudo policy, service accounts, or appliance firmware. Any further Gateway or NAS shell change requires separate authorization. PVE administration remains **Jared-executed** except for separately authorized, scoped tasks.

### Read-only preflight and stop conditions

**Read-only**

Confirm the target identity and current NSS shell with `id ACCOUNT` and `getent passwd ACCOUNT`; inspect its home, existing `.zshrc`, `.zprofile`, `.zshenv`, and `.oh-my-zsh` before writing. On PVE, the recovery script targets only `root`, `jared`, `fran`, and `ai`, and stops if an existing profile or managed Oh My Zsh tree needs review. Its offline bundle verifies pinned Debian packages and a pinned official Oh My Zsh source archive before installing or changing shells. For direct account work, check `command -v zsh`, `zsh --version`, `/etc/shells`, package availability, user home ownership and persistence, Git and upstream access, and the independent personal or console recovery path. Keep an existing Bash or administrator session open. For an appliance, establish firmware compatibility and package and account persistence through updates before installing or selecting Zsh. An APT candidate alone does not establish appliance support or persistence. Stop the affected host on an unsupported package path, unavailable package, ambiguous pre-existing configuration, unverified recovery, or permission failure. Do not force a UniFi appliance overlay or change package sources to satisfy this procedure.

### Smallest targeted action and verification

**Changes Rotom**

Reuse a working Zsh binary and compatible Oh My Zsh checkout. For a new checkout, clone only the official upstream repository into the target account's home, verify the Git origin and revision, and confirm the selected theme and plugin exist. Preserve any existing shell configuration before editing. Configure `.zshrc` with `ZSH="$HOME/.oh-my-zsh"`, `ZSH_THEME="robbyrussell"`, `plugins=(git)`, and `source "$ZSH/oh-my-zsh.sh"`. On Rotom and PVE administrator profiles, register `set_terminal_tab_title` with `precmd` to emit OSC 0 using `$USER@$(hostname -s)`; the PVE recovery startup check verifies that registration. Set `zstyle ':omz:update' mode auto` on Rotom and `zstyle ':omz:update' mode disabled` on PVE; maintain Rotom's user-local command PATH. An eligible Rotom terminal startup can update the checkout automatically, so its revision is not a persistent pin. PVE recovery instead installs the reviewed commit snapshot pinned in `internals/tooling/pve-recovery/recovery-assets.py`; it does not enable automatic updates. Test `zsh -n ~/.zshrc` and a fresh interactive Zsh for the theme, plugin, update mode, terminal-title hook, AI assistant path, sudo path, and Bash path **before** changing the NSS login shell. Use the verified path from `/etc/shells` for the targeted account on that host; never alter another account. Test a fresh interactive login, a noninteractive shell, explicit Bash scripts, AI assistant CLI, `rs`, sudo entitlement and password requirement, and independent recovery. Restore the recorded prior shell from the retained administrator session if the new login fails; preserve the user configuration for diagnosis. Recheck after Zsh, Oh My Zsh, login, firmware, or appliance updates.

**Historical baseline, verified 2026-12-14:** Rotom's then-`former-ai` account had `/usr/bin/zsh` 5.9 as its NSS login shell. Its `/home/former-ai/.oh-my-zsh` was a `former-ai`-owned checkout of official upstream commit `119916dfc2629d3878b9b7ab33282249ac1856e1`. At that date `.zshrc` was `former-ai:former-ai` mode `0644` with automatic updates disabled; the later Rotom update-mode decision superseded that setting. A fresh local interactive login loaded the theme, git alias, and disabled update mode; AI assistant CLI `0.163.0`, `rs`, sudo, and Bash were reachable. A noninteractive Zsh and an explicitly invoked Bash command ran. Inbound SSH from an independent client, reboot persistence, and a fresh password-prompted sudo test after ticket clearing were not observed in that session. The prior shell was `/bin/bash`; an existing Bash session was retained during the change.

**Gateway and NAS — Bash accepted 2026-12-14; account renamed 2026-12-24:** Both `ai` accounts retain `/bin/bash`, with no Zsh or Oh My Zsh installed. The earlier read-only compatibility preflight stopped an appliance Zsh installation; Jared's final decision accepts this Bash configuration and closes that proposed installation. Gateway firmware reported `6.0.19`; its overlay-backed root and home and APT metadata showed Zsh candidate `5.9-8+b25`. A read-only APT simulation would add `zsh` and `zsh-common`, but did not install either. NAS also uses an overlay-backed root and home; its current APT metadata has no Zsh candidate, and its firmware version remains unestablished. On both appliances, the enabled `/sbin/ubnt-dpkg-restore` post-firmware-update hook selects packages from `/etc/default/ubnt-dpkg-support`, which excludes Zsh. That vendor mechanism does not establish a supported persistence path for Zsh or the account shell across firmware updates. No appliance package or shell was changed. Any future Gateway or NAS shell change needs separate authorization and a recheck of firmware, supported package method, persistence, and recovery. Retain the existing Bash and personal administrator paths.

**Historical PVE shell verification, 2026-12-14:** Jared explicitly authorized direct Phase 5 PVE shell work through `pve-former-ai` as a task-specific exception to the standing Jared-executed administration rule. The then-`former-ai` NSS login shell was `/usr/bin/zsh` 5.9. Its previously absent `.oh-my-zsh` was cloned from official upstream at commit `119916dfc2629d3878b9b7ab33282249ac1856e1`, and `.zshrc` was `former-ai:former-ai` mode `0644` with the standard settings above. The private `0700` home was on PVE's ext4 root filesystem; newly cloned startup code was made non-group-writable. A Bash SSH session was retained during the change. A fresh interactive `pve-former-ai` login loaded `robbyrussell`, the git alias, and disabled update mode. Noninteractive SSH used Zsh 5.9; an explicit Bash script ran. This records the account name active at the time. The 2026-12-24 rename preserved the `ai` home and shell. The AI assistant CLI is not installed on PVE. The optional post-recovery Zsh helper configures `root`, `jared`, `fran`, and `ai`; the helper has synthetic coverage. A fresh replacement PVE run remains unverified. PVE administration remains Jared-executed except for separately authorized, scoped tasks.

## Infisical Credential Workflow

**Current, verified 2026-12-07; credential path verified 2026-12-29:** Use the self-hosted Infisical **Rotom Credentials** project, `prod` environment, for the 17 migrated Rotom secrets. The separate personal vault is outside this project. The Infisical machine identity **Rotom AI Assistant** has organization role `no-access` and project role `member` (read/write). Its Universal Auth credential is in `/srv/rotom/secrets/rotom-codex/infisical-machine.env`, owned `root:jared`, mode `0640`. The old `rotom-former-ai` directory is absent. The Infisical CLI is installed at `/usr/bin/infisical`. No MCP server or custom lookup helper is used.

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

**Outcome and scope:** For each newly installed Docker or non-Docker application with an authenticated operator-facing Web UI, establish and verify its administrator login before enabling a public route. Intentionally public websites, background-only workloads, and existing application accounts are outside this first-install procedure. This procedure does not authorize installing an application, resetting an existing password, changing another user's access, or creating a Caddy route. Use the application's owning deployment procedure and [document 03](03-Network-and-Domains.md#add-and-verify-a-web-route-from-the-caddy-cli) for those separately intended actions.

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

**Personal Bitwarden recovery copy, verified 2026-12-20:** Jared chose his personal Bitwarden vault as the first retrieval path for individual recovery files when Rotom is unavailable; **Rotom Personal Recovery** in Infisical remains the source of record. A personal-profile walk listed 148 entries across `dev`, `staging`, and `prod` (110 visited scopes); all listed entries were in `prod`. Direct lookup and private comparison against each created Bitwarden item by its exact ID passed for all 148 values and decoded files. The 149 Secure Notes include the GitHub App PEM and SSH files in `Rotom Recovery / <machine or service>` personal folders. Item names now begin with the filename followed by account or purpose; the source environment and full Infisical path remain inside each note. On 2026-12-20 all 149 renamed items passed exact-ID readback checks for the name, unchanged note contents, folder and type; the two `known_hosts` parts retain numbered names. Three groups of matching bytes at distinct paths were retained separately. Visible import and personal-override checks showed no differences; scopes inaccessible to the profile cannot be ruled out. Counts are dated evidence, not a promise of current completeness. Jared reported independent Bitwarden and MFA recovery access and a successful independent-device recovery and comparison of the PVE root public key; no independent transcript was supplied. He later showed personal-folder counts totaling 149 after deleting an empty-looking Rotom Bitwarden organization. The separate PVE recovery USB was not changed.

**Rotom Bitwarden CLI, verified 2026-12-23:** The existing official standalone CLI version `2026.11.2` remains at `/home/ai/.local/share/rotom-recovery/bw`, owned by `ai` and executable only by its owner. The rename left `/home/ai/.local/bin/bw` pointing at the absent old `/home/former-ai` path; that symlink now points to the existing executable, and `bw --version` returns `2026.11.2`. The downloaded archive's published checksum was verified on 2026-12-20. The files are on the persistent root filesystem, but an actual reboot test was not performed. It is not APT-managed and does not receive APT updates. For an authorized update, obtain an official release, verify its published checksum before replacing the executable, preserve the existing link and vault configuration, and check `bw --version` and a fresh shell afterward. Keep the previous working executable available until the replacement is verified.

An unlocked CLI session is sensitive. `bw login` authenticates a logged-out CLI; `bw unlock` unlocks an existing account and may print a session key. Enter credentials privately, never in command arguments, chat or logs. When an authorized AI-assisted operation requires a session, use owner-only temporary storage for the key, remove the exact temporary session file and lock the CLI after use. `/dev/shm` session storage does not persist across reboot. Do not reuse Infisical machine-identity credentials or alter the vault merely to test the command.

**Retrieve and maintain:** Select the personal Bitwarden folder and exact source path; check the intended filename, restore location, owner and mode against an authorized surviving source before restoring. Some account homes, client filenames, ownership and permissions remain unverified. Notes contain the original Base64 value, which is not encryption; decode only in owner-only temporary storage. The Rotom Jared `known_hosts` value occupies two numbered notes: concatenate their Base64 segments in numerical order without separators, then decode. Preserve the PVE `/etc/pve` rules below. Restore to live paths only through the separately authorized host procedure. If source and copy differ, or a destination match is ambiguous, stop and reconcile; do not silently overwrite or delete.

When an authorized change affects an Infisical entry, update the uniquely identified Bitwarden copy deliberately, respecting any separate write authorization; retrieve every changed item by exact ID and privately compare the recovered value and decoded bytes. Reconcile missing, failed, inaccessible, oversized, duplicate and ambiguous entries without logging values or hashes. Recheck all accessible environments, folders, imports and personal overrides after scope or access changes and periodically; repeat independent-device recovery tests. Keep credentials, session keys and secret values out of commands, logs, RS and chat. Infisical remains authoritative for current values; copying them does not preserve its version history, policies, identities or integrations.

PVE bootstrap candidate (2026-12-20): Jared requested recovery of the current PVE users and SSH identity, including the existing root authorization. The source bootstrap now includes a guarded root SSH helper: on an empty, non-clustered PVE 9.2 host after the operator's offline confirmation, it validates the saved root pair and authorization, preserves the fresh PVE authorization while adding saved entries, restores selected root SSH files, and merges Jared's saved client trust. It backs up the fresh files and records metadata before modification; on a write error it attempts rollback and stops. This intentionally retains an additional fresh PVE authorization and is not byte-identical to the old authorization file. Keep the console open, test each intended user from an independent client, and inspect the root-only backup if interrupted. System SSH configurations and PVE node trust files remain staged for review, not automatically installed. The full candidate bootstrap and four synthetic external SSH paths passed on isolated PVE; real replacement hardware and actual clients remain unverified. The physical recovery USB must be refreshed and verified from the committed revision. Use the [PVE Recovery guide's console procedure](../guide/PVE-Recovery-Online-and-USB-Methods.md#run-the-recovery-bootstrap-at-the-replacement-pve-console) for current preparation, exact prompts, exclusions, and status.

**Verified 2026-12-17 (historical inventory):** The replacement Secrets Management project **Rotom Personal Recovery** (slug `rotom-personal-recovery`, ID `aa4a508c-7126-44be-bca4-f1a5a386034e`) stores recovery copies in **Production** (`prod`) at `https://secrets.rotom.casa`. Jared's personal CLI session retrieved and byte-compared 147 SSH files plus the GitHub App PEM. All 51 SSH key pairs matched. Keep this separate from **Rotom Credentials**. Use Jared's personal project access. Membership and machine-identity exclusion have not been retested on the replacement project.

| Production branch | Verified entries | Source |
| --- | ---: | --- |
| `/ssh/blastoise` | 20 | Seafile `shared-folder/Blastoise/.ssh` |
| `/ssh/gateway` | 15 | Gateway |
| `/ssh/nas` | 15 | NAS |
| `/ssh/pve` | 19 | PVE |
| `/ssh/rotom` | 58 | Rotom |
| `/ssh/wartortle` | 20 | Seafile `shared-folder/Wartortle/.ssh` |
| `/github/apps/ai-rotom` | 1 | AI Rotom GitHub App PEM from Rotom |

The client copies include the synchronized `jared` NAS and Gateway key pairs. The check establishes the bytes from Seafile and does not independently verify the live Mac or Windows directories today. Both clients' Steam Deck pairs and the unused Windows `id_ed25519_rotom_windows` pair were intentionally skipped. Historical copies, packaged `moduli`, and the vendor-managed `ssh_config.d/20-systemd-ssh-proxy.conf` symlink were omitted.

**Wartortle recheck, 2026-12-17:** All 20 Infisical values matched the synchronized Seafile copy byte for byte, including the nine listed key pairs, `config`, and `known_hosts`. Running `ssh -G -F` on the copied config from Rotom resolved the expected user, host, and identity basename for `rotom`, `gateway`, `nas`, `pve`, their four `former-ai-*` equivalents, and `github.com`. This check evaluated the copied configuration without connecting. Jared subsequently reported that the live Mac files match Infisical and all nine aliases authenticated from Wartortle. See the [Wartortle client checks](#wartortle-macos-ssh-key-filenames) for the scope of his report.

**Seafile SSH copy migration, verified on Rotom 2026-12-24:** The local synchronized `shared-folder` reported `synchronized` before and after the update. In both `Wartortle/.ssh` and `Blastoise/.ssh`, the four key pairs were moved without rewriting their bytes to the `to_ai` basenames. Their copied SSH configs now use the four `ai-*` aliases, `User ai`, and the matching `to_ai` identity paths. Read-only `ssh -G -F` checks resolved the expected target, user, strict host checking, and identity basename for all eight client/host combinations. Key ownership, group, and mode were preserved; targeted ACL readback passed. This checked the Rotom Seafile copies and their local sync status, not the Infisical or Bitwarden entries or live client-file bytes.

**Seafile copy removal, owner-reported and locally verified on Rotom 2026-12-24:** Jared reported deleting the Wartortle and Blastoise SSH recovery copies because they are no longer needed. `seaf-cli list` still identifies `shared-folder` at `/home/jared/seafile/shared-folder`; `seaf-cli status` reports `synchronized`, and the synchronized local folder contains no child files or directories. Seafile is no longer a current SSH recovery source. Infisical and Bitwarden content, Seafile trash or server-side retention, NAS snapshots, and Restic copies were not checked in this session; no physical-erasure claim is made.

**Infisical recheck on Rotom 2026-12-24:** The personal Infisical profile can read and write the `prod` entries in Rotom Personal Recovery. All 16 old-name entries (eight private/public pairs for Wartortle and Blastoise) decode as nonempty Base64 recovery files. All 16 corresponding `to_ai` entries were created from those source entries; each new entry decodes as a valid file and matches its retained `to_former-ai` source bytes exactly. The old-name key entries remain in place. Jared supplied updated Wartortle and Blastoise SSH configs after removing the obsolete `former-ai-*` blocks. Each Infisical `config` entry was updated from its attached file and read back; the decoded bytes match exactly. Read-only `ssh -G -F` checks resolve all eight `ai-*` aliases to the expected `ai` users, hosts, destination-specific key names, and strict host checking; neither supplied config contains a `former-ai-*` Host block. These are configuration checks only; no SSH connections were opened during this verification. The previously reported successful `ai-*` logins remain separate evidence.

**Wartortle and Blastoise personal recovery reconciliation, verified on Rotom 2026-12-24:** Updated the existing 16 Bitwarden Secure Notes for the four per-client key pairs in place from `to_former-ai` to `to_ai`, including their restore-name locators, while preserving each key payload. Updated the two existing Bitwarden SSH config notes from the supplied current config files. Private exact-item readback checks confirmed names, folders, note contents, and key payloads against the current Infisical entries; the config note bytes match the supplied files. No item was deleted or duplicated. The Bitwarden CLI was locked and the owner-only temporary session bridge removed after verification. The old-name Infisical entries remain as rollback copies. The Seafile copies were deleted by Jared and Seafile is no longer a recovery source. At this stage only Wartortle and Blastoise had been reconciled; the subsequent Rotom/PVE recovery completion is recorded in the next entry.

**Rotom and PVE personal recovery migration, verified on Rotom 2026-12-24:** Created AI-named Infisical recovery copies for Rotom's three outbound SSH pairs, GitHub recovery pair, current `authorized_keys`, `known_hosts`, and SSH config, plus the AI Rotom App PEM. Each copy was privately read back and byte-compared with its current local source. The PVE recovery builders select the AI path. Rotom's GitHub SSH config and App helper now use AI-named files; the GitHub key fingerprint remained unchanged, and an RC-scoped App credential request succeeded with its output suppressed. Previous-name local files are now dated AI-named rollback copies; old Infisical entries remain as rollback copies. The 13 Rotom and PVE Bitwarden notes were initially read back. After the later server authorization cleanup, the four active server `ai` authorized_keys entries and PVE `root` entry were reconciled in both Infisical and Bitwarden; decoded readbacks match the live files. The 128GB USB AI and PVE-root authorization files were updated from live PVE and byte-compared, with their previous copies retained. Its offline RS archive was refreshed from the committed audit tree and checksum-verified; the previous archive remains on the USB. The external GitHub deploy-key label was not changed.

Each leaf contains Base64 of the exact source file bytes. Use the machine and account folder to select the owner, then use the mapping below to identify the original restore location and filename.

| Path below `/ssh/<machine>/` | Source or restore rule |
| --- | --- |
| `users/<user>/config/config`, `users/<user>/known_hosts/known_hosts`, `users/<user>/authorized_keys/authorized_keys` | Matching file in the account's SSH directory. On PVE, root's authorized keys come from `/etc/pve/priv/authorized_keys`. Preserve the two existing links from `/root/.ssh/authorized_keys` and `/root/.ssh/authorized_keys.backup`. |
| `users/<user>/keys/private/<key>`, `users/<user>/keys/public/<key>.pub` | Account SSH key pairs. Ed25519 names encode source user and host, then destination user and host. Keep PVE root's `id_rsa` and `id_rsa.pub` filenames. For Rotom's GitHub SSH keys, replace `_to_git_github_` with `_to_github_` to recover the original filename. |
| `system/config/{ssh_config,sshd_config}` | Corresponding files in `/etc/ssh/`. |
| `system/host-keys/{private,public}/<host-key>` | Ed25519, ECDSA and RSA SSH host identity files from `/etc/ssh/` on Rotom, Gateway, NAS and PVE. Public filenames end in `.pub`. |
| `system/sshd_config_d/<fragment>` | Restore to `/etc/ssh/sshd_config.d/`. Gateway has `file_21-jared.conf`; NAS has `file_10-allow-group.conf`, `file_20-local-access.conf`, `file_21-ai-auth.conf`, and `unifi-drive-rsync.conf`. Strip the `file_` prefix on restore. |
| `system/proxmox/nodes/{pve,proxmox}/ssh_known_hosts` | PVE only. Restore the corresponding paths under `/etc/pve/nodes/` through the authorized Proxmox recovery procedure. |

**Current PVE SSH recovery sources, verified on Rotom 2026-12-24:** The PVE `ai` and `root` Infisical entries and matching Bitwarden notes were updated after the server authorization cleanup. Their decoded contents match live `/home/ai/.ssh/authorized_keys` and `/etc/pve/priv/authorized_keys` byte for byte. The PVE recovery builders select the AI Infisical path and emit it under the current `ai` destination. Previous-name Infisical entries and local/server rollback files remain preserved. The physical USB authorization snapshots and their byte-level verification are recorded below.

**Four-host SSH authorization audit, updated on Rotom 2026-12-24:** Fingerprint review matched seven additional Rotom-local Jared and Fran keys to retained public-key records: Jared's Gateway, NAS, and PVE keys, and Fran's Rotom, Gateway, NAS, and PVE keys. Their authorized-key comments now use AI names; key blobs did not change. Exactly one superseded Wartortle-to-AI assistant authorized key per host was removed after confirming each current Wartortle-to-AI key remains authorized. The mistakenly authorized Blastoise key was removed from PVE root; the live root authorization now contains only the retained `root@proxmox` key. Every host retained an owner- and mode-preserving rollback copy. Rotom's direct strict, key-only `ai-gateway`, `ai-nas`, and `ai-pve` logins returned account `ai` and expected hostnames. Jared's three active Rotom-local server aliases and Fran's four were moved to AI-named aliases and key-file paths; effective settings were checked without making SSH connections. Jared's unverified self-SSH alias was removed from active config, its key pair remains as rollback, and no key was provisioned for it. The USB's AI and PVE-root authorization snapshots were refreshed from live PVE and compared byte for byte. Its pinned packages were rechecked; the offline RS archive must match the final committed RS tree. The Infisical and exact Bitwarden recovery entries for all four server `ai` authorized_keys files and PVE `root` were subsequently updated from live files and privately read back; decoded bytes match on both paths. **Post-cleanup client checks, owner-supplied on 2026-12-24:** Wartortle's Mac and Blastoise's PowerShell strict, BatchMode loops passed for all four aliases. Each returned user `ai` and the expected host: `rotom`, `Cloud-Gateway-Ultra`, `UNAS-2`, and `pve`.

**Optimon GitHub recovery key removal, verified 2026-12-24:** Jared authorized removal of the separate Optimon Ed25519 key pair. The public-key item was deleted from Infisical and follow-up reads found it absent in shared and personal types; scans across Production, Development, and Staging found no matching private-key item. The exact matching private/public Bitwarden notes were permanently deleted, a follow-up search returned no Optimon items, and the Bitwarden CLI was locked with its temporary session bridge removed. Wartortle and Blastoise each confirmed that the old private and public key files are absent. The Optimon repository returned `NO_DEPLOY_KEYS`; the public GitHub account key list contained five keys and none matched this pair. Rotom, Gateway, NAS, and PVE had no copies under the old filenames. No matching active registration or file was found in these inspected locations. This does not establish physical erasure from uninspected historical backups or provider retention. The separate AI assistant-tagged authorized-key entries are outside this Optimon pair; their current source mapping is recorded in the four-host SSH audit above. Do not remove those entries based on comments alone.

**Recovery USB refresh for PVE, verified on Rotom 2026-12-24:** The 115.5-GiB USB disk labeled `128GB` (serial `070D3763AF01D337`) was passed from PVE to Rotom VM 100 and rebuilt with the committed recovery builder. The builder compared each written file. `pve-recovery/keys/authorized/ai/authorized_keys` matched live PVE `/home/ai/.ssh/authorized_keys` byte for byte. The USB's `rotom-support.tar` matched `git archive HEAD` at commit `4d23402`; both pinned package hashes passed. The separate host-snapshot archive kept its existing documented SHA-256 and was verified but not regenerated from a new host snapshot. The previous recovery bundle remains on the USB at `pve-recovery.before-ai-refresh-20261224` as a rollback copy; use the ordinary `pve-recovery` path for current recovery. The drive was unmounted and removed from VM passthrough after verification. At the later read-only check after commit `5b69bed`, no USB disk was attached to Rotom, so no refresh occurred during that check. Rebuild and verify the offline archive from a clean committed RS tree after later RS changes before relying on it. The unencrypted drive remains under Jared's physical control; removing a directory from flash does not establish physical erasure.

**Later PVE recovery-media audit, verified 2026-12-24:** The physical USB was attached to the PVE host, not passed through to Rotom VM 100. The disk matched label `128GB`, UUID `8BCE-0CF6`, and serial `070D3763AF01D337`, but its observed filesystem was `vfat`, superseding the older ext4 observation. The stale active `pve-recovery/ssh-recovery/system/sshd_config` matched the Infisical recovery value but differed from live `/etc/ssh/sshd_config`. The Infisical recovery value was updated from the live PVE file; its decoded readback matched byte for byte, and live `sshd -t` passed. After commit `5e5a94a`, the official builder rebuilt the active bundle with the verified USB attached temporarily to VM 100. The offline RS archive matched the committed tree; the AI and PVE-root authorized-key files, saved `sshd_config`, and pinned packages passed checks; and active bundle filenames and contents had zero legacy-marker matches. The prior active bundle is preserved at `pve-recovery.before-rs-name-audit-20261225T051952Z`. The temporary `usb2` mapping was removed; `usb0` and `usb1` remain. The filesystem is `vfat`, so ownership and restrictive modes are supplied by mount options rather than persisted on disk; the unencrypted recovery media remains under Jared's physical control. The PVE host-snapshot archive contains 15 selected service files; all 15 match live PVE byte for byte, with no account or SSH configuration paths. No rename-driven host-snapshot refresh is needed. The older rollback copies were reviewed in the subsequent audit below; they remain preserved pending a separate cleanup review.

**Recovery USB rollback-key review, verified 2026-12-24:** A read-only comparison of the preserved authorization rollback snapshots against the active recovery snapshots, current client public-key recovery records in Infisical, and PVE Bitwarden notes found one rollback-only `ai` key with no match in the reviewed client records or Bitwarden notes; its source remains unidentified. One rollback-only root key matched a retained personal PVE client public-key record in Infisical, was absent from the active root snapshot, and had no Bitwarden-note match. The active `ai` snapshot matched the current expected client PVE public keys. The USB was mounted read-only on PVE and unmounted after the comparison. No USB or vault data changed, no key bytes or fingerprints were recorded, and the dated rollback copies remain preserved pending a separate human-executed cleanup review.

The current App key is `/github/apps/ai-rotom/ai_rotom_to_ai-rotom_github.pem`. Its source is `/home/ai/.config/ai-rotom/ai_rotom_to_ai-rotom_github.pem`, owned by `ai` with mode `0600`. The matching Infisical and Bitwarden recovery copies are byte-verified. The previous-name local file was moved to a dated AI-named rollback filename; the previous Infisical item remains as a rollback copy. Preserve the access boundary.

Prefer a surviving client or server file for recovery. If using Infisical, choose **Rotom Personal Recovery → Production** and the appropriate branch. Decode into an isolated owner-only directory and compare the bytes with surviving sources where available. Check the original name against the recovered SSH config and preserve the correct ownership and permissions. Restore to a live path only under the separately authorized host recovery procedure. A matching key pair does not establish current server authorization. An unavailable Rotom cannot serve this vault until Infisical is restored. Preserve independent recovery access and see [document 05](05-Backup-and-Restore.md) for backup limits.

**Credential-sensitive**

```bash
set -o pipefail
umask 077
recovery_dir=$(mktemp -d)
infisical secrets-manager secrets get id_ed25519_jared_blastoise_to_jared_rotom --env prod \
  --path /ssh/blastoise/users/jared/keys/private \
  --projectId aa4a508c-7126-44be-bca4-f1a5a386034e \
  --domain https://secrets.rotom.casa/api --expand=false --plain --silent | \
  base64 --decode > "$recovery_dir/id_ed25519_jared_blastoise_to_jared_rotom"
```

The CLI example requires a current personal profile. Select it explicitly if another profile is active. If retrieval or decoding fails, remove the failed output and leave live files intact. Recheck this inventory and access after key rotation, project permission changes, an Infisical restore, or SSH configuration changes.

**Historical evidence:** The previous project and uppercase folder and secret names were superseded by this rebuild. Document 09 preserves the earlier import, Seafile history cleanup, and server expansion evidence. The prior logical Seafile cleanup did not establish garbage collection or deletion from NAS or Restic backups.

<a id="1-current-identity-and-access-model"></a>

## Current Identity and Access Model

### Human administrators

| Host | Account | Current access |
|---|---|---|
| Rotom | `jared` | Primary human administrator; ordinary password-prompted sudo and personal GitHub access. The former `jared`-specific global sudo timestamp rule was retired on 2026-12-14 |
| Rotom | `ai` (`1003:1003`) | Regular local administrator in `sudo`, `/home/ai`, `/usr/bin/zsh`, and active RS checkout; password-prompted sudo with a global 120-minute timestamp; administers Rotom locally |
| Gateway | `ai` (`1000:1000`) | Remote SSH administrator in `sudo`, `/home/ai`, `/bin/bash`; key-only login and sudo verified |
| NAS | `ai` (`1005:1005`) | Remote SSH administrator in `sudo` and `unifi-drive`, `/home/ai`, `/bin/bash`; key-only login and sudo verified |
| PVE | `ai` (`1002:1002`) | Remote SSH administrator in `sudo`, `/home/ai`, `/usr/bin/zsh`; key-only login and sudo verified |
| Rotom | `fran` (`1002:1002`) | Full sudo; groups include `users` and Docker GID `989` |

**Four-host account rename, verified 2026-12-24:** NSS resolves `ai` at UID:GID `1003:1003` on Rotom, `1000:1000` on Gateway, `1005:1005` on NAS, and `1002:1002` on PVE; no `former-ai` account remains on any of the four hosts. Remote homes are `/home/ai`; Gateway and NAS retain Bash, PVE retains Zsh, and all existing numeric IDs, primary groups, passwords, authorized-key bytes, and intended supplementary groups were preserved. The `ai-*` aliases passed key-only login from Rotom, Wartortle, and Blastoise; remote sudo checks returned UID 0. NAS allowlists and its restricted rsync Match remain intact. Root-only preflight and host-specific rollback copies are retained on each remote. Wartortle and Blastoise report the four client key pairs and config identity paths migrated to `to_ai`; their post-migration key-only checks passed. Jared later reported deleting the Seafile SSH recovery copies because he no longer needs them; Rotom's synchronized `shared-folder` is empty and `seaf-cli` reports `synchronized`. The 16 new-name Infisical key entries decode and match their retained old-name source bytes. Both Infisical `config` entries match the current SSH config text supplied by Jared byte for byte, and read-only checks resolve all eight `ai-*` aliases to the expected identities without obsolete `former-ai-*` Host blocks. The Wartortle and Blastoise Bitwarden key and config notes were subsequently reconciled and privately read back against those sources; see [Personal SSH file recovery](#personal-ssh-file-recovery). Rotom's three outbound key pairs and separate GitHub recovery key now use AI-named active paths; their local Bitwarden and Infisical recovery copies were byte-verified. The previous local Rotom files remain as dated rollback copies, and old-name Infisical entries remain as rollback copies. The AI Rotom App PEM, Rotom SSH config, and App helper use the new filename and path; App credential issuance passed with output suppressed. Both PVE recovery builders now select the byte-verified `/ssh/pve/users/ai/authorized_keys/authorized_keys` source, and the matching Bitwarden note was reconciled. The physical 128GB PVE recovery USB was refreshed after the rename; its `ai` authorized_keys matched live PVE and its offline RS archive and pinned packages passed verification. See the Recovery USB refresh entry above for rollback copies and the fresh-hardware recovery limit.
| PVE | `jared` | Primary administrator |
| PVE | `fran` (`1001:1001`) | Sudo, `users`, `systemd-journal`, and propagated PVE Administrator role |

On 2026-10-18, Jared verified key-authenticated SSH from Windows workstation Blastoise: `ssh rotom` connects as `jared`, `ssh pve` as `jared`, and `ssh nas` and `ssh gateway` as appliance `root`. The gateway and NAS root consoles are for targeted troubleshooting; routine appliance administration uses UniFi roles. These tests did not establish key persistence across appliance updates or reboots. A Blastoise key was initially authorized for PVE root in error; its subsequent removal was not confirmed. Inspect and resolve that specific authorization through the Jared-executed PVE workflow without removing unrelated keys.

**Blastoise to NAS, verified 2026-12-17:** After the NAS reset, Jared authorized installing his Windows public key for NAS account `jared`. The dedicated Rotom `former-ai-nas` connection reached `UNAS-2`; the supplied Ed25519 fingerprint was `SHA256:ddwa1BlMgKGCUMJtL2e7U+YZYilc2j2cr+bEfxHMVy0`. The existing `/home/jared/.ssh/authorized_keys` was backed up as `/home/jared/.ssh/authorized_keys.before-blastoise-20261218T031828720598Z` before the key was appended. Readback confirmed both the existing key and the new key, unchanged prior bytes, `jared:jared` ownership and mode `0600`; `.ssh` remained mode `0700`. Effective Jared SSH settings allowed public keys and used no forced command; SSH policy was not changed. Jared's Windows debug transcript showed `ssh nas` reaching `192.168.1.70` as `jared`, matching the existing Windows `known_hosts` host key, and authenticating with the new fingerprint using `id_ed25519_jared_windows_to_jared_nas`. This supersedes the October 18 NAS root-alias observation for this tested path, not the other historical tests. Reboot and firmware-update persistence and other client paths remain unverified. See [Personal SSH file recovery](#personal-ssh-file-recovery) for the subsequent Seafile-sourced client copy.

**Wartortle to NAS, verified 2026-12-17:** Jared's personal Mac key initially failed to authenticate as `jared`; the corresponding public key was absent from the rebuilt NAS account's authorized keys. At Jared's direction, the existing `/home/jared/.ssh/authorized_keys` was backed up as `/home/jared/.ssh/authorized_keys.before-wartortle-20261218T032413172019Z`, and only the matching Mac public key was appended. Readback confirmed the prior Rotom and Windows keys remained, prior bytes were preserved, and the file remained `jared:jared` mode `0600` with `.ssh` mode `0700`. The Mac key pair matched; Jared's strict host-checking, key-only command then returned `UNAS-2` and `jared`. The dedicated Wartortle `former-ai-nas` login also worked after the append. No NAS SSH policy changed. Reboot or firmware-update persistence and recovery-copy coverage for the changed NAS authorization remain unverified.

**Wartortle personal NAS alias, verified 2026-12-17:** At Jared's direction, the Mac SSH config gained `nas`, selecting `jared@192.168.1.70`, `id_ed25519_jared_mac_to_jared_nas`, and `IdentitiesOnly yes`. Effective client settings confirmed this selection. A noninteractive, key-only connection with strict host checking returned `SSH_CONNECTION_TEST_OK` from a remote echo; no NAS access policy or key authorization changed. See [Personal SSH file recovery](#personal-ssh-file-recovery) for the subsequent Seafile-sourced client copy.

Docker group membership is root-equivalent. Fran is the sole listed human Docker-group member; Jared and service identities remain outside it.

### Rotom-side SSH client and access register

Jared's current SSH client configuration on Rotom is `/home/jared/.ssh/config`, mode `0600`. These aliases are local to that file and do not define the separate Mac, Blastoise, or other-client configurations:

| Alias | Target | Account | Verified authentication from Rotom |
|---|---|---|---|
| `github.com` | `github.com` | `git` | Existing key pair `~/.ssh/id_ed25519_jared_github` and `.pub`; `IdentityFile` is explicit and `IdentitiesOnly yes` |
| `gateway` | `192.168.1.1` | `jared` | Dedicated `id_ed25519_jared_gateway` key; login verified |
| `nas` | `192.168.1.70` | `jared` | Dedicated `id_ed25519_jared_nas` key; login verified |
| `pve` | `192.168.1.68` | `jared` | Dedicated `id_ed25519_jared_pve` key; login verified |

The GitHub private key and public key have modes `0600` and `0644`, respectively. On 2026-12-17 the existing pair was renamed to `id_ed25519_jared_github` and the SSH config updated; the public/private pair matched and the effective configuration selected the renamed key. On 2026-12-17 Jared subsequently ran `ssh -T git@github.com` from Rotom and GitHub reported successful authentication as `jaredwines`. On 2026-10-20 the existing GitHub pair was corrected from the misspelled basename `d_ed25519_github` to `id_ed25519_github`; no key was regenerated and no GitHub authorization was changed. `ssh -T git@github.com` then authenticated as GitHub account `jaredwines`. The three infrastructure aliases select their dedicated Jared keys with `IdentitiesOnly yes`; key-only login was verified on 2026-12-17. Gateway and NAS appliance-account persistence across updates remains unverified. The separate `id_ed25519_former-ai_rotom` pair remains present and was not changed.

This register records access, not expanded authority: ordinary administration on Rotom remains local; appliance root consoles remain limited to targeted troubleshooting; and PVE work remains Jared-executed. Rotom's `ai` account runs RS GitHub operations with the AI Rotom App; its former repository-specific key remains a recovery credential; Jared's personal GitHub key stays under his account. Never copy Jared's private key into `ai` or record key contents in RS.

**Proposed 2026-12-17, owner-directed:** Jared requested `former-ai-rotom`, `former-ai-gateway`, `former-ai-nas`, and `former-ai-pve` aliases in `/home/jared/.ssh/config`, each connecting as destination user `former-ai` and using the Mac and Windows key basenames `id_ed25519_former-ai_<target>`. The existing Rotom `id_ed25519_former-ai_rotom` pair is present, mode `0600`/`0644`, and its public key matches its private key; its fingerprint was absent from Rotom `former-ai`'s `authorized_keys` during the read-only preflight. The Gateway, NAS, and PVE pairs and Jared's four requested aliases were absent. Strict dedicated AI assistant connections to Gateway and NAS passed the preflight; their existing `former-ai` homes and authorized-key files had the documented ownership and modes, public-key authentication was enabled, and Jared's Rotom key was not among their existing authorized keys. **PVE preflight, verified 2026-12-17:** Under Jared's task-specific direction, the strict `former-ai-pve` alias returned host `pve` and account `former-ai` (UID 1002). The account's home, `.ssh`, and `authorized_keys` had the expected ownership and modes; `sudo -l -U former-ai` showed full sudo, `sshd -t` passed, and effective policy allowed public-key and password authentication with keyboard-interactive authentication disabled. Four existing public keys were listed by fingerprint; Jared's PVE pair was absent on Rotom, so no match was present. No files, keys, or access controls changed. This was a proposed, narrowly scoped exception for Jared's personal client connection from local account `jared` to local account `former-ai`; it does not authorize native AI assistant self-SSH, proxying, agent forwarding, or broader account access. PVE destination administration remains Jared-executed outside task-specific exceptions.

**Implemented 2026-12-17; login verification recorded below:** At Jared's direction, his Rotom SSH config now has the four requested `former-ai-*` aliases and target-specific Ed25519 keys. The pre-existing Rotom key was retained; the three other pairs were generated as `jared`. The matching public keys were appended to each destination `former-ai` authorized-key file, including PVE under Jared's explicit task direction. Rotom uses `127.0.0.1` and its local Ed25519 host public key; the external hosts use the previously trusted Rotom AI assistant host entries. Effective `ssh -G` settings selected each intended user, address and identity with strict host checking and password authentication disabled. Subsequent key-only login verification is recorded below; the assistant did not use Jared's private credentials or self-SSH. Host trust for the local alias has not been independently confirmed, and existing recovery access and negative-key rejection were not rechecked. Preserve existing recovery paths and revalidate after key, host identity or SSH policy changes.

**Verified 2026-12-17:** At Jared’s explicit direction, key-only SSH from local account `jared` succeeded for all four aliases, returning `rotom`/UID 1003, `Cloud-Gateway-Ultra`/UID 1000, `UNAS-2`/UID 1005, and `pve`/UID 1002, each as `former-ai`. Strict host checking was enabled. The local host key was taken from Rotom’s own host public key; an independent host trust comparison, rejection of unrelated keys, and recovery access checks remain unverified. This task-specific verification does not change the standing native AI assistant self-SSH or PVE administration boundaries.

**Echo tests 2026-12-17:** Jared supplied terminal output showing `connected` for his `pve`, `gateway`, `nas`, `former-ai-rotom`, `former-ai-gateway`, `former-ai-nas`, and `former-ai-pve` aliases. After switching to local user `fran`, he supplied the same result for her `gateway`, `nas`, `pve`, `former-ai-rotom`, `former-ai-gateway`, `former-ai-nas`, and `former-ai-pve` aliases. These echo tests establish successful command execution, not independently the authentication method, destination identity, or host-key verification. They do not verify Fran's separate inbound Rotom SSH key. Separately, Rotom's `former-ai` account authenticated to GitHub as `jaredwines/rotom-support` in Jared's supplied output, and direct echo tests passed for its `former-ai-gateway`, `former-ai-nas`, and `former-ai-pve` aliases.

Rotom's separate `ai` SSH client aliases to the remote `ai` accounts on Gateway, NAS, and PVE are recorded in [Rotom AI outbound SSH administration](#rotom-ai-outbound-ssh-administration). Jared's personal alias table above remains specific to `/home/jared/.ssh/config`.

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
| Rotom Ansible CLI and Semaphore UI | `1100:1100` | `/nonexistent` | Non-root container identity for the offline CLI, on-demand CLI profiles, and Semaphore; see below |
| Retained desktopcmd identity | `1001:1001` | `/opt/desktop-commander` | Residual home and workspace; service retired. Infisical also uses numeric UID 1001. |

The five `/home/<service>` directories are absent even though NSS retains those fields. Do not recreate them as deployment or recovery roots. All service accounts are locked.

**Rotom Ansible identity, verified 2026-12-29:** Local user and private group `ansible` are `1100:1100`; the password is locked, shell is `/usr/sbin/nologin`, NSS home is `/nonexistent`, and there are no supplementary groups or Ansible-specific sudo grant. It is separate from `ai` and the five domain accounts. `/srv/rotom/appdata/platform/ansible` is `root:platform` mode `0750`; its non-secret `passwd` file is `root:root` mode `0644` and is bound read-only as the containers' `/etc/passwd`. It supplies synthetic container identity entries, not host SSH credentials. Semaphore runs with Platform group GID `5002` to access its owned service data. The offline CLI does not establish remote access. See [offline inspection](02-Docker-Services.md#inspect-the-offline-ansible-cli), the [Semaphore procedure](02-Docker-Services.md#use-semaphore-ui-for-the-ansible-information-check), and the separate target identities below.

**Ansible identity on PVE, verified 2026-12-30:** PVE user and private group `ansible` are `1100:1100`, with `/home/ansible` mode `0700`, `/bin/sh`, a locked password, no supplementary groups and no sudo permission. Its `.ssh` directory is `0700` and `authorized_keys` is `0600`, both owned by `ansible`. The single target key now has the OpenSSH `restrict` option. `sshd -t` passed, and the non-become one-host information playbook passed with six successful tasks, `changed=0`, `unreachable=0`, and `failed=0`; no Ansible temporary directories remained afterward. The exact previous authorized-keys file is preserved at `/root/rollback/2026-12-30-ansible-pve/authorized_keys.before`, root-owned mode `0600` within a root-owned mode `0700` directory. The password, TTY and TCP-forwarding server policies remain enabled globally; this key's `restrict` option blocks its forwarding and PTY capabilities. This service identity and its `ansible-pve` alias do not replace the separately verified `ai-pve` administrative alias or grant general PVE administration.

**Ansible identities on Gateway and NAS, verified 2026-12-29:** Both target users and private groups are `1100:1100`, with `/home/ansible` mode `0700`, `/bin/sh`, locked passwords, no supplementary groups, and no sudo grants. Their `.ssh` directories are `0700`, and each `authorized_keys` file is `0600`, owned by `ansible` and contains one target-specific key with the OpenSSH `restrict` option. Strict key-only container checks returned the intended `ansible` account and expected host. Gateway's existing public-key policy required no change. NAS's `/etc/ssh/sshd_config.d/20-local-access.conf` now reads `AllowGroups ai jared fran ansible`; the separate `root` and `unifi-drive-ssh` allowlist and restricted rsync `ForceCommand` remain unchanged. The exact prior allowlist file, with metadata, is preserved at `/root/rollback/2026-12-29-ansible-nas/20-local-access.conf-before`. `sshd -t` passed and `ssh.service` was reloaded. The account is not in `sudo`, `unifi-drive`, or `unifi-drive-ssh`; no NAS export, share ACL, or storage ownership was changed. No full scan for pre-existing NAS data owned by numeric UID 1100 was performed.

The Rotom runtime keys are `/srv/rotom/secrets/platform/ansible/id_ed25519_ansible_rotom_to_ansible_{pve,gateway,nas}`, numeric owner `1100:1100` mode `0400`, within a `root:root 0700` directory. The corresponding PVE, Gateway, and NAS host-trust records and SSH configurations are under `/srv/rotom/appdata/platform/ansible`, root-owned mode `0644` inside the `root:platform 0750` parent. The CLI and Semaphore use the same exact target keys and strict SSH aliases; Semaphore mounts these keys and host-trust inputs read-only. HIA's `ansible.cfg`, production inventory, and exact playbook are mounted read-only; no private key or host-key bytes enter HIA or RC. All three runtime keys lack an independently verified backup; if one is lost, an authorized administrator must review targeted replacement through the independent host administration path. Gateway/NAS account persistence across reboot or UniFi firmware updates remains unverified. See the [CLI information check](02-Docker-Services.md#run-the-ansible-information-check) and [Semaphore procedure](02-Docker-Services.md#use-semaphore-ui-for-the-ansible-information-check).

**Semaphore UI login, verified 2026-12-29; TOTP setting updated 2026-12-30:** The administrator credential is recorded in Infisical as `ROTOM_SEMAPHORE_ADMIN_CREDENTIALS`, initialized from the approved `ROTOM_PRIMARY_CREDENTIALS` pair. Exact-key retrieval and direct UI sign-in succeeded after the bootstrap inputs were removed from the service. The persistent access-key encryption entry is `ROTOM_SEMAPHORE_ACCESS_KEY_ENCRYPTION`; the runtime configuration is retained at `/srv/rotom/secrets/platform/ansible/semaphore-config/config.json`. The older `ROTOM_SEMAPHORE_CREDENTIALS` entry remains malformed and unused; do not use or remove it as part of this task. No value is recorded here. RC sets `SEMAPHORE_TOTP_ENABLED=false` and `SEMAPHORE_TOTP_ALLOW_RECOVERY=false`, disabling Semaphore's TOTP feature and recovery. The SQLite `user__totp` table contains zero enrollment rows. Password authentication remains required. Jared chose this configuration for the public route. Limit access to the administrator account; a Semaphore administrator can alter templates and run code with the service's mounted SSH keys and available networks. Do not reuse this credential as a target SSH credential.

<a id="2-ownership-and-permission-contracts"></a>

## Ownership and Permission Contracts

`/srv/rotom` is root-administered. Declarative `stacks/` content and any separately present script location, mutable `appdata/`, protected `secrets/`, and any explicitly retained recovery material have different ownership and exposure requirements. Preserve existing owners, modes, ACLs, and default ACL inheritance.

On 2026-10-17 named ACL entries were applied recursively under `/srv/rotom` for `jared` and `fran`: read and directory traversal, with execute also granted on files already executable. Directory default ACLs carry both named entries for new children. This includes `/srv/rotom/secrets`; it does not change service ownership. ACL masks were recalculated, potentially making pre-existing group entries effective; do not infer unchanged group access from unchanged ownership. A check found both default entries on all 5,934 directories then present, and spot checks verified access; it did not establish effective read access for every file.

Default ACLs are limited by the creation mode and later permission changes: a file created as `0600` or directory as `0700` can mask inherited named access. Use the diagnosis procedure above and authorized sudo when ordinary access is denied; no automatic ACL repair is installed or implied. The earlier recursive change under `/home` was reversed for entries in the saved pre-change ACL snapshot. Files created after that snapshot were not included in the restore. Spot checks confirmed the original home-directory ACLs and private-key modes; a complete audit of post-snapshot home items was not performed.

Smart Home Compose files retain their service ownership; check current modes and effective ACLs rather than relying on historic restrictive modes. Historical Game Servers ACL cleanup predates the 2026-10-17 named grants.

<a id="3-nas-numeric-identity"></a>

## NAS Numeric Identity

The current NFSv4.1 mounts use `sec=sys`. Verify access using the service UID and GID. Current storage GIDs are Platform `5002`, Libraries `5000`, Hosted Websites `5004`, Game Servers `5001`, and Smart Home `5003`.

The NAS commonly displays owner UID `988` on export roots. Rotom may map that number to an unrelated local name; interpret it numerically. Do not recursively rewrite NAS ownership merely to make displayed names look familiar.

Use the owning service identity for ordinary service-specific administration. Root, sudo, and Docker administrators remain privileged across these boundaries.

<a id="4-application-specific-boundaries"></a>

## Application-Specific Boundaries

- Command Center runs as image identity UID `10001`; no host NSS account owns that number. Its exact appdata root is `10001:5002`, mode `2770`, so the container owner can write while the Platform GID remains the owning service domain. Its secret directory is `root:5002`, mode `2750`; the exact password file is `10001:5002`, mode `0400`, and is mounted read-only. Do not normalize this exception to Platform UID `997`, broaden the secret mount, or grant Docker/NAS access.
- Sambee runs as image identity UID:GID `1000:1000`. Its Platform parent root is `platform:platform`, mode `2750`; mutable `data/` and the read-only browser compatibility override are `jared:jared`, and the protected Sambee secret directory is `root:platform`, mode `2750`. Preserve the exact application-owned database and individual protected credential files; never document or expose their contents, grant the container a host SMB mount, or broaden the secret bind.
- Seerr runs as image identity UID:GID `1000:1000` without a Compose user override. Its Libraries configuration root is `/srv/rotom/appdata/libraries/seerr/config`, created as numeric `1000:1000`, mode `0750`. Preserve that rootless boundary and the image-managed configuration ownership; do not grant it a NAS bind, Docker socket, privileged mode, or a host secret mount. Its saved integration configuration can contain protected values, so do not print or record its contents.
- Audiobookshelf runs as Libraries UID:GID `127:5000`. Its VM-local `/config` and `/metadata` roots are owned by that identity, and its only NAS write root is `/mnt/nas-libraries/audiobooks`, mode `2770`. Its root account username is `jwines760@gmail.com`; a root-only host copy of its password remains under `/srv/rotom/secrets/libraries/audiobookshelf` for private local recovery and is not mounted in the container. Use Infisical for routine AI assistant login; never record the value. Changing its username invalidates existing login sessions.
- Paperless application processes use Libraries identity; authoritative media is `/mnt/nas-libraries/documents/paperless`.
- **Seafile synchronized client data:** The enabled `seafile-client-jared.service` remains the sole sync client and owns `/home/jared/seafile/shared-folder`. The existing ACLs now resolve to `ai`: `/home/jared` grants traversal only (`--x`), `/home/jared/seafile` grants read/traverse (`r-x`) with a matching default ACL for descendants, and the shared-folder tree grants read/write/traverse with defaults for newly synchronized content. `/home/ai/seafile/shared-folder` is the current symlink to the synchronized folder. On 2026-12-24, `ai` passed directory read, traversal, and write-permission checks through the symlink; no content was created, deleted, or changed. No access to Jared's Seafile CLI state or unrelated home content is granted. Preserve Jared ownership and the sole-client arrangement; recheck after ACL, client path, service identity, or symlink changes.
- qBittorrentVPN uses Libraries storage identity and a fail-closed NFS/sentinel contract.
- RomM has no Compose user override. Its broader game-library bind is read-only, while the nested ROM-upload bind is writable; browser-uploaded ROM files were observed as `root:5000`, mode `0644`. Preserve that narrow boundary and observed ownership unless an explicit ownership change is authorized and verified.
- Palworld uses Game Servers identity and VM-local state.
- Home Assistant and Homebridge use Smart Home identity and VM-local state.
- Aloha's and Jared Wines' site content is owned within Hosted Websites roots; this ownership contract is independent of whether a site container is running.

<a id="5-administrative-and-credential-boundaries"></a>

## Administrative and Credential Boundaries

- RC Git remains under `jared`; its narrow root-owned credential wrapper issues only an RC-scoped AI Rotom App token through the `ai` helper. The App private key stays `ai`-restricted. See [02 — Update Rotom Compose Configuration](02-Docker-Services.md#update-rotom-compose-configuration) for the authentication and recovery procedure.

- Rotom RS GitHub operations run as `ai` through the AI Rotom App; the former repository-specific key remains a recovery credential; Jared's Mac retains its independent RS checkout and personal GitHub access. Do not copy Jared's private key into `ai`.
- The Rotom Support SSH deploy pair and the separate AI Rotom GitHub App PEM have verified recovery copies in the new personal project. Use [Personal SSH file recovery](#personal-ssh-file-recovery) for the current paths and access boundaries.
- Protected local Restic credential files remain root-only and their values are never documented. Do not change or rotate a repository password as routine work. Authorized copies include the dedicated Rotom Infisical project and the personal Bitwarden item documented in [05 — Rotom Restic](05-Backup-and-Restore.md#2-rotom-restic-backup).
- Service secrets remain under `/srv/rotom/secrets`; the named ACL policy above gives Jared and Fran read/traverse access where effective. Preserve service ownership and avoid exposing credential contents.
- The retained `desktopcmd` account remains locked; the Desktop Commander service registration was removed. Its numeric UID is also used by Infisical.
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

- Fran's direct Rotom key-only login has not been rechecked after the account rename; the mapped public key is present under the current `ai` account.
- The October 15 root-only pre-change NAS-recovery helper and matching shared-bridge archives were not found on the guest root filesystem in the December 9 read-only audit. Do not treat historical records of their creation as proof of current availability; document 05 owns the recovery limitation.
- NAS-side metadata persistence after a future NAS reconfiguration or update.
- Any proposed new service identity, storage GID, or privilege grant.
- The [backup record](05-Backup-and-Restore.md) preserves the earlier snapshot check separately from the completed SSH recovery verification. The December 9 and 14 imports belonged to the previous project and were not individually checked in a later Restic recovery point. The Blastoise folder's broad export omitted two entries that direct personal lookups found; do not use export count alone as a complete inventory. Seafile's `shared-folder` trash was cleared after the protected Rotom staging files and live Seafile key folder were removed or found absent. Seafile's underlying blocks, NAS snapshots, and Restic recovery points may retain older copies; no physical-erasure claim was verified. Recheck full project membership before relying on its access boundary; the client-side recovery check was owner-reported without an outage rehearsal.
- A historical read-only audit of the previous project on 2026-12-14 with Jared's temporary personal CLI profile found `dev`, `prod`, and `staging`; only `prod` contained SSH recovery entries. Folder listing returned 102 names across five host folders, while direct lookup found both omitted Blastoise `UNASSIGNED_ID_ED25519_ROTOM_WINDOWS_{PRIVATE,PUBLIC}` names, for 104 accessible names total. The 102 listed values decoded as nonempty Base64 file copies; the two unassigned values did not. Direct comparison with live Rotom, Gateway, and NAS sources matched 50 of 54 entries. Rotom `former-ai_KNOWN_HOSTS` contained all 12 stored lines plus one live-only line; Rotom `SSHD_CONFIG`, Gateway `SSHD_CONFIG`, and NAS `SSHD_CONFIG_D_20_former-ai_CONF` also differed. PVE had live SSH files but no personal-project folder. No vault or source file was changed. The temporary CLI profile was revoked and removed. These discrepancies describe the superseded project. The replacement project's byte comparisons are recorded in [Personal SSH file recovery](#personal-ssh-file-recovery).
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

After personal recovery project, Bitwarden access, copied entry or independent recovery changes, reconcile the copies and repeat the applicable recovery checks in [Personal SSH file recovery](#personal-ssh-file-recovery).

After Wartortle SSH key or alias changes, repeat the client and recovery checks in [Wartortle macOS SSH key filenames](#wartortle-macos-ssh-key-filenames).
