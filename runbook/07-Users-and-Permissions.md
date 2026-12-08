# 07 - Users and Permissions

<a id="8-outstanding--needs-verification"></a>

**Documentation set:** Rotom Support
**Document role:** Canonical source for Linux accounts, UID/GID identities, groups, privileges, ACLs, and access policy
**Hosts:** PVE hypervisor `pve` and Debian VM `rotom`  
**Baseline verified:** Current state reconciled through 2026-10-15; SSH client and access evidence updated through 2026-10-24; Command Center exception verified 2026-10-24; Sambee ownership boundary verified 2026-11-09; see outstanding items for remaining verification
**Documentation updated:** 2026-12-07 — Promote credential operations and clarify unresolved access evidence
**Related canonical sources:** `01-Rotom-Server-Inventory.md`, `02-Docker-Services.md`, `04-NAS-and-Storage.md`, `06-Maintenance-and-Automation.md`  
**Index:** [01-Rotom-Server-Inventory.md](01-Rotom-Server-Inventory.md)  
**Change history and update rules:** [00-Rotom-Change-Log.md](00-Rotom-Change-Log.md)

Record substantive changes to this document in the change log as part of the same task, following its maintenance guide.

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
- Retrieve a requested Rotom login or explicitly add/update a credential: use the [Bitwarden Secrets Manager Credential Workflow](#bitwarden-secrets-manager-credential-workflow).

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

## Bitwarden Secrets Manager Credential Workflow

Use the dedicated **Rotom Credentials** project only for Rotom credentials Jared selects for AI assistant use. Do not bulk-import personal vault items or discover and copy credentials automatically. Jared may add values in Bitwarden, or an AI assistant may add/update them when Jared explicitly asks. Routine retrieval of a requested credential does not require separate approval. Keep values out of RS, chat, recorded terminal output, command arguments, and logs; capture them without echoing or logging. Existing service-runtime files and their owners, modes, and mounts remain unchanged unless separately authorized.

When a Rotom task reaches a login prompt or a clear authentication failure, check Bitwarden for the matching service credential and use the lookup procedure below. A connection, service availability, TLS, or certificate error alone is not a reason to retrieve credentials. If the matching secret is missing or incomplete, or the login is rejected, stop and report the service and secret name. Do not change or rotate credentials unless Jared explicitly directs it.

Store each application login as one secret containing both username and password. Name it `ROTOM_<SERVICE>[_<ACCOUNT>]_CREDENTIALS` in uppercase with underscores; use a concise service name and include an account label when needed to distinguish logins. Examples are `ROTOM_HOME_ASSISTANT_CREDENTIALS` and `ROTOM_CADDYUI_ADMIN_CREDENTIALS`. Put the fields on separate lines in the value, labeled `User:` and `Password:`. For example:

```text
User: [username]
Password: [password]
```

Give the secret a concise, useful note identifying the service and Rotom login context without repeating credential values. For other secret types that have no username/password pair, use `ROTOM_<SERVICE>[_<ACCOUNT>]_<FIELD>`, such as `ROTOM_RESTIC_REPOSITORY_PASSWORD` or a service-specific `TOKEN`/`API_KEY`. Keep the Restic password as its own password-only secret; do not change or rotate it as routine work.

### Find and read a requested login

Use the protected local token file to authenticate; never place the token in a command argument or print it. Find the organization ID with `bws project list --output json`, then use `client.secrets().list(organization_id)` from the Bitwarden SDK to match the exact key name and obtain its ID; this listing returns metadata only. Do not use `bws secret list` for this lookup: its output includes values for every accessible secret. Retrieve only the requested secret by ID. With `BWS_ACCESS_TOKEN` loaded from the protected local token file, capture the CLI response in memory and parse its `value` without printing it:

**Credential-sensitive**

```python
import json, os, subprocess
from pathlib import Path

secret_id = "<ID from the names-only list>"
env = os.environ.copy()
env["BWS_ACCESS_TOKEN"] = Path("/srv/rotom/secrets/rotom-codex/bws-access-token").read_text().strip()
result = subprocess.run(
    ["bws", "secret", "get", secret_id, "--output", "json"],
    env=env, capture_output=True, text=True, check=True,
)
value = json.loads(result.stdout)["value"]
fields = {}
for line in value.splitlines():
    label, separator, content = line.partition(":")
    if separator and label in {"User", "Password"}:
        fields[label] = content[1:] if content.startswith(" ") else content
if set(fields) != {"User", "Password"}:
    raise ValueError("Expected User and Password fields; stop and check the key name.")
user, password = fields["User"], fields["Password"]
# Use these variables only for the requested task; never print or log them.
```

Do not display or log the value, include it in chat, or change the secret during lookup. If either field is missing, stop and report the key name only.

The **Rotom Codex** machine account is intentionally assigned **Can read, write** access only to the **Rotom Credentials** project, per Jared's direction. An AI assistant may use it to retrieve a matching credential without separate approval for each lookup. Create, edit, rename, or delete a credential only when Jared explicitly directs that change. Verify presence or changes by key name only. For a retrieval test, use a disposable, noncritical test secret, suppress its value from output, and remove it after testing; do not recreate a test entry Jared has removed.

Restic repository passwords must not be changed or rotated as routine work. When Jared authorizes a copy, it may be stored in this project under the field-based naming rule above; preserve the root-only local credential file and never document the value. See [05 — Backup and Restore](05-Backup-and-Restore.md#run-and-verify-rotom-restic-backup) for its local handling boundary.

<a id="1-current-identity-and-access-model"></a>

## Current Identity and Access Model

### Human administrators

| Host | Account | Current access |
|---|---|---|
| Rotom | `jared` | Primary administrator; sudo and GitHub/RS owner workflow. Sudo authentication timestamp timeout: 120 minutes (`timestamp_timeout=120`); timestamp type is global |
| Rotom | `fran` (`1002:1002`) | Full sudo; groups include `users` and Docker GID `989` |
| PVE | `jared` | Primary administrator |
| PVE | `fran` (`1001:1001`) | Sudo, `users`, `systemd-journal`, and propagated PVE Administrator role |

On 2026-10-18, Jared verified key-authenticated SSH from Windows workstation Blastiorse: `ssh rotom` connects as `jared`, `ssh pve` as `jared`, and `ssh nas` and `ssh gateway` as appliance `root`. The gateway and NAS root consoles are for targeted troubleshooting; routine appliance administration uses UniFi roles. These tests did not establish key persistence across appliance updates or reboots. A Blastiorse key was initially authorized for PVE root in error; its subsequent removal was not confirmed. Inspect and resolve that specific authorization through the Jared-executed PVE workflow without removing unrelated keys.

Docker group membership is root-equivalent. Fran is the sole listed human Docker-group member; Jared and service identities remain outside it.

### Rotom-side SSH client and access register

Jared's current SSH client configuration on Rotom is `/home/jared/.ssh/config`, mode `0600`. These aliases are local to that file and do not define the separate Mac, Blastiorse, or other-client configurations:

| Alias | Target | Account | Verified authentication from Rotom |
|---|---|---|---|
| `github.com` | `github.com` | `git` | Existing key pair `~/.ssh/id_ed25519_github` and `.pub`; `IdentityFile` is explicit and `IdentitiesOnly yes` |
| `gateway` | `192.168.1.1` | `root` | Password prompt and successful login |
| `nas` | `192.168.1.70` | `root` | Password prompt and successful login |
| `pve` | `192.168.1.68` | `jared` | Password prompt and successful login |

The GitHub private key and public key have modes `0600` and `0644`, respectively. On 2026-10-20 the existing GitHub pair was corrected from the misspelled basename `d_ed25519_github` to `id_ed25519_github`; no key was regenerated and no GitHub authorization was changed. `ssh -T git@github.com` then authenticated as GitHub account `jaredwines`. The infrastructure aliases have no dedicated `IdentityFile` or `IdentitiesOnly` setting and were verified through password authentication. The separate `id_ed25519_codex_rotom` pair remains present and was not changed.

This register records access, not expanded authority: ordinary administration on Rotom remains local; appliance root consoles remain limited to targeted troubleshooting; PVE work remains Jared-executed; and all RS GitHub operations run as `jared`. Never copy Jared's private key into a service account or record key contents in RS.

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

`/srv/rotom` is root-administered. Declarative `stacks/` and `scripts/` content, mutable `appdata/`, protected `secrets/`, and any explicitly retained recovery material have different ownership and exposure requirements. Preserve existing owners, modes, ACLs, and default ACL inheritance.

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
- Audiobookshelf runs as Libraries UID:GID `127:5000`. Its VM-local `/config` and `/metadata` roots are owned by that identity, and its only NAS write root is `/mnt/nas-libraries/audiobooks`, mode `2770`. Its root account username is `jwines760@gmail.com`; its current password is in a root-only host file under `/srv/rotom/secrets/libraries/audiobookshelf`; never record its value or mount it in the container. Changing its username invalidates existing login sessions.
- Paperless application processes use Libraries identity; authoritative media is `/mnt/nas-libraries/documents/paperless`.
- qBittorrentVPN uses Libraries storage identity and a fail-closed NFS/sentinel contract.
- RomM has no Compose user override. Its broader game-library bind is read-only, while the nested ROM-upload bind is writable; browser-uploaded ROM files were observed as `root:5000`, mode `0644`. Preserve that narrow boundary and observed ownership unless an explicit ownership change is authorized and verified.
- Palworld uses Game Servers identity and VM-local state.
- Home Assistant and Homebridge use Smart Home identity and VM-local state.
- Aloha's and Jared Wines' site content is owned within Hosted Websites roots; this ownership contract is independent of whether a site container is running.

<a id="5-administrative-and-credential-boundaries"></a>

## Administrative and Credential Boundaries

- RS GitHub operations run as `jared`; do not copy Jared's private key into a service account.
- Protected local Restic credential files remain root-only and their values are never documented. Do not change or rotate a repository password as routine work; an authorized copy may be stored in the dedicated Rotom Bitwarden Secrets Manager project.
- Service secrets remain under `/srv/rotom/secrets`; the named ACL policy above gives Jared and Fran read/traverse access where effective. Preserve service ownership and avoid exposing credential contents.
- Remote Desktop Commander remains locked, has no sudo or Docker membership, and uses its existing outbound service registration without exposing its device state.
- Fran's PVE SSH key is authorized for her own `fran` account and was verified with key-only authentication on 2026-10-24. Rotom SSH authorization remains separate and unverified; password/sudo and PVE browser access do not establish it.

<a id="7-reconstruction-critical-information"></a>

## Reconstruction-Critical Information

- Preserve numeric UID/GID contracts rather than names alone.
- Preserve locked service-account status.
- Preserve root-only local secret and backup credential files. An authorized protected Bitwarden copy does not change local ownership or permissions; never document credential values.
- Preserve setgid and ACL behavior on service storage.
- Preserve Docker-group membership as an explicit root-equivalent grant.
- Preserve Jared's RS/GitHub identity separation from service accounts.
- Verify selected recovery material before changing an account, ownership, or home path.

<a id="8-outstanding-needs-verification"></a>

## Outstanding / Needs Verification

- Fran's separate Rotom SSH-key authorization and key-only verification.
- Blastiorse's key was initially authorized for PVE root in error during the 2026-10-18 work; its removal was not confirmed. Preserve that uncertainty from the [human-administrator access record](#human-administrators). Any targeted verification or correction follows the Jared-executed PVE workflow and must preserve unrelated keys.
- Exact owner intent for any remaining root-only rollback artifact.
- NAS-side metadata persistence after a future NAS reconfiguration or update.
- Any proposed new service identity, storage GID, or privilege grant.
- Jared confirmed the Rotom Codex machine account should retain **Can read, write** access to the dedicated project. The current project listing contains no test key; no retrieval test was performed after Jared removed it.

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
