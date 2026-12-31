# 09 - RS Change History

## 2026-12-31 — Deprecate RS as an operating authority

- **Files changed:** `README.md`, `AGENTS.md`, `runbook/00-Rotom-Change-Log.md`, `runbook/01-Rotom-Server-Inventory.md`, and this history.
- **Status:** Documentation only; RS deprecated as an operating authority.
- **Changes:** Owner directed retirement without requiring PVE recovery verification. The existing PVE recovery material is explicitly unverified historical source material for future HIA Ansible work. HIS owns current procedures; HIA owns future automation. No live recovery or infrastructure change was performed.
- **Evidence:** Owner direction in this conversation; `rs check` passed before the edit. HIA/HIS routing updates and GitHub archive status remain to be completed.
- **Outstanding:** Publish this change through the guarded `rs` workflow, update current HIS/HIA routing, archive RS on GitHub, and remove Rotom's write access when the owner completes that step. PVE recovery verification is not required for RS retirement.

**Document role:** Protected dated RS change history; current maintenance rules remain in [00 - RS Governance and Change Control](00-Rotom-Change-Log.md#current-documentation-maintenance-rules).

## Change History

## 2026-12-30 — Accept HIS for routine server procedures

- **Files changed:** `AGENTS.md`, `README.md`, `guide/Editing-Docker-Compose.md`, `internals/agents/rotom-global-AGENTS.md`, `internals/publisher/README.md`, `internals/tooling/repository/test-rr-runbooks`, `runbook/00-Rotom-Change-Log.md`, `runbook/01-Rotom-Server-Inventory.md`, `runbook/02-Docker-Services.md`, `runbook/06-Maintenance-and-Automation.md`, and this history.
- **Status:** Repository documentation and authority routing only. The owner accepted HIS as the routine-procedure authority for Rotom, Gateway, NAS, and PVE. RS remains available for recovery and rollback. No host, account, Compose, service lifecycle, or recovery-media change was made.
- **Changes:** Updated RS root instructions, onboarding, the inventory router, current procedure references, the RC guide, and publisher documentation to route routine work to HIS. RS document 02 retains RC deployment-state, recovery, and rollback evidence, not routine procedure authority. The dated history below earlier entries remains unchanged as historical evidence. The accepted HIS authority decision is recorded in HIS project-system at commit `71e150e7c0e485d148859920f2dd79aec19968ce` (PR #25); HIA PR #6 and HIC PR #2 also merged authority-routing updates.
- **Boundary and remaining gates:** HIA recovery packaging is not released, PVE recovery-media contents are not verified, and fresh-hardware recovery has not been rehearsed. The HIA recovery and full Compose deployment entries remain fail-closed. Do not infer that this authority decision activates those workflows or authorizes host changes. Client-specific installed instructions remain separate from repository source updates.
- **Validation:** `bash internals/tooling/repository/test-rr-runbooks`, `python3 internals/tooling/repository/test-rs-docs`, `rs lint`, and `git diff --check` passed. The final diff was reviewed for authority routing, preserved history, safety boundaries, and unrelated changes.

## 2026-12-30 — Reconcile the merged HIC staging workflow

- **Files changed:** `guide/Editing-Docker-Compose.md`, `runbook/01-Rotom-Server-Inventory.md`, `runbook/02-Docker-Services.md`, `runbook/08-Rotom-Directory-Tree.txt`, `runbook/09-RS-Change-History.md`, and `internals/tooling/repository/test-rr-runbooks`.
- **Status:** Documentation only; HIC and HIA changes were merged and their descriptions reconciled. No additional RC unit or service lifecycle action.
- **Changes:** Updated the inventory, current RC procedure, directory tree, supplementary Compose guide, and structural assertion for HIC PR #1 merged as `6e2e948b656dcedeb8b34e0506f4c9844ea956ec` and HIA PR #3 merged as `7af7a63cdefb6779cc2326ca14728cb9a43ba072`. Clarified HIC source versus live destinations, exact HIC revision pins, one-unit Ansible staging and host-helper installation, and the no-lifecycle boundary. Updated HIA PR #3's description to record its merged state and preserved PVE recovery mirror.
- **Verified:** HIC `main` is `b3792456b9218072a1e765e17d9b4b0f2e4b5403`; comparison with tested candidate `1944f6277c355fb44ab61772a5fc92d86cb0d999` shows only `AGENTS.md` and `README.md` changed. The current 28-file source-to-live comparison returned zero content mismatches. HIA `main` is `7af7a63cdefb6779cc2326ca14728cb9a43ba072`; the local mounted HIA playbook and manifest Git blobs match that revision. The local HIC source checkout is clean at `1944f6277c355fb44ab61772a5fc92d86cb0d999`, and the live checkout is clean at `afae761a5c77ecf773f16d75834e612009bc2a31`. Default and `tools`-profile Compose validation passed. The local HIA checkout's modified `AGENTS.md` and untracked runtime inputs were preserved. No mapped unit beyond `platform/ansible` was installed, and no Semaphore task or staging playbook was run after the HIA merge. Required `test-rr-runbooks`, `test-guides`, `test-rs-docs`, `rs lint`, and `git diff --check` passed.
- **Cross-repository impact:** Read-only CRIF review found its HIC-to-HIA relationship still describes the deployment mapping as unimplemented and fail-closed. That record needs a scoped update to reflect the merged stage-only map while preserving the full-deployment boundary. No CRIF files were changed.
- **Outstanding:** No post-merge Semaphore task run was performed. The CRIF relationship entry still needs its scoped update; no CRIF files were changed.


## 2026-12-30 — Activate the HIC one-unit staging profile

- **Files changed:** `runbook/02-Docker-Services.md` and this history.
- **Status:** Implemented and verified for one RC unit. No persistent service lifecycle action or target-host change.
- **Changes:** Installed the staged `platform/ansible` Compose file from HIC PR #1 head `1944f6277c355fb44ab61772a5fc92d86cb0d999` using the reviewed host helper. RC commit `afae761a5c77ecf773f16d75834e612009bc2a31` was pushed to HIC `main`. The live profile now has read-only HIC and HIA inputs, a writable stage bind, and network isolation. Added the exact HIA PR #3 playbook and manifest files to the existing local HIA checkout for the referenced mounts; left its pre-existing `AGENTS.md` modification intact.
- **Verified:** HIC source, staged bundle, and live RC Compose hashes match at `b0211fd21e75b2d0d89a3133103457b45ca043342a4afd43ebe7bd8f21e24d4e`. The helper retained transaction `platform_ansible-1944f6277c355fb44ab61772a5fc92d86cb0d999-228d0d73cc0c48d1b66cde8bb9001fc2` and preserved destination ownership, mode, and ACLs. Default and `tools`-profile Compose validation passed. A transient profile container passed Ansible syntax checking of the mounted stage playbook and was removed. Semaphore container ID `d836eb9799a87b2e291887587a8feb50dd1bd43de27a703acfa35fd884498a8e` remained running and unchanged. The HIA mounted files match HIA PR #3 blobs; their local SHA-256 values are recorded in document 02.
- **Cross-repository impact:** HIC `main` advanced to the reviewed RC commit. HIC PR #1 and HIA PR #3 remain open drafts; GitHub reports HIC PR #1 not mergeable and HIA PR #3 mergeable. Neither was merged. No HIA default-branch, CRIF, or HIS source change was made.
- **Outstanding:** The HIA runtime inputs remain untracked in the local HIA checkout; verify their recorded hashes against the reviewed draft before another stage run. No other mapped HIC unit was installed. HIC PR #1 needs its base and mergeability reconciled before any future merge.

## 2026-12-30 — Prepare and stage the HIC Ansible unit

- **Files changed:** `runbook/02-Docker-Services.md`, `runbook/08-Rotom-Directory-Tree.txt`, and this history.
- **Status:** Host source and allowlist updated; one unit staged and verified. No live RC file or service changed.
- **Changes:** Advanced `/srv/rotom/hic-source` to HIC PR #1 head `1944f6277c355fb44ab61772a5fc92d86cb0d999` and installed HIA PR #3's 28-file map from head `4611c24cbfa0868e719068c51eea48d03f6ddaaa`. Preserved the prior 27-file root manifest at `/srv/rotom/appdata/platform/ansible/hic-transactions/compose-deployment-manifest.before-4611c24.json`. Staged only `platform/ansible` under its commit-specific private stage path. The host installer was not invoked.
- **Verified:** HIC origin is canonical and the detached source checkout is clean at `1944f6277c355fb44ab61772a5fc92d86cb0d999`. The installed manifest is `root:root` mode `0644`, contains 28 entries, and maps Caddy JSON. Its previous manifest backup is `root:root` mode `0600`. The installed helper's SHA-256 matches the HIA PR source. The one-file stage bundle declares the exact HIC commit, unit, source, and destination; source and stage SHA-256 values both equal `b0211fd21e75b2d0d89a3133103457b45ca043342a4afd43ebe7bd8f21e24d4e`. The staged Compose passed `docker compose config -q`. The pinned community EE ran with network disabled, read-only root, UID:GID `1100:1100`, dropped capabilities, and no Docker socket. HIA's 15 standard-library tests passed. The active RC checkout is clean and its Ansible Compose file has no staging mounts; that live file remains different from the candidate. No container lifecycle action occurred.
- **Cross-repository impact:** HIC PR #1 and HIA PR #3 remain open drafts and neither default branch changed. No HIS or CRIF repository was modified.
- **Outstanding:** Installing the staged unit would change `/srv/rotom/stacks/platform/ansible/compose.yaml`; it was left untouched under the existing no-live-stack boundary. Persistent CLI and Semaphore staging mounts remain inactive.

## 2026-12-30 — Verify Semaphore information checks after disabling TOTP

- **Files changed:** `runbook/02-Docker-Services.md` and this history.
- **Status:** Implemented and verified.
- **Changes:** Ran the three saved public Semaphore templates after disabling server-side TOTP and recovery. Each task was started with only its saved template ID and fixed one-host `--limit`; no repository, inventory, playbook, arguments, or template settings were changed.
- **Evidence:** Password login through the public Semaphore API succeeded (HTTP `204`). The templates used HIA `main` at `3b3c29ab256117fd32031008b025b4457fac620c`, the `HIA Production Inventory` resource referencing `inventories/production.yml`, and `playbooks/collect-system-information.yml` (SHA-256 `d772404fab9bf37ff0735cfcdd562ea6aabe903c81c89dbd1b8d23a375cb3e3a`). Semaphore task 5 (PVE), 6 (Gateway), and 7 (NAS) each reported six successful tasks, `changed=0`, `unreachable=0`, and `failed=0`. The selected hosts were `pve-host`, `gateway-host`, and `nas-host`; strict service SSH checks found no remaining Ansible temporary entries on any target.
- **Cross-repository impact:** HIA and HIC sources were not changed; HIA `main` was verified at the recorded revision before the runs. No downstream repository was modified.
- **Outstanding:** None.

## 2026-12-30 — Refresh HIC and HIA draft source pins

- **Files changed:** `runbook/02-Docker-Services.md` and this history.
- **Status:** Documentation only; source and draft-status checks verified. No live RC change.
- **Changes:** Updated the current HIC `main` pin to `574dd0a29e0e25e9f63135028c1b8e2399c31c72`, HIC PR #1 to head `1944f6277c355fb44ab61772a5fc92d86cb0d999`, and HIA PR #3 to head `4611c24cbfa0868e719068c51eea48d03f6ddaaa`. HIA's draft manifest now maps 28 paths to the current HIC draft head. The earlier same-day draft-status entry remains preserved as historical evidence.
- **Verified:** GitHub reports HIC PR #1 and HIA PR #3 open, draft, and mergeable. The HIA branch's 15 standard-library tests passed; `git diff --check` passed, and all 28 mapped source paths exist as regular files in HIC candidate `1944f6277c355fb44ab61772a5fc92d86cb0d999`. Comparing `9dff7fc7cf0a99c20effce9d17cb214e5e5107f9` to that HIC head showed only the two Semaphore TOTP environment values changed in the Ansible Compose file; the Caddy Compose and JSON inputs used by the prior staging check are unchanged. The HIA draft description now records the current source pins and boundaries.
- **Cross-repository impact:** Reviewed CRIF `main` at `eecebaace40c75449a76c94e540c263871103126` (workflow blob `a1382810571cd9df9ca607e20ba2e5e21201c213`; relationship blob `325f718a33d88e9e82b61606c9dab89a43f13c2b`) and HIS `main` at `c8864645f80daf72924af1618bc8c6ca0dbd9eba` (project-system blob `cac08def10013f4a3bceb9b4ff342f5d8cd1749f`). The HIC-to-RS and planned HIC-to-HIA edges remain applicable. Both PR descriptions were refreshed; neither default branch was changed. HIS `main` still pins the earlier RS source and remains staged for a separate source refresh and procedure-acceptance review.
- **Outstanding:** The host HIC source checkout remains pinned at trial head `5fe06b4250e09b0c029953b570f99da1c3f8d29b`; the installed host map remains the 27-file revision from `d42f261232f4428edfceaa4472c61c5922b10668`. Candidate source and persistent mounts remain inactive; neither draft was merged. The recovery USB is not attached, and fresh-hardware recovery remains untested.

## 2026-12-30 — Reconcile HIC and HIA folder-layout drafts with current main

- **Files changed:** `runbook/02-Docker-Services.md`, `runbook/08-Rotom-Directory-Tree.txt`, and this history.
- **Status:** Draft-only repository reconciliation and disposable staging verification; no live RC change.
- **Changes:** Reconciled HIC PR #1 with current HIC `main` by carrying the Caddy Compose and JSON files under the host-separated tree. Updated HIA PR #3's exact source map to 28 files and reconciled its `AGENTS.md` and `README.md` with current HIA `main`. Both PRs remain open drafts and neither was merged. The source checkout, installed host allowlist, helper, and active Compose services were not changed.
- **Verified:** HIC `main` is `a913709e938d21156cd0232d06f5b9fc8b8d1f16`; HIC PR #1 is open/draft at `9dff7fc7cf0a99c20effce9d17cb214e5e5107f9`, with current `main` in its ancestry. The 27 identity-verified renames were at migration commit `d42f261232f4428edfceaa4472c61c5922b10668`; later draft commit `5fe06b4250e09b0c029953b570f99da1c3f8d29b` adds the proposed Ansible profile to `platform/ansible/compose.yaml`. GitHub currently reports HIC PR #1 as not mergeable, although compare reports zero commits behind and a local merge-tree check found no conflict; resolve this discrepancy before any merge. HIA `main` is `3b3c29ab256117fd32031008b025b4457fac620c`; HIA PR #3 is open/draft and mergeable at `e57ab8cba8c12acddd52f6d40d88aafee4e88726`, retaining the earlier `73caa6e6a5aa69fb5e63f8cd85775f14026b8b11` history. All 15 HIA standard-library tests passed. Ansible extra-var attempts to override `hic_source_root` and `stage_root` were rejected by the fixed-mount assertion before any bundle was created. A temporary network-disabled run of the pinned community EE staged the Caddy Compose and JSON sources from the HIC draft and verified both SHA-256 checksums in the ephemeral bundle. The candidate JSON parsed and candidate Compose passed `docker compose config -q`. No host install or Caddy lifecycle action followed. The protected host source checkout is still clean at `5fe06b4250e09b0c029953b570f99da1c3f8d29b`; the root-owned installed manifest still has 27 entries from `d42f261232f4428edfceaa4472c61c5922b10668` and does not map Caddy JSON. The earlier Homebridge trial remains the only host install, and its rollback preserved the pre-existing bytes and metadata.
- **Cross-repository impact:** Reviewed CRIF `main` at `eecebaace40c75449a76c94e540c263871103126` (workflow blob `a1382810571cd9df9ca607e20ba2e5e21201c213`; relationship blob `325f718a33d88e9e82b61606c9dab89a43f13c2b`) and HIS `main` at `a7ec9b2eda1da747489c0407bb5c9adf6f4190c7` (`AGENTS.md` blob `bbaead10d905be05e1a42342bee7ba300823cbdc`, `README.md` blob `32b5398cc4ce8c1187d4af407b7946f929edefde`, project-system blob `983e23a75daaa20d556c02afa41c800fcf64214e`). The HIC-to-HIA planned-source edge is now aligned across the two drafts; HIC-to-RS changes are represented as draft state only, with no change to live RC. HIA-to-HIS remains an automation-source reference without execution authority, so the draft does not change HIS's active supported behavior. APR directory entries and other public relationships are unaffected. No CRIF, APR, HIS, or other downstream repository was modified.
- **Outstanding:** The HIC source checkout and installed manifest require a separately reviewed exact-revision reconciliation before the new Caddy map can be installed. Persistent HIA staging mounts remain inactive. Resolve HIC PR #1's GitHub non-mergeable status before any future merge. No fleet deployment was attempted or authorized by this update.

## 2026-12-30 — Keep public Semaphore access password-only

- **Files changed:** `runbook/01-Rotom-Server-Inventory.md`, `runbook/02-Docker-Services.md`, `runbook/03-Network-and-Domains.md`, `runbook/07-Users-and-Permissions.md`, and this history.
- **Status:** Implemented and verified.
- **Changes:** At Jared's direction, disabled Semaphore TOTP and TOTP recovery in RC (`SEMAPHORE_TOTP_ENABLED=false` and `SEMAPHORE_TOTP_ALLOW_RECOVERY=false`) while retaining the public HTTPS route and required password authentication. RC commit `574dd0a29e0e25e9f63135028c1b8e2399c31c72` was pushed to canonical HIC `main`; only `ansible-semaphore-1` was recreated. The Homepage link and Caddy route were already in place.
- **Evidence:** Effective container environment reports both flags `false`; SQLite `user__totp` has zero rows; the container is running with zero restarts. Semaphore returned HTTP `200`, the Caddy HTTPS route returned `200` and HTTP redirected with `308`, and the Homepage services API returned `200` with the expected link. A fresh Check-Host probe after the container change returned HTTPS `200` from Germany, India, and Poland via `68.8.40.225` ([report](https://check-host.net/check-report/64f9f34fkb14)).
- **Cross-repository impact:** HIC's RC deployment state is reflected here. HIA's stage-only draft remains inactive and was not changed; no downstream repository was modified.
- **Outstanding:** None.

## 2026-12-30 — Publish Semaphore through the Caddy CLI route source

- **Files changed:** `internals/tooling/repository/test-rr-runbooks`, `runbook/01-Rotom-Server-Inventory.md`, `runbook/02-Docker-Services.md`, `runbook/03-Network-and-Domains.md`, `runbook/06-Maintenance-and-Automation.md`, and this history.
- **Status:** Implemented and verified. Administrator TOTP enrollment remains outstanding and requires the administrator's interactive authenticator setup.
- **Implemented:** Updated RC's `origin` to canonical repository `jaredwines/home-infrastructure-compose` (stable repository ID `1427692148`), renamed from `rotom-compose`; the tracked and installed guarded AI GitHub App bridge were already restricted to the canonical name and were verified. Published RC commit `a913709e938d21156cd0232d06f5b9fc8b8d1f16` with the complete CLI-owned Caddy JSON source and startup sync disabled. Deployed public `ansible.rotom.casa` to the loopback Semaphore listener and added the HTTPS link to the Homepage card. CaddyUI remains for human inspection; Codex route writes and live inspection use the Caddy CLI and sanitized loopback admin-API fields.
- **Verified:** The renamed remote fetched and accepted the reviewed push through the scoped AI App bridge; RC `main` and `origin/main` both resolve to `a913709e938d21156cd0232d06f5b9fc8b8d1f16`. The private helper passed `node --check`; the guarded wrapper test passed all six rejection cases and its installed copy matches the tracked source. Caddy Compose validation and Caddy CLI config validation passed. Caddy is healthy with zero restarts; the live admin API reports `ansible.rotom.casa` upstream `127.0.0.1:3005`. Local HTTPS returned `200`, HTTP returned `308`, and an independent Check-Host probe returned HTTPS `200` from nodes in Germany, India, and Poland via public address `68.8.40.225` ([report](https://check-host.net/check-report/64f8b514k71f)). The Homepage `/api/services` response returned `200` and contained the expected card title and href. The Semaphore SQLite `user__totp` table has zero enrollment rows. Caddy startup reports one non-fatal `caddyui` log-writer hostname lookup warning; Caddy and the route remained healthy. The external probe verified reachability and response status, not Semaphore authentication or task execution.
- **Cross-repository impact:** Reviewed CRIF workflow `a1382810571cd9df9ca607e20ba2e5e21201c213` and relationship record `325f718a33d88e9e82b61606c9dab89a43f13c2b`. HIC-to-RS deployment-state documentation was updated. APR and HIS already use HIC's canonical renamed URL. HIA PR #3 remains draft at `5590f848e28a1004b66863f995bd77f997f3624d`; its owning description already warns that current HIC Caddy configuration is absent from the 27-path draft layout and blocks full deployment until reconciliation. HIC PR #1 remains draft at `5fe06b4250e09b0c029953b570f99da1c3f8d29b`. Neither downstream repository nor either PR was changed.
- **Outstanding:** No independent user authenticator enrollment was possible. Do not share TOTP seeds, codes, or recovery codes; the administrator must enroll through Semaphore and keep recovery material private.

## 2026-12-30 — Integrate HIC source and verify the Ansible staging trial

- **Files changed:** `internals/tooling/rotom-compose/ai-rotom-rc-credential`, `internals/tooling/rotom-compose/test-ai-rotom-rc-credential`, `internals/tooling/repository/test-rr-runbooks`, `runbook/01-Rotom-Server-Inventory.md`, `runbook/02-Docker-Services.md`, `runbook/05-Backup-and-Restore.md`, `runbook/08-Rotom-Directory-Tree.txt`, and this history.
- **Status:** Implemented and verified for one mapped unit. Persistent Ansible service mounts and fleet rollout remain inactive; HIA PR #3 and HIC PR #1 remain open drafts.
- **Implemented:** Updated RC's canonical repository references from the renamed `rotom-compose` URL to `home-infrastructure-compose` (same GitHub repository ID `1427692148`) and restricted the existing credential bridge to that canonical repository name. The live RC origin is the canonical HTTPS URL; the root-owned installed bridge matches its tracked source by SHA-256. Provisioned the clean HIC source checkout at `/srv/rotom/hic-source` as `ansible:ansible 0700`, pinned to HIC PR #1 head `5fe06b4250e09b0c029953b570f99da1c3f8d29b`. Provisioned `/srv/rotom/appdata/platform/ansible/hic-stage` as `ansible:ansible 0700`. Installed the root-owned `hic-compose-deploy` helper and exact manifest; the helper uses the existing `ai` sudo policy, and no sudoers entry was added. Its private transaction store is `/srv/rotom/appdata/platform/ansible/hic-transactions`, `root:root 0700`, with no automatic cleanup.
- **Verified:** GitHub resolves the old and canonical RC names to HIC repository ID `1427692148`; both `main` refs were `a913709e938d21156cd0232d06f5b9fc8b8d1f16` at review. HIC PR #1 is open/draft at `5fe06b4250e09b0c029953b570f99da1c3f8d29b`, based on older `d8e711cd96ce7d4612e764c6f7df91c39c2776b1`; current HIC `main` is one commit ahead with a Caddy config change and GitHub reports the draft not mergeable. HIA PR #3 is open/draft at `5590f848e28a1004b66863f995bd77f997f3624d`, preserving earlier `73caa6e6a5aa69fb5e63f8cd85775f14026b8b11`; HIA `main` is one commit beyond its recorded base, updating `AGENTS.md` and `README.md`. The source checkout has canonical HTTPS origin and a clean worktree. A network-isolated run of the pinned community EE staged `smart-home/homebridge`; the host helper installed and Compose-validated it, then processed transaction `smart-home_homebridge-5fe06b4250e09b0c029953b570f99da1c3f8d29b-1dae6107179c491eb3f020c944786173`. Current HIC `main`, the HIC draft head, and live Homebridge all have the same file SHA-256 (`043aa310304fb5a1f6b92da426fc7f418704ad8a9b3a2c17b07ee1e9b511bade`). Owner/group `126:5003`, mode `0670`, and existing ACL were preserved. Compose validation passed before and after; Homebridge container ID, state, and restart count stayed unchanged. Because source and destination bytes matched, rollback found the original bytes and metadata already present. The helper's 14 isolated tests cover rollback when bytes differ; the RC credential-wrapper test rejected all six invalid-input cases.
- **Boundary:** Only the Homebridge path was trial-installed; the other 26 mappings were not applied. The live Ansible and Semaphore Compose definitions were not changed, no persistent HIC/stage mounts were activated, and no container lifecycle action ran. The current HIC migration PR must be reconciled with its newer Caddy main commit; do not merge the HIC or HIA drafts on the recorded old bases. The two PR descriptions now report the trial and current-base limitations.
- **Cross-repository impact:** Reviewed CRIF `main` at `eecebaace40c75449a76c94e540c263871103126`, workflow `a1382810571cd9df9ca607e20ba2e5e21201c213`, and relationship record `325f718a33d88e9e82b61606c9dab89a43f13c2b`. The existing RS-to-HIC operational-reference edge and HIC-to-HIA planned-source edge remain accurate for published `main`; HIA's deployment mapping is only in draft PR #3. No CRIF relationship, HIS, or other downstream repository was changed.
- **Outstanding:** The persistent CLI mounts proposed by HIC PR #1 are not active. HIC PR #1 is based on stale `d8e711c` and is not mergeable against current main; its Caddy source must be reconciled before any full-tree use. HIA PR #3 must be reconciled with the newer `AGENTS.md` and `README.md` on HIA main. Review/merge and activation through the Update RC workflow remain separate. The trial exercised one source-identical Compose file; it did not apply or validate all 27 destinations.

## 2026-12-30 — Clarify PVE Ansible key status in the service table

- **Files changed:** `runbook/02-Docker-Services.md` and this history.
- **Status:** Documentation only.
- **Changes:** Corrected the Ansible service-table summary to state that the Gateway, NAS, and PVE Ansible target keys use OpenSSH `restrict`, while PVE's host-wide SSH policy remains unchanged. This resolves stale table wording against the current PVE preflight text and the verified key-change record below it.
- **Evidence:** RS `main` at `fde9c8fc8734eb816802ff63753a04e7a52df252` records PVE's single Ansible authorized key with `restrict`, successful `sshd -t`, and the one-host check with six successful tasks and no changes or failures. HIA PR #4 subsequently updated HIA's instructions and README; it merged at `3b3c29ab256117fd32031008b025b4457fac620c` on 2026-12-30. No host, Compose, key, or service state changed for this documentation correction.
- **Outstanding:** None.

## 2026-12-30 — Restrict the PVE Ansible SSH key

- **Files changed:** `runbook/02-Docker-Services.md`, `runbook/07-Users-and-Permissions.md`, and this history.
- **Status:** Implemented and verified; Gateway/NAS persistence, key recovery, and Semaphore MFA enrollment remain unresolved.
- **Changes:** Added OpenSSH `restrict` to PVE's single Ansible authorized key while preserving its account, key, and server-wide SSH policy. A root-only rollback copy of the prior file is at `/root/rollback/2026-12-30-ansible-pve/authorized_keys.before`.
- **Verified:** PVE `sshd -t` passed. The existing one-host information playbook succeeded with six successful tasks, `changed=0`, `unreachable=0`, and `failed=0`; no Ansible temporary directories remained. The Ansible account remains locked, without sudo or supplementary groups. No Compose or container definition changed.
- **Cross-repository impact:** Reviewed CRIF workflow and relationships at `eecebaace40c75449a76c94e540c263871103126`. HIA local `AGENTS.md` at `e20993799fb0d9e9c4accc0bce777772325d3666` still says the PVE key policy remains unchanged. HIA was not modified; that downstream instruction needs a separately authorized update before future HIA work relies on it. No relationship record change is supported by this task.
- **Outstanding:** Semaphore TOTP enrollment was not verified or changed because it requires the administrator's interactive authenticator enrollment. No approved independent recovery destination for the three runtime keys was available; use reviewed targeted rekeying through the independent admin path if a key is lost. Gateway/NAS account persistence across updates remains unverified because no update or reboot was performed.

## 2026-12-30 — Switch the public support site source to HIS

- **Files changed:** `README.md`, `internals/publisher/README.md`, `runbook/00-Rotom-Change-Log.md`, `runbook/01-Rotom-Server-Inventory.md`, `runbook/06-Maintenance-and-Automation.md`, and this history.
- **Status:** Implemented and verified. The public support site now publishes from HIS `main`; RS remains the operating reference for Rotom, Gateway, NAS, and PVE until the migrated documentation is separately reviewed and accepted as operational authority.
- **Changes:** Switched the deployment clone and installed publisher to the HIS repository while retaining the previous RS deployment clone and site. Kept the existing service/timer names, loopback site listener, Caddy route, and previous RS page/raw compatibility paths. No Caddy or Compose configuration changed.
- **Verified:** HIS `main` at `95fbbe101addb8d39cf9064da3090a046582d6b3`; the publisher tests and isolated preview passed from that revision. The host `--validate-only` build passed before publishing. The installed publisher, builder, and systemd unit files match HIS sources. The site marker and clean deployment clone are both at the HIS revision. Local `127.0.0.1:8082` and public `https://support.rotom.casa/` returned HTTP 200. New HIS pages, previous RS page aliases, PVE Bootstrap aliases, `/AGENTS/`, and `/raw/AGENTS.md` returned HTTP 200. Old/new raw Docker and PVE recovery command paths were byte-identical. The enabled timer is active and a systemd one-shot completed successfully.
- **Rollback:** The pre-cutover RS clone remains at `/srv/rotom/appdata/platform/mkdocs-rr/repository.rs-before-his-20261230`. `/root/rollback/his-publisher-cutover-20261230` is root-only and retains byte-verified copies of the previous site, publisher, builder, and units. The HIS publisher's isolated test checks its rollback ordering. No live failure was injected and no rollback was needed.
- **Cross-repository impact:** Reviewed CRIF workflow `a1382810571cd9df9ca607e20ba2e5e21201c213` and relationship record `325f718a33d88e9e82b61606c9dab89a43f13c2b`. RS-to-HIS still represents RS operational authority; changing the public site build source does not change that relationship or the authority boundary. HIS PRs #9 and #10 supply the site publisher and current RS links. HIA, HIC, SS, and CRIF were not changed.
- **Outstanding:** Review and accept migrated HIS procedures separately before transferring operational authority. Keep RS and the rollback copies available while remaining RS tooling and recovery responsibilities are assessed.

## 2026-12-30 — Validate draft HIC staging syntax

- **Files changed:** `runbook/02-Docker-Services.md` and this history.
- **Status:** RS documentation only; HIA PR #3 and HIC PR #1 remain drafts.
- **Changes:** Refresh the two draft PR revisions and record the final syntax result. Correct a malformed source-tree code fence in HIC PR #1's README. An initial syntax check exposed malformed YAML in the HIA proposal; the draft playbook was corrected before the final check.
- **Verified:** HIC `main` remains `d8e711cd96ce7d4612e764c6f7df91c39c2776b1`; PR #1 remains open/draft at `d42f261232f4428edfceaa4472c61c5922b10668`. HIA `main` remains `92c6c1262f3748450f43f00fdb1d2ddfe0b55ced`; PR #3 remains open/draft at `73caa6e6a5aa69fb5e63f8cd85775f14026b8b11`. Four HIA manifest tests passed, its JSON manifest parsed, and `git diff --check` passed. The syntax check passed with the pinned community EE image using a network-isolated temporary container and read-only source bind; no playbook tasks ran.
- **Cross-repository impact:** Reviewed CRIF `main` at `eecebaace40c75449a76c94e540c263871103126`. HIC-to-RS, HIC-to-HIA, HIA-to-HIS, and RS-to-HIC relationships remain unchanged. No HIS or CRIF change was made. No active Compose file, mount, permission, container, Semaphore template, or service changed. Pre-existing local HIA and HIC review work was preserved; validation used temporary copies.
- **Outstanding:** The source checkout/ref, read-only HIC mount, staging mount and cleanup, host-side exact-path installer, metadata preservation, Compose validation, file-level rollback, and task/runtime checks remain unimplemented or unverified. Keep both PRs draft and do not sync HIC into `/srv/rotom/stacks`.

## 2026-12-30 — Propose a stage-only HIC bundle workflow

- **Files changed:** `runbook/02-Docker-Services.md` and this history.
- **Status:** RS documentation only; HIA PR #3 and HIC PR #1 remain drafts.
- **Changes:** Distinguish the existing `jared`-owned review checkout from the proposed, not-created read-only HIC source checkout. Record the HIA one-unit staging bundle design and a future manually invoked host-side installer boundary. HIA staging does not write live destinations, and no container lifecycle operation is part of the proposal.
- **Verified:** HIC public `main` remains `d8e711cd96ce7d4612e764c6f7df91c39c2776b1`; PR #1 remains open/draft at `f6d8a7f2bbfdb9ca98378d726ca60d8aadf5f062`. HIA public `main` is `92c6c1262f3748450f43f00fdb1d2ddfe0b55ced`; PR #3 is open/draft at `00d6ea7bce5443cd1350f92d82d4dd562705035c`. The exact 27-file manifest matches the HIC PR #1 source layout at `26f6937300d3aa3caa71c20715786bbc41fd3043`; all four manifest unit tests passed on the reviewed branch head and `git diff --check` passed. The proposed runtime source path `/home/ai/projects/home-infrastructure-compose` does not exist. The existing local HIA checkout and the HIC review checkout were left untouched.
- **Cross-repository impact:** Reviewed CRIF `main` at `eecebaace40c75449a76c94e540c263871103126`; the existing HIC-to-RS, HIC-to-HIA, HIA-to-HIS, and RS-to-HIC relationships remain accurate. No CRIF or HIS change was made. Neither HIA nor HIC draft was merged, and no host permissions, Compose files, mounts, containers, Semaphore templates, or services changed. The current Ansible information playbook hash remains `d772404fab9bf37ff0735cfcdd562ea6aabe903c81c89dbd1b8d23a375cb3e3a`.
- **Outstanding:** The HIC runtime source/ref and read-only mount, staging bind ownership and cleanup, host-side exact-path installer, metadata preservation, Compose validation, file-level rollback, and all implementation/runtime checks remain unimplemented or unverified. Keep both PRs draft; do not sync the HIC proposal into `/srv/rotom/stacks` or activate the HIA staging playbook.

## 2026-12-30 — Check HIC destination directory access

- **Files changed:** `runbook/02-Docker-Services.md` and this history.
- **Verified:** A read-only parent-directory permission check for all 27 proposed Rotom destination files found that `ansible` could write none and `jared` could write 2 parent directories, but not the other 25. Destination ownership is mixed; neither identity is a uniform direct writer for the full map.
- **Documentation only:** Record the exact destination access result. No permission, ownership, credential, HIC checkout, Compose file, or service changed.
- **Cross-repository impact:** The existing CRIF relationships and HIC PR #1 status remain unchanged; the PR is still open and draft. No HIC or HIA repository was modified.
- **Outstanding:** Choose and authorize a source-access and destination-writer design, then verify the exact mounts, ownership and mode handling, validation, and rollback before any cutover.

## 2026-12-29 — Verify HIC source and writer access boundaries

- **Files changed:** `runbook/02-Docker-Services.md` and this history.
- **Verified:** Read-only checks found the staged HIC candidate checkout under `/home/jared/home-infrastructure-compose`, owned by `jared` with mode `0700`, and no configured Git credential helper. The host `ansible` identity (UID `1100`) cannot traverse `/home/jared` or read the candidate README. `/srv/rotom/stacks` is `root:root` mode `0755`, and its Ansible Compose file is `root:root` mode `0644`; neither `ansible` nor `jared` can write those exact targets directly as that account. A metadata scan found mixed ownership below the tree root, so per-destination permissions remain to be reviewed. The current Ansible Compose definition does not mount the candidate checkout or the Docker socket. No authentication attempt or write was made.
- **Documentation only:** Record the independent source-access and deployment-writer blockers. Preserve the candidate checkout's staged work, existing live ownership, and the inactive status of HIC PR #1. No permissions, credentials, Compose files, or services changed.
- **Cross-repository impact:** Reviewed CRIF `main` at `eecebaace40c75449a76c94e540c263871103126`; HIC-to-RS, HIC-to-HIA, and RS-to-HIC remain the relevant relationships. HIC PR #1 remains open and draft. No HIC, HIA, or other downstream repository was modified.
- **Outstanding:** Select and authorize source authentication and a deployment writer, then review the precise source and destination mounts, ownership and mode handling, validation, and rollback. No cutover or service lifecycle action is authorized by the draft.

## 2026-12-29 — Record the proposed HIC source layout

- **Files changed:** `runbook/02-Docker-Services.md` and this history.
- **Documentation only:** Correct the stale statement that HIC was empty. HIC is public repository ID `1427692148`, with `main` at `d8e711cd96ce7d4612e764c6f7df91c39c2776b1`. Record draft PR #1's proposed separate `hosts/rotom/` source and mapping to the existing `/srv/rotom/stacks/` destinations. The proposal is inactive; current paths and the existing Update RC procedure remain in force.
- **Verified:** GitHub reports PR #1 open and draft at head `26f6937300d3aa3caa71c20715786bbc41fd3043`, based on HIC `main`. Its README and AGENTS.md identify `/home/jared/home-infrastructure-compose` as a separate candidate checkout and require RS review before use. The PR reports 27 unchanged renames; the prior local preflight recorded byte-for-byte parity for the five Rotom domain trees. No live Compose file or service changed. Runtime Compose validation was not run against the candidate paths because they are not deployed paths.
- **Cross-repository impact:** Reviewed CRIF `main` at `eecebaace40c75449a76c94e540c263871103126`; its current relationship record covers HIC-to-RS, HIC-to-HIA, and RS-to-HIC. HIA's Compose deployment remains fail-closed, with no documented HIA writer to the live Rotom tree. No HIC, HIA, or other downstream repository was modified.
- **Outstanding:** The HIC PR remains draft. Before cutover, the source checkout and authentication, authorized writer, path mapping, ownership and mode handling, validation, rollback, and adoption of the HIC source contract remain to be reviewed. No live sync or container lifecycle action is authorized by this proposal.

## 2026-12-29 — Refresh HIA source and HIC status

- **Files changed:** `runbook/02-Docker-Services.md` and this history.
- **Documentation only:** Updated current HIA revision references to commit `1c17651312b28257a2d407f8357585f5cf689f29`. The intervening HIA changes document its planned structure and identify Home Infrastructure Compose (HIC) as the intended source for the fail-closed deployment scaffold; they do not change the active information playbook. Recorded that the public HIC repository currently has no commits or content, so no HIA Compose deployment integration is active.
- **Verified:** `rs check` passed against the remote before this documentation change. HIA `main` and its local checkout match commit `1c17651312b28257a2d407f8357585f5cf689f29`; the existing information playbook SHA-256 remains `d772404fab9bf37ff0735cfcdd562ea6aabe903c81c89dbd1b8d23a375cb3e3a`. GitHub identifies HIC as public repository `1514984455` with no commits and size zero. HIS `main` now routes Ansible automation through HIA while preserving RS operational authority; CRIF records the verified HIA-to-HIS relationship. No RC or live-system change was made.
- **Cross-repository impact:** HIA's read-only playbook mount and the existing Semaphore template paths remain unchanged. No Semaphore task was started; post-update task behavior remains unverified. No HIC deployment content or integration exists.
- **Outstanding:** HIA Compose deployment, recovery automation, and the empty HIC source remain unimplemented. Do not use the fail-closed HIA entry points as active procedures.

## 2026-12-29 — Publish the expanded HIA health report

- **Files changed:** `runbook/02-Docker-Services.md` and this history.
- **Implemented:** Published HIA commit `5491702dbbc3b26299d41cb8f864487e3fea5c0c` with the read-only uptime and root-filesystem report and matching HIA documentation. The local HIA checkout fast-forwarded to the published commit. The existing Semaphore templates use the updated public playbook; no Semaphore task was started.
- **Verified:** HIA `main`, its local checkout, and the published commit match. The playbook SHA-256 remains `d772404fab9bf37ff0735cfcdd562ea6aabe903c81c89dbd1b8d23a375cb3e3a`; syntax validation and the PVE, Gateway, and NAS CLI runs passed with six successful tasks, zero changes, no unreachable or failed hosts, and zero leftover target-side temporary directories. Semaphore runtime behavior after publication is unverified.
- **Cross-repository impact:** Reviewed CRIF workflow `ebf14f8b93177b7819b6df5851d2333f93571112` for public HIA repository ID `1514984107`, baseline `d95dac915ad66c8f700204e8dd4dc612f40566c2`. The RC playbook bind path remains compatible. Semaphore's existing templates consume HIA `main`, so the expanded report is available for manual starts; no task was launched and no Caddy route or other downstream repository changed.

## 2026-12-29 — Extend the one-host Ansible health check

- **Files changed:** `runbook/02-Docker-Services.md` and this history.
- **Implemented:** Extended the existing HIA one-host information playbook with unprivileged uptime and root-filesystem capacity reads. The current RC mount already targets the same playbook path, so RC required no change. HIA's README and instructions are updated in the local checkout.
- **Verified:** The playbook passed `ansible-playbook --syntax-check`, then ran PVE, Gateway, and NAS in that order. Each run reported six successful tasks, `changed=0`, `unreachable=0`, and `failed=0`; strict SSH checks found zero target-side Ansible temporary directories after each run. The exact local playbook SHA-256 is `d772404fab9bf37ff0735cfcdd562ea6aabe903c81c89dbd1b8d23a375cb3e3a`. The HIA files are staged locally but uncommitted because no Git author identity is configured. Published HIA `main` and Semaphore remain on the previous playbook until publication; no new Semaphore behavior was activated.
- **Cross-repository impact:** Reviewed CRIF workflow `ebf14f8b93177b7819b6df5851d2333f93571112` for public HIA repository ID `1514984107`, baseline `d95dac915ad66c8f700204e8dd4dc612f40566c2`. The existing RC bind remains compatible; RS records the verified local CLI state; Semaphore still consumes published HIA `main`. No RC, HIA remote, Caddy, or other downstream repository was modified.

## 2026-12-29 — Select the Caddy CLI route workflow

- **Files changed:** Runbooks 01, 02, 03, 07, the runbook structural checks, and this history.
- **Documentation only:** Record Jared's selected workflow: Caddy CLI is the sole route writer, while CaddyUI's live `Caddy Config` page is used for read-only inspection. Preserve the old route anchor for existing links, distinguish live configuration from CaddyUI's DB-managed Proxy Hosts rows, and keep public-by-default exposure policy in force. The workflow is selected but not active until a complete RC-owned source is reconciled and CaddyUI startup database sync is disabled. No route or RC change was made.
- **Verified:** On 2026-12-29, live `/srv/rotom/stacks/platform/caddy/compose.yaml` inspection confirmed Caddy uses `caddy run --resume` when `/config/caddy/autosave.json` is present, and CaddyUI has `CADDYUI_SYNC_ON_START=1`. A read-only container check confirmed both the autosave JSON and bootstrap Caddyfile exist. The CaddyUI v2.71.0 image is deployed; upstream CaddyUI documentation inspected on 2026-12-29 distinguishes its read-only live Caddy Config view from the database-backed Proxy Hosts state. CaddyUI administrator login, current DB-to-live-config parity, and the complete CLI configuration source remain unverified; the `ansible.rotom.casa` route remains pending.
- **Cross-repository impact:** Reviewed the current CRIF workflow and relationship record at `ebf14f8b93177b7819b6df5851d2333f93571112`. RS-to-RC is a documented operational relationship; this documentation-only update does not change RC. The later RC source-of-truth transition requires its own scoped review and RS/RC procedure. No downstream repository was modified.

## 2026-12-29 — Deploy and document Semaphore Ansible UI

- **Files changed:** Runbooks 01, 02, 03, 05, 06, 07, the runbook structural checks, and this history.
- **Implemented:** Added a pinned native Semaphore UI service to the existing Ansible Compose definition in RC commit `d8e711c`; retained the CLI containers. The UI runs as the local non-root `ansible` identity, persists its SQLite database under Platform appdata, and keeps protected app configuration under Platform secrets. It binds only to `127.0.0.1:3005`, has no Docker socket, and mounts the existing target SSH keys and trust configuration read-only. HIA documentation was merged through PR 1 at commit `d95dac915ad66c8f700204e8dd4dc612f40566c2`.
- **Execution scope:** One HIA project with three manual Gateway, NAS, and PVE templates for the existing system-information playbook. Each uses the production inventory and a fixed non-overridable CLI `--limit`; branch, inventory, limit, and extra-argument prompts, schedules, automatic runs, webhooks, and other applications are not configured. The templates use HIA's public `main` branch. A Semaphore administrator can still edit templates and execute arbitrary code available to the service; limit admin access and review HIA changes before running tasks.
- **Verified:** Semaphore v2.20.26 with bundled Ansible Core 2.20.12 is running with zero restarts and the loopback-only publication. Its administrator login was verified using the app-specific Infisical entry `ROTOM_SEMAPHORE_ADMIN_CREDENTIALS`, sourced from the approved Primary tier. TOTP is enabled in server configuration; administrator enrollment is unverified. Corrected task IDs 2, 3, and 4 (PVE, Gateway, NAS) each completed with three successful tasks, `changed=0`, `unreachable=0`, and `failed=0`; no target-side Ansible temporary directories remained. Task ID 1 records the first template failure: Semaphore did not forward native `task_params.limit`, so the templates now pass a fixed `--limit` argument.
- **Access and recovery limits:** The Homepage Platform card has one Docker-status indicator, no link, and identifies the UI as local-only. No `ansible.rotom.casa` route was added because the required CaddyUI administrator login could not be verified. The existing Restic `/srv` source includes the appdata and protected config paths, but the worker does not stage Semaphore's SQLite database; coherent SQLite recovery and an isolated app restore remain unverified. No backup worker, schedule, or job was changed.
- **Cross-repository impact:** Reviewed CRIF at `ebf14f8b93177b7819b6df5851d2333f93571112`. RC, HIA, and RS are the affected repositories; the existing CRIF relationships cover RS and RC, while no HIA edge is registered. HIA and RC changes were published within their explicit task scope; CRIF and other downstream repositories were not modified.

## 2026-12-29 — Add Gateway and NAS Ansible information checks

- **Files changed:** Runbooks 01, 02, 06, 07, 08, this history, and the runbook structural checks.
- **Implemented:** Added locked, no-sudo `ansible` accounts on Gateway and NAS, distinct target keys, strict host trust, and one-host CLI profiles in RC commit `a44a351`. NAS's local SSH user allowlist includes `ansible`; its separate root and `unifi-drive-ssh` access, restricted rsync command, exports, ACLs, and storage ownership were left intact. HIA's initial CLI-only structure and information playbook are published at `jaredwines/home-infrastructure-automation` commit `276f8d56d9d9862ef6fa2fe87ae24706eb958773`. The existing no-sudo PVE profile remains and the web interface is deferred.
- **Verified:** Gateway and NAS strict key-only connections returned the intended account and host. The three one-host information checks each reported three successful tasks, `changed=0`, `unreachable=0`, and `failed=0`; no temporary module entries remained. Compose validation passed. NAS `sshd -t` passed and SSH was reloaded after the allowlist change. The Gateway/NAS keys use OpenSSH `restrict`; disabling Ansible TTY requests resolved the resulting PTY allocation failure. The PVE key policy remains unchanged. Account persistence across NAS reboot or appliance update, a full scan for pre-existing NAS UID 1100 ownership, and independent runtime-key backup and restore remain unverified.
- **Documentation only:** Expanded the canonical one-host procedure and task route to Gateway, NAS, and PVE, recorded account and key boundaries, and clarified that Homepage reports only the retained offline container. No web UI, scheduled job, firewall rule, or additional downstream repository change was made.
- **Cross-repository impact:** Reviewed CRIF at `ebf14f8b93177b7819b6df5851d2333f93571112` against RS baseline `3ed455c59b833e680a50f381d9a7fba43acad770`. RC commit `a44a351` contains the reviewed non-secret service configuration; HIA commit `276f8d56d9d9862ef6fa2fe87ae24706eb958773` contains its public CLI inputs. No downstream repository was modified as part of this RS update.

## 2026-12-29 — Record the PVE Ansible information check

- **Files changed:** Runbooks 01, 02, 06, 07, 08, this history, and runbook structural checks.
- **Implemented:** Added the PVE `ansible` identity with a locked password and no sudo, a dedicated key and strict host trust, and an on-demand service in RC commits `bede3af` and `ecf1bc8`. The owner chose Docker's standard bridge, whose outbound connectivity is not limited to PVE. The previously documented offline-only scope is superseded for the separate PVE service; the retained offline container remains.
- **Verified:** Key-only SSH returned `ansible` and `pve`; the one-host, non-become information playbook reported three successful tasks, zero changes and no failures. PVE account, groups, lock state and no-sudo result were checked, as were Compose validation, the clean RC checkout and retained offline container. Temporary module entries were absent after the run. HIA remains an uncommitted local draft; new-key backup recovery and Gateway/NAS automation remain unverified.
- **Documentation only:** Added the PVE procedure, account and secret-boundary references, task routing and tests; clarified that the Homepage card tracks only the retained offline check. Existing AI administration and independent recovery paths remain separate.
- **Cross-repository impact:** Reviewed CRIF at `ebf14f8b93177b7819b6df5851d2333f93571112` against RS baseline `ddf12af3efebed20f0129662c021cd0bf910c9c0`. RC supplies the verified service configuration; the HIA playbook remains local and uncommitted, so its durable publication and recovery are unverified. No downstream repository was modified as part of this RS update.

## 2026-12-29 — Record the offline Ansible CLI on Rotom

- **Files changed:** Runbooks 01, 02, 06, 07, 08, this history, and the runbook structural checks.
- **Implemented:** Added a locked, non-login Rotom `ansible` account, the pinned offline one-off Compose definition in RC commit `312ae7d`, and a Platform Homepage card. No remote accounts, credentials, remote connectivity, or Ansible web UI were configured.
- **Verified:** Compose validation and the credential-free one-off returned Ansible Core 2.22.1 and exit code 0. Docker inspection showed user `1100:1100`, network `none`, and read-only root; NSS, group and password-status checks confirmed the local identity. The Homepage API and rendered card showed the container as exited. The state is an offline home/test starting point, not a completed remote automation deployment.
- **Documentation only:** Updated service and identity contracts, the Compose count and topology, the read-only inspection route, Homepage evidence, and revalidation coverage. Further remote provisioning and a repeat-run lifecycle need separate review.
- **Cross-repository impact:** Rotom Compose contains the reviewed non-secret definition; RS records the resulting state. HIA and remote hosts were not modified. Existing recovery and other application interfaces remain unchanged.

## 2026-12-27 — Assign backup execution to an authorized operator

- **Files changed:** Runbooks 01, 05, 06 and this history, and the total-loss recovery guide.
- **Documentation only:** Supersedes the Jared-only executor wording for backup work. Manual backup, repository, reconstruction, and schedule actions require a human authorized for the specific action. Preserve the AI restrictions, surviving schedules, Phase 18–20 gates, and the limited replacement-bootstrap path that requires service verification and a separate `ENABLE-SCHEDULES` confirmation.
- **Cross-repository impact:** Reviewed CRIF at `ebf14f8b93177b7819b6df5851d2333f93571112` against RS baseline `45c89f658d854758eccad36178d4876c5f940a95`. The executor policy is documented in RS. Deployment and recovery interfaces remain compatible.

## 2026-12-27 — Audit PVE operator labels across Rotom Support

- **Files changed:** Runbooks 00 and 05 and this history.
- **Documentation only:** Label the bootstrap's local rollback-directory creation at `REBUILD` **PVE — authorized operator**. Clarify when the generic label and **PVE — Jared executes** apply. The backup and schedule approval rules, named access restrictions, and earlier history are preserved.
- **Cross-repository impact:** Reviewed CRIF at `ebf14f8b93177b7819b6df5851d2333f93571112` against RS baseline `b51a0484fd71bae8c4641dac8907112c44e782ef`. The label audit preserves operational interfaces and approval rules. No downstream repository needs changes.

## 2026-12-27 — Use the authorized-operator label in total-loss recovery

- **Files changed:** `guide/PVE-and-Rotom-Total-Loss-Recovery.md` and this history.
- **Documentation only:** Use **PVE — authorized operator** for PVE commands and phase controls in the total-loss guide. The AI coordination prompt hands those steps to an authorized human. Keep the Jared-only backup actions, the limited replacement-bootstrap exception, and the Phase 18–20 approval gates.
- **Cross-repository impact:** Reviewed CRIF at `ebf14f8b93177b7819b6df5851d2333f93571112` against RS baseline `c04a8b7fd9c8c8cc9d8c6bc8450269ba8430163e`. The documentation change preserves recovery interfaces and approval rules. No downstream repository needs changes.

## 2026-12-27 — Label PVE recovery commands by operator role

- **Files changed:** The Online and USB PVE recovery guide and checklist, runbooks 00 and 07, the guide and numbered-runbook checks, and this history.
- **Documentation only:** Use **PVE — authorized operator** for the recovery console steps and fresh-install SSH procedure. The label applies to a human authorized for the action. Follow the existing Backup Preservation Rule for the schedule confirmation.
- **Cross-repository impact:** Reviewed CRIF at `ebf14f8b93177b7819b6df5851d2333f93571112` against RS baseline `5b077a4eede06b9891c73bc7832d24d18924e6dd`. Recovery paths and operational contracts remain compatible. No downstream repository needs changes.

## 2026-12-27 — Shorten the PVE recovery quick-start

- **Files changed:** `guide/PVE-Recovery-Online-and-USB-Methods.md` and this history.
- **Documentation only:** Keep the next action and main launch commands visible in the quick-start and link to the full console checks. Place the Rotom-to-PVE SSH test command with the detailed schedule checkpoint.
- **Cross-repository impact:** Reviewed CRIF at `ebf14f8b93177b7819b6df5851d2333f93571112` against RS baseline `e674fd6f2e8b42e8302f846e63923de0e12d7c54`. Existing paths, prompts, and recovery contracts remain compatible. No downstream repository needs changes.

## 2026-12-27 — Clarify the login for fresh PVE SSH setup

- **Files changed:** `guide/PVE-Recovery-Online-and-USB-Methods.md`, `internals/tooling/pve-recovery/START-HERE.txt`, runbook 07, and this history.
- **Documentation only:** Specify that Jared signs in locally as `root` at the physical console with the installer password before enabling SSH. The bootstrap creates or verifies the named accounts later, at `REBUILD`.
- **Cross-repository impact:** Reviewed CRIF at `ebf14f8b93177b7819b6df5851d2333f93571112` against RS baseline `422a78e5182741efb63e52f2dc31bac4249e12c7`. The clarification leaves external paths and behavior compatible. No downstream repository needs changes.

## 2026-12-27 — Put commands beside the PVE quick-start steps

- **Files changed:** `guide/PVE-Recovery-Online-and-USB-Methods.md` and this history.
- **Documentation only:** Show the shell commands and interactive confirmations where they are used. Link the Online Recovery launch to the saved checksum-pinned command and preserve the detailed procedures, separate confirmations, and existing recovery safeguards.
- **Cross-repository impact:** Reviewed CRIF at `ebf14f8b93177b7819b6df5851d2333f93571112` against RS baseline `696b59565c305f5ecfbe466a4dcbf0b927cc24e8`. No repository paths, recovery inputs, or operational contracts require downstream changes.

## 2026-12-27 — Match the offline recovery checklist to the PVE console guide

- **Files changed:** `internals/tooling/pve-recovery/START-HERE.txt`, `internals/tooling/repository/test-guides`, and this history.
- **Documentation only:** Put the action, verification, and stop conditions together at each checklist step, in console order. Add the fresh-install SSH preflight and enablement before either launch route. Keep independent SSH testing after `REBUILD` and keep guest startup and schedule activation separate. Saved copies and physical recovery media need a separate refresh.
- **Cross-repository impact:** Reviewed CRIF at `ebf14f8b93177b7819b6df5851d2333f93571112` against RS baseline `0326617fcb0b11df4f82cab7c02feb84e46dd2fb`. The checklist and bundle paths, online pins, prompts, and operational contracts remain compatible. No downstream repository needs changes.

## 2026-12-27 — Put PVE console recovery checks beside each action

- **Files changed:** `guide/PVE-Recovery-Online-and-USB-Methods.md`, runbooks 01 and 07, this history, and the guide and numbered-runbook checks.
- **Documentation only:** Organize the recovery console walkthrough in prompt order and place verification and stop conditions at each checkpoint. Add the fresh-install SSH service procedure with the existing authentication and host-trust safeguards. The replacement-hardware rehearsal remains outstanding.
- **Cross-repository impact:** Reviewed CRIF at `ebf14f8b93177b7819b6df5851d2333f93571112` against RS baseline `9fcf64c8433f0d6773d9765c97036b39add63452`. The guide paths, prompts, and deployment contracts remain compatible. No downstream repository needs changes.

## 2026-12-27 — Make the guide landing page and walkthroughs task-based

- **Files changed:** The four Markdown files in `guide/`, `runbook/01-Rotom-Server-Inventory.md`, this history, and `internals/tooling/repository/test-guides`.
- **Documentation only:** Route readers by task and open each guide with numbered steps that link to the detailed procedures. Preserve the existing heading links, recovery safeguards, and numbered runbook authority.
- **Verified:** Walked the Compose, online, offline USB, and manual recovery routes in the documentation. The runbook, link, guide, and publisher checks passed, and the isolated site preview confirmed the task links and compatibility anchors.
- **Cross-repository impact:** Reviewed CRIF at `ebf14f8b93177b7819b6df5851d2333f93571112` against RS baseline `b18b04b7c91ad8589410ce8d53ab5cef5ced85d6`. The guide paths and operational contracts remain compatible. No downstream repository needs changes.

## 2026-12-27 — Simplify replacement PVE recovery

- **Files changed:** Both recovery guides, this history and runbooks 05–07, the guide checker, and the PVE recovery checklist, README, online pins, bootstrap and host helper, bundle builders, Zsh helper, and affected synthetic tests under `internals/tooling/pve-recovery/`.
- **Status:** Implemented in the RS recovery source. No live PVE or backup configuration changes.
- **Changes:** Use one Online and USB operator checklist. Start Rotom after the isolation gate, then require service and SSH verification and a separate confirmation for PVE backup and maintenance schedules. Make the pinned administrator Zsh setup optional after service verification.
- **Verified:** The synthetic PVE recovery suite, RS and guide checks, and isolated site preview passed. The downloaded recovery archive and launcher match the reviewed source and saved pins at `245579d7809d539c76671860dc7c05d64a528f2a` and `e85e8d36faa9104a804662b59e70c0065c2cc280`.
- **Cross-repository impact:** Reviewed CRIF at `ebf14f8b93177b7819b6df5851d2333f93571112` against RS baseline `1ac5d534d7c8a301e1ae9d5ce3fa88937574aa65`. No downstream repository needs changes.
- **Outstanding:** Refresh saved copies of the online command and checklist. The physical USB and a full run on replacement hardware remain unverified. See the [PVE Recovery guide](../guide/PVE-Recovery-Online-and-USB-Methods.md#start-here) and [backup preservation rule](05-Backup-and-Restore.md#backup-preservation-rule).

## 2026-12-27 — Add NAS AI and root Bash terminal titles

- **Files changed:** `runbook/07-Users-and-Permissions.md` and this history.
- **Status:** **Implemented** on NAS.
- **Changes:** Added interactive `xterm`/`rxvt` Bash title handling for NAS `ai` and `root`, matching the existing account title behavior for `jared` and `fran`. NAS `ai` now has `.profile` and `.bashrc`; the existing root `.bashrc` was backed up with metadata preserved before the title block was appended. No account shell, SSH policy, package, or firmware setting changed.
- **Verified:** Strict `ai-gateway` and `ai-nas` sessions with sudo inspected all four accounts on both hosts. Fresh interactive Bash startup checks with `TERM=xterm-256color` found title-setting code for `root`, `jared`, `fran`, and `ai` on both. NAS target file ownership and modes were verified. The root backup matched the pre-change `.bashrc` SHA-256. The NAS root/home layer is ext4-backed overlay storage; no reboot or firmware update was performed, so firmware-update persistence remains unverified. NAS `/etc/version` was absent, so the current firmware version could not be established.
- **Cross-repository impact:** Reviewed CRIF workflow and relationships at `ebf14f8b93177b7819b6df5851d2333f93571112` against the RS baseline `6da45ccd1be823034522ac51729c1118295eca60`. This changes only appliance Bash startup behavior and its RS record; no downstream consumer interface or deployment/routing contract changed. No other repository was modified.
- **Outstanding:** Recheck appliance-local shell settings after a NAS reboot or firmware update. The visible Windows Terminal tab label may still be overridden by client settings.

## 2026-12-27 — Add terminal titles to PVE recovery

- **Files changed:** `guide/PVE-Recovery-Online-and-USB-Methods.md`, `internals/tooling/pve-recovery/ONLINE-COMMAND.txt`, `internals/tooling/pve-recovery/README.md`, `internals/tooling/pve-recovery/START-HERE.txt`, `internals/tooling/pve-recovery/online-recovery-launcher.sh`, `internals/tooling/pve-recovery/setup-zsh.py`, `internals/tooling/pve-recovery/tests/README.md`, `internals/tooling/pve-recovery/tests/test-zsh-setup.py`, `runbook/07-Users-and-Permissions.md`, and this history.
- **Status:** The shared Online and USB recovery source configures the title hook for all four PVE administrator accounts. The saved Online Recovery command and launcher source pin target the published title-enabled profile. No live PVE account or recovery media was changed by this RS update.
- **Changes:** The generated `.zshrc` for PVE `root`, `jared`, `fran`, and `ai` registers the `username@short-host` terminal title hook on `precmd`. Interactive startup verification checks that the hook is registered. Existing profile and managed-tree preservation checks and the PVE service-account boundary remain intact. Updated recovery guidance and the current shell reference. The launcher pins source commit `fc3834566aba15bae043d2b6683699cd8a7fdd3f`; `ONLINE-COMMAND.txt` pins launcher commit `6da45ccd1be823034522ac51729c1118295eca60` and its exact file checksum.
- **Verified:** The published source archive at `fc3834566aba15bae043d2b6683699cd8a7fdd3f` downloaded over HTTPS and passed `verify-source-release.py`; SHA-256 `b04c246b13bd6226b2728dab3ff08a5c42865c3fc9fee22d5ed1153458757682`. The published launcher matched the local source byte for byte; SHA-256 `2299f0103cf14c2f0363f32f1e5d4c075d465e693fe81e16860758ad13227359`. After the final command pin update, the complete PVE Recovery synthetic suite, `test-rr-runbooks`, `test-rs-docs`, `rs lint`, `test-guides`, and `git diff --check` passed. `test-zsh-setup.py` covers all four accounts, retry behavior, custom-profile preservation, tree integrity and permission checks, and unsafe archive links. The Zsh hook registration expression passed an isolated Zsh check. On 2026-12-27, all eight Rotom and PVE administrator `.zshrc` files were inspected and passed `zsh -n`; owners and modes remained unchanged. A fresh replacement-PVE recovery was not run.
- **Cross-repository impact:** CRIF review found no material downstream consumer change. Rotom Compose's deployment-only README has no PVE Recovery consumer contract, and this does not change RS purpose or entry-point routing. No downstream repository was modified.
- **Outstanding:** Rotom has no recovery USB attached; rebuild and verify its credential-bearing bundle separately. A full fresh-hardware recovery rehearsal remains outstanding.

## 2026-12-27 — Add Zsh and Oh My Zsh to PVE recovery

- **Files changed:** `guide/PVE-Recovery-Online-and-USB-Methods.md`, `internals/tooling/pve-recovery/ONLINE-COMMAND.txt`, `internals/tooling/pve-recovery/README.md`, `internals/tooling/pve-recovery/START-HERE.txt`, `internals/tooling/pve-recovery/assemble-recovery-bundle.py`, `internals/tooling/pve-recovery/bootstrap.sh`, `internals/tooling/pve-recovery/build-usb-bundle.py`, `internals/tooling/pve-recovery/online-recovery-launcher.sh`, `internals/tooling/pve-recovery/prepare-online-bundle.py`, `internals/tooling/pve-recovery/recovery-assets.py`, `internals/tooling/pve-recovery/setup-zsh.py`, `internals/tooling/pve-recovery/verify-source-release.py`, `internals/tooling/pve-recovery/tests/README.md`, `internals/tooling/pve-recovery/tests/test-bootstrap.py`, `internals/tooling/pve-recovery/tests/test-online-bundle.py`, `internals/tooling/pve-recovery/tests/test-recovery-bundle.py`, `internals/tooling/pve-recovery/tests/test-zsh-setup.py`, `runbook/01-Rotom-Server-Inventory.md`, `runbook/07-Users-and-Permissions.md`, and this history.
- **Status:** **Implemented** in the shared bootstrap, both bundle builders, and the pinned Online Recovery command. No live PVE account or shell was changed.
- **Changes:** Added checksum-pinned Debian Zsh packages and an official Oh My Zsh source snapshot to both recovery bundle paths. The bootstrap verifies the assets, installs Zsh, configures `root`, `jared`, `fran`, and `ai` with the `robbyrussell` theme, `git` plugin, disabled automatic updates, and `/usr/bin/zsh`, and stops on custom profiles or managed trees that differ from the pinned setup. PVE service accounts are outside this change. The launcher pins the source archive; `ONLINE-COMMAND.txt` pins the launcher revision and exact file checksum. Updated recovery operator guidance, the runbook procedure and task routing, and synthetic coverage.
- **Verified:** All PVE recovery tests passed, including setup for all four administrator accounts, repeat execution, preservation of custom profiles, tree integrity and permission checks, and unsafe archive-link rejection. The actual pinned package and source assets passed the setup helper's asset check. The GitHub source archive and launcher for their published commits were downloaded over HTTPS and their SHA-256 values were independently calculated. `test-online-command.py` confirms the saved command matches the renderer. `bash -n`, Python compilation, RS runbook/document/lint checks, guide checks, publisher tests, isolated site preview with assertions for the affected route and recovery guide, and `git diff --check` passed. A fresh replacement PVE run with this new setup was not performed.
- **Cross-repository impact:** Reviewed the authorized CRIF workflow and repository relationships. This changes RS recovery behavior and its RS documentation only; no downstream consumer interface or deployment contract changed, so no other repository was modified.
- **Outstanding:** The formatted recovery USB is not attached to Rotom; rebuild and verify the credential-bearing bundle and offline instructions before relying on that media. A full fresh-hardware rehearsal remains outstanding.

## 2026-12-27 — Add PVE local rollback bundles to Restic staging

- **Files changed:** `internals/tooling/pve-recovery/pve-restic-backup.sh`, `internals/tooling/pve-recovery/tests/test-restic-worker.py`, `internals/tooling/pve-recovery/tests/README.md`, `internals/tooling/pve-recovery/README.md`, `runbook/05-Backup-and-Restore.md`, and this history.
- **Status:** **Implemented** on PVE under Jared's one-time exception; first scheduled production snapshot remains pending.
- **Changes:** Added a tracked worker source that validates PVE's `/home/ai/rollback/` as an `ai`-owned, mode-`0700` directory tree containing only `ai`-owned mode-`0700` directories and regular mode-`0600` files. The worker stages the tree with metadata preserved at `/var/backups/pve-restic-recovery/files/home/ai/rollback/`. Updated the PVE backup and recovery documentation to explain the scope and safe isolated restore procedure. USB/Online Recovery bootstrap behavior remains unchanged.
- **Rollback:** Preserved the pre-change `/usr/local/sbin/pve-restic-backup` at `/home/ai/rollback/2026-12-27-pve-restic-rollback-scope/before/usr/local/sbin/pve-restic-backup` with `ai:ai` mode `0600`. The bundle manifest records original `root:root 0700` metadata and SHA-256 `a31c78219dbbcf551b734d98a563554dc5afc3ee6aceacfb315201bab6269dcf`; its `SHA256SUMS` passed after creation.
- **Evidence:** Strict key-only `ai-pve` SSH returned `ai`/`pve`, and passwordless `sudo -n` succeeded in that session. The installed worker is `root:root 0700`, its SHA-256 `056314e1177382cdbdc47b8ea3815d843da9f02f2ec4d898f0419aced74c0634` matches the tracked source, and `bash -n` passed. The live rollback tree passed the worker's validation; an isolated staged copy preserved its contents and metadata. `test-restic-worker.py` passed synthetic validation, copy staging, refusal cases, and Restic backup/restore. The complete PVE recovery suite, `test-rr-runbooks`, `test-rs-docs`, `rs lint`, and `git diff --check` passed; publisher tests and an isolated preview with assertions for the PVE Restic page passed. At live verification, the service was inactive, the timer active, and next elapsed time was 2026-12-28 04:00 PST. No production backup or retention command was run, and the repository, snapshots, credentials, schedule, and retention were not changed. Verify the first scheduled snapshot before relying on the added path.
- **Cross-repository impact:** The existing HIS and CRIF review found no downstream consumer-interface or configuration contract to update for this local PVE backup scope. No other repository or client was modified.
- **Outstanding:** The first scheduled PVE Restic run and an isolated restore of this new tree remain unverified. The formatted recovery USB remains deferred and is not part of this task.

**Terminology note (2026-12-24):** Earlier product-name references are generalized as “AI assistant.” Former account, alias, key-file, and project/path identifier segments are shown as `former-ai`. These are editorial placeholders, not current account names or paths. Dates, outcomes, and evidence provenance remain; exact historical identifiers are intentionally omitted.

## 2026-12-27 — Verify PVE Restic scope for local rollback root

- **Files changed:** `runbook/05-Backup-and-Restore.md` and this history.
- **Status:** **Verified** by read-only inspection.
- **Changes:** Recorded that the current PVE Restic worker backs up only `/var/backups/pve-restic-recovery`, and that the current staging tree does not contain `/home/ai/rollback/`. The local rollback root is not covered by the current PVE Restic job. Historical Restic snapshots were not inspected. No backup command or job was run or changed.
- **Evidence:** A strict, key-only direct `ai-pve` login returned `ai`/`pve`. Read-only `sudo -n` inspection of `/usr/local/sbin/pve-restic-backup` showed `restic backup "$STAGE"`; the worker defines that stage as `/var/backups/pve-restic-recovery`. A read-only existence check found no staged `files/home/ai/rollback` path.
- **Cross-repository impact:** No consumer interface or configuration contract changed; no downstream repository update is required.
- **Outstanding:** The 128GB recovery USB remains deferred and unprepared; do not rely on it until it is rebuilt and verified. Any change to PVE backup scope remains a separate **PVE — Jared executes** decision and operation.

## 2026-12-27 — Add PVE rollback-root recovery support

- **Files changed:** `runbook/05-Backup-and-Restore.md`, `guide/PVE-Recovery-Online-and-USB-Methods.md`, `internals/tooling/pve-recovery/bootstrap.sh`, `internals/tooling/pve-recovery/START-HERE.txt`, `internals/tooling/pve-recovery/README.md`, `internals/tooling/pve-recovery/tests/README.md`, `internals/tooling/pve-recovery/tests/test-bootstrap.py`, and this history.
- **Status:** Bootstrap source and RS guidance updated. Physical recovery USB refresh remains blocked because the drive is not attached to Rotom.
- **Changes:** The bootstrap shared by USB and Online Recovery now preflights `/home/ai/rollback/` before account/SSH changes. During `REBUILD`, it creates the missing directory as PVE AI UID:GID `1002:1002`, mode `0700`, before installing AI's authorized keys. It preserves contents when an existing real directory already has the exact owner and mode, and stops on a symlink, different object type, or unexpected metadata. It does not restore bundles or change backup jobs. Added operator verification and synthetic regression coverage.
- **Evidence:** `bash -n`, the full synthetic PVE recovery suite, RS runbook/document/lint checks, guide checks, publisher tests, isolated preview, and `git diff --check` passed. Recovery tests cover directory creation, content preservation, preflight ordering, and refusal cases. Direct strict, key-only `ai-pve` access returned `ai`/`pve` and `stat` reported `ai:ai 700 /home/ai/rollback`. On Rotom, `lsblk` showed only the VM system disk and its partitions; no recovery USB was attached. Jared had reported formatting the 128GB USB, so the 2026-12-24 physical-media verification is historical and the USB must be rebuilt and verified before use.
- **Cross-repository impact:** Reviewed HIS project system and README at `05e3749416f8a4f84f655cbc3cd5f9911ca0225d` and CRIF workflow/relationships at `ebf14f8b93177b7819b6df5851d2333f93571112`. RS remains the operating authority and HIS continues to route recovery to RS; this behavior change is compatible with those references. No downstream repository or installed configuration update is required.
- **Outstanding:** Attach the owner-controlled USB to Rotom and rebuild/verify its credential-bearing bundle, root-level `START-HERE.txt`, and separate host-snapshot supplement under the guide's exact-target procedure. PVE Restic coverage of `/home/ai/rollback/` remains unverified.

## 2026-12-27 — Create the empty PVE local rollback root

- **Files changed:** `runbook/05-Backup-and-Restore.md` and this history.
- **Implemented:** After Jared's separate explicit authorization, created only `/home/ai/rollback/` on PVE as `ai:ai` mode `0700`. No bundle, backup, or other file was created; no Restic, VM, NAS, or USB backup state changed.
- **Verified:** A direct `ai-pve` SSH command with batch authentication and strict host-key checking confirmed `id -un`=`ai`, `hostname`=`pve`, `/home/ai` owner/group `ai:ai`, and the new rollback directory's owner/group/mode. The command checked that the target was absent before creation.
- **Cross-repository impact:** No consumer interface or deployment configuration changed; no downstream repository update was required.
- **Outstanding:** PVE Restic coverage of the local path is unverified. The standard date-and-change bundle layout is not yet populated; Rotom's existing updater copy remains unbundled.

## 2026-12-27 — Record independent local change rollback bundle policy

- **Files changed:** `runbook/01-Rotom-Server-Inventory.md`, `runbook/05-Backup-and-Restore.md`, `runbook/08-Rotom-Directory-Tree.txt`, and this history.
- **Status:** **Documentation only.** Recorded the agreed same-path, same-rules local bundle layout for Rotom and PVE, with no host subdirectory or cross-host synchronization. Defined bundle contents, metadata, permissions, exclusions, and manual cleanup boundaries. The policy does not change scheduled or retained backups.
- **Verified:** On Rotom, `/home/ai/rollback/` is `ai:ai` mode `0700` and contains one existing updater copy at mode `0600`; it remains in place and is not yet in the new bundle layout. From Rotom, `ai-pve` resolved to the dedicated `ai` key with `IdentitiesOnly yes`, strict host-key checking, public-key-only authentication, and agent forwarding disabled; a direct login returned `ai`/`pve`. PVE `/home/ai/rollback/` was absent. No PVE files or directories were changed.
- **Cross-repository impact:** Reviewed CRIF and the documented RS relationships. HIS (`1496725896`) at `05e3749416f8a4f84f655cbc3cd5f9911ca0225d` continues to route infrastructure operations to RS; RC (`1427692148`) at `a2649e68383e386d0068d5d4ba17107ce4deda1a` leaves recovery procedures with RS. The new local convention changes no consumer interface, deployment configuration, or client access contract. No downstream repository change was required or made.
- **Outstanding:** PVE folder creation and all PVE content changes remain **PVE — Jared executes**. PVE Restic coverage of the path is unverified. Existing root-only rollback retention and other pre-existing rollback copies remain governed separately.

## 2026-12-27 — Remove verified legacy publisher copies

- **Files changed:** `runbook/06-Maintenance-and-Automation.md`, `runbook/08-Rotom-Directory-Tree.txt`, and this history.
- **Implemented:** Removed the two legacy `site.before-mirror.*` directories after Jared explicitly requested their removal and read-only checks confirmed the exact candidates were separate from the live site.
- **Verified:** The publisher directory has no remaining `site.before-mirror.*` directories. The live site remains at revision `60706da654453bb7960f2a1f5e3a577956558b42`, returns HTTP 200, and the synchronization timer is active.
- **Cross-repository impact:** No downstream repository or interface changed.
- **Outstanding:** Recovery of older publisher copies removed during the earlier `/tmp` cleanup remains unverified.

## 2026-12-27 — Remove successful publisher transaction copies

- **Files changed:** `internals/publisher/README.md`, `internals/publisher/sync`, `internals/publisher/test-publisher.py`, `runbook/06-Maintenance-and-Automation.md`, `runbook/08-Rotom-Directory-Tree.txt`, and this history.
- **Implemented:** The publisher now keeps the prior site through the readiness check, restores it on failure, and removes only the temporary copy created by a successful run. Existing legacy `site.before-mirror.*` copies are untouched. Updated publisher guidance and the filesystem map to distinguish these transaction copies from legacy retained copies.
- **Verified:** Runbook structure checks, documentation checks, RS lint, publisher regression, isolated site preview, shell syntax, and `git diff --check` passed. On Rotom, the root-owned installed updater was backed up to `/home/ai/rollback/rotom-support-sync.before-transaction-copy-cleanup-20261227`, patched in place, and compared against the tracked source; only the two pre-existing PVE Bootstrap redirect entries remain different. Its `--validate-only` run passed for revision `377c0feac4cebadae0063a5b676cdfbccdb3de2e`. Publishing that revision reported removal of its temporary copy; the legacy-copy count remained two, HTTP returned 200, the timer remained active, and the oneshot service returned to inactive.
- **Cross-repository impact:** Reviewed the applicable CRIF workflow. This changes only the RS publisher's local transaction-copy lifecycle; it does not change a consumer interface or revise a downstream repository.
- **Outstanding:** The two legacy publisher copies remain in place for separate human-reviewed cleanup. Recovery of older copies removed during the earlier `/tmp` cleanup remains unverified.

## 2026-12-27 — Clarify Rotom rollback staging cleanup scope

- **Files changed:** `runbook/06-Maintenance-and-Automation.md`, this history.
- **Status:** **Documentation only.** **Verified:** Current publisher timer, service, site response, deployed revision, and publisher-copy listing were checked read-only.
- **Changes:** Corrected and extended the preceding 2026-12-27 cleanup record. The 289-path temporary staging set included 218 publisher `site.before-mirror.*` directories; four additional rollback copies were staged afterward. Jared cleared `/tmp`, so those staged copies are no longer retained. One publisher copy was present in the original location during the later check.
- **Evidence:** The staging report recorded 289 verified moves; the user supplied terminal output showing `/tmp` empty after cleanup. A later local check found one `site.before-mirror.x62E0W` directory, an active synchronization timer, an inactive oneshot service, HTTP 200, and a deployed commit matching the current RS commit. No Restic recovery lookup was performed, so recovery of the removed older publisher copies remains unverified.
- **Cross-repository impact:** No downstream update is required; this corrects Rotom publication and rollback state without changing the access or routing contract.
- **Outstanding:** Recoverability of the removed older publisher copies from existing Restic snapshots was not checked.

## 2026-12-27 — Record Rotom sudoers rollback-copy cleanup

- **Files changed:** `runbook/07-Users-and-Permissions.md`, this history.
- **Status:** **Documentation only.** **Verified:** The temporary staging directory is absent, and the active sudoers policy passes validation.
- **Changes:** Recorded that Jared cleared Rotom's prior-policy sudoers rollback copy from its temporary `/tmp` staging directory. The staging copy is no longer retained; other possible copies were not searched for. The active `/etc/sudoers.d/ai` policy was not changed.
- **Evidence:** Jared supplied terminal output showing `/tmp` empty immediately after cleanup. A later local check confirmed the staging directory was absent and `/tmp` is `tmpfs`; `sudo -n visudo -c` passed after cleanup, and the active policy remained `root:root` mode `0440`.
- **Cross-repository impact:** No downstream update is required; this records an RS-local rollback-retention outcome and does not change an access or routing contract.
- **Outstanding:** None.

## 2026-12-24 — Review PVE recovery rollback-key sources

- **Files changed:** `runbook/07-Users-and-Permissions.md`, this history.
- **Status:** **Documentation only.** **Verified:** read-only comparison of preserved PVE recovery authorization snapshots and current client recovery records.
- **Changes:** Recorded the source-match results for rollback-only `ai` and root public keys and preserved the unidentified `ai` entry for later review.
- **Evidence:** The 128GB USB was identified by UUID `8BCE-0CF6` and serial `070D3763AF01D337`, mounted read-only on PVE, then unmounted. The active `ai` recovery snapshot matched the expected current client keys. One rollback-only `ai` key had no match in the reviewed Infisical client records or PVE Bitwarden notes. One rollback-only root key matched a retained personal PVE client public-key record in Infisical and was absent from the active root snapshot; it had no PVE Bitwarden-note match. No USB or vault data changed; no key bytes or fingerprints were recorded.
- **Cross-repository impact:** No downstream update is required; this records a verified RS recovery audit and does not alter an operational or routing contract.
- **Outstanding:** The rollback-only `ai` key remains unidentified. Preserve rollback copies; cleanup requires a separate human-executed review.

## 2026-12-24 — Generalize RS assistant and account terminology

- **Files changed:** `guide/PVE-Recovery-Online-and-USB-Methods.md`, `internals/agents/README.md`, `internals/agents/rotom-global-AGENTS.md`, `internals/tooling/pve-recovery/ONLINE-COMMAND.txt`, `internals/tooling/pve-recovery/README.md`, `internals/tooling/pve-recovery/tests/test-bitwarden-inputs.py`, `internals/tooling/pve-recovery/tests/test-bootstrap.py`, `internals/tooling/repository/test-rr-runbooks`, `runbook/00-Rotom-Change-Log.md`, `runbook/01-Rotom-Server-Inventory.md`, `runbook/02-Docker-Services.md`, `runbook/05-Backup-and-Restore.md`, `runbook/06-Maintenance-and-Automation.md`, `runbook/07-Users-and-Permissions.md`, and this history.
- **Documentation only:** Generalized assistant, account, alias, and historical key-file terminology throughout current tracked RS content. Replaced account-specific negative test literals with structural checks for the current `ai` paths and user list.
- **Verified:** A case-insensitive scan of the 72 tracked RS files and tracked paths returned zero matches. Runbook/document checks, RS lint, guide checks, publisher source-selection tests, all PVE recovery tests, the isolated site preview, and the strict direct `ai-pve` SSH check passed. PVE's live SSH daemon config passes `sshd -t`.
- **Cross-repository impact:** Read-only review found the current HIS and saved-instructions consumers use the `ai` host-account and alias contract; APR routing and RC deployment definitions are unaffected. HIS retains a client-environment label outside this RS-only cleanup. No downstream repository was changed.
- **Verified:** The 128GB USB was identified on the PVE host by UUID `8BCE-0CF6` and serial `070D3763AF01D337`, mounted read-only as `vfat`, and cleanly unmounted without writes. Its 15-file PVE host-snapshot archive had no account or SSH configuration paths; all 15 selected files matched live PVE byte for byte and no tracked-name marker occurred in its paths or contents. The saved PVE `sshd_config` in Infisical matched the active USB copy but differed from live PVE. It was updated from the live file, passed exact decoded readback, and passed the expected recovery-builder encoding check.
- **Verified:** After RS commit `5e5a94a`, the official builder rebuilt the active `pve-recovery` directory on the verified USB. Its offline archive matched `git archive HEAD`; the AI and PVE-root authorization files and saved `sshd_config` matched live PVE byte for byte; pinned package hashes passed; and a scan of active filenames, contents, and archive members returned zero matches. The previous active directory was preserved as `pve-recovery.before-rs-name-audit-20261225T051952Z`. USB passthrough used free VM 100 slot `usb2` temporarily, then was removed; existing `usb0` and `usb1` mappings remained. The USB was unmounted.
- **Needs Verification:** The separately saved online recovery command was not checked, and a complete fresh replacement-PVE recovery rehearsal remains unverified. Git commit history and all retained pre-refresh rollback copies remain preserved; the zero-match scans covered the current tracked RS tree and active USB bundle only. The supplemental host snapshot does not need a rename-driven rebuild because its entire selected file set matches live PVE.

## 2026-12-24 — Reconcile all server SSH authorization recovery copies

- **Files changed:** `runbook/07-Users-and-Permissions.md`, `internals/tooling/pve-recovery/README.md`, `internals/tooling/pve-recovery/build-usb-bundle.py`, and this history.
- **Status:** **Verified** that the Infisical and exact Bitwarden recovery copies for Rotom, Gateway, NAS, and PVE `ai` authorized_keys, plus PVE `root` authorized_keys, match their live source files after cleanup. Owner-supplied post-cleanup Wartortle and Blastoise SSH checks passed on all four hosts.
- **Changes:** Updated the five current authorized_keys recovery entries from the live files. Read back each Infisical value and Bitwarden Secure Note, decoded it in memory, and compared it byte for byte. Preserved previous-name Infisical rollback entries and the existing Bitwarden item names, folders, and metadata. Recorded the supplied client verification results. Corrected the RS and recovery-builder descriptions of current PVE authorization; documented that the offline archive predates this RS update. No server authorization files changed during this reconciliation.
- **Evidence:** Rotom was read locally; Gateway, NAS, and PVE were read over their direct verified SSH aliases. PVE root was read with its existing authorized sudo path. All five Infisical and Bitwarden decoded comparisons passed. Jared supplied Wartortle Mac and Blastoise PowerShell transcript outputs from the strict, BatchMode four-alias loop; each returned `user=ai` and the expected host. Bitwarden was locked and the two known owner-only temporary session bridges were removed after readback.
- **Outstanding:** A fresh replacement-PVE recovery rehearsal remains unverified. The 128GB recovery USB archive must be rebuilt from this final committed RS tree before closing the audit.

## 2026-12-24 — Verify the final PVE recovery USB archive

- **Files changed:** runbook/01-Rotom-Server-Inventory.md, runbook/07-Users-and-Permissions.md, internals/tooling/pve-recovery/README.md, and this history.
- **Status:** Verified the current USB AI and PVE-root authorization files and refreshed its offline RS archive from the committed audit tree. Infisical and Bitwarden PVE recovery records remain unreconciled.
- **Changes:** Replaced the stale USB archive after publishing the authorization audit. Preserved the preceding archive as a rollback copy.
- **Evidence:** The 128GB USB was identified by UUID 8BCE-0CF6 and serial 070D3763AF01D337. The offline archive was compared with a freshly generated git archive HEAD; both PVE authorization snapshots were compared byte for byte with live files. Pinned sudo and Restic package hashes passed. The prior archive remains at pve-recovery/rotom-support.before-ai-audit-20261224T183100.tar.
- **Outstanding:** The Infisical and Bitwarden current PVE authorization records need authenticated update and readback. Wartortle and Blastoise post-cleanup logins and a fresh replacement-PVE recovery rehearsal remain unverified.

## 2026-12-24 — Finish SSH authorization cleanup and recovery USB audit

- **Files changed:** `runbook/01-Rotom-Server-Inventory.md`, `runbook/07-Users-and-Permissions.md`, `internals/tooling/pve-recovery/README.md`, and this history.
- **Status:** Verified current server authorization cleanup, Rotom-local AI alias updates, and PVE recovery USB authorization-file refresh. Infisical and Bitwarden PVE recovery records remain unreconciled; Wartortle and Blastoise post-cleanup client login transcripts and a fresh replacement-PVE rehearsal remain outstanding.
- **Changes:** Renamed seven fingerprint-matched Jared/Fran authorized-key comments to AI without changing key blobs. Removed one superseded Wartortle-to-AI assistant authorization from each of the four servers, preserving each current Wartortle-to-AI key. Removed the mistakenly authorized Blastoise public key from PVE root, leaving its retained root key. Updated the three matched Jared and four Fran Rotom-local SSH aliases and key-file paths; removed Jared's unverified self-SSH alias from active config without provisioning its key. Refreshed the USB's AI and PVE-root authorized-key snapshots from live PVE and preserved the replaced files.
- **Evidence:** Current server public-key fingerprints and comments were checked without printing key blobs. Strict BatchMode SSH from Rotom to Gateway, NAS, and PVE passed as `ai` and returned the expected hostnames. Rotom-local alias settings resolve to `ai`, the expected hosts and copied identity paths; no personal-key SSH login was attempted. PVE's live root authorized_keys now contains only `root@proxmox`. The USB was identified by label `128GB`, UUID `8BCE-0CF6`, and serial `070D3763AF01D337`; the two written authorization files were compared byte for byte with live PVE. Its pinned sudo and Restic package hashes matched their reviewed values. Rotom-local config backups are `/home/jared/.ssh/config.before-ai-alias-update-20261225T025100609136Z` and `/home/fran/.ssh/config.before-ai-alias-update-20261225T025100635778Z`; the old key files remain beside the new AI-named copies.
- **Outstanding:** Bitwarden reported locked and Infisical retrieval of the changed PVE AI authorization source failed, so neither recovery record was updated or read back. The USB's offline RS archive must be refreshed from the final committed tree. Wartortle and Blastoise retain their current authorized key fingerprints, but their owners have not supplied post-cleanup login transcripts. No fresh replacement PVE host is available for a complete hardware recovery rehearsal. Protected host rollback copies and the prior USB authorization files remain available.

## 2026-12-24 — Reconcile legacy SSH key sources and recovery-test readiness

- **Files changed:** `runbook/07-Users-and-Permissions.md` and this history.
- **Status:** **Verified** the recorded source identity for seven of eleven previously unmatched authorized-key lines. **Verified** that the current synthetic PVE recovery suite passes. The remaining four Wartortle-labeled lines and a full fresh-host recovery rehearsal remain unverified.
- **Changes:** Updated the current SSH audit with the matched and unmatched key counts and recorded the PVE test-target preflight. No live SSH authorization, PVE VM, network, or storage state changed.
- **Evidence:** Live authorized-key fingerprints on all four servers were compared against current Infisical public-key records. Seven lines match retained records for Jared's three Rotom-to-AI assistant Gateway/NAS/PVE keys and Fran's four Rotom-to-AI assistant Rotom/Gateway/NAS/PVE keys. Jared's supplied Wartortle `.pub*` inventory and current Wartortle public-key recovery records do not contain the other four Wartortle-labeled fingerprints. PVE's live inventory contains only production VM 100 and no containers; its `PVE_TEST` disk and PVE 9.2 ISO are present, but no separate test PVE host is provisioned. All synthetic `internals/tooling/pve-recovery/tests/test-*.py` checks passed; these do not establish fresh-hardware recovery.
- **Limitations and outstanding work:** Current use of the seven matched personal keys has not been independently confirmed. The four old Wartortle key sources and retirement status need owner confirmation; no authorization lines were changed. A real recovery rehearsal still needs a separate fresh PVE host or an approved, supported isolated test-host setup.

## 2026-12-24 — Complete Optimon recovery-key removal audit

- **Files changed:** `runbook/07-Users-and-Permissions.md` and this history.
- **Status:** **Verified** removal of the identified Optimon recovery-key copies and confirmation that no matching registration or local file was found in the inspected locations.
- **Changes:** Replaced the current partial-cleanup status with the completed evidence and limitations. Preserved the earlier partial audit below as historical evidence.
- **Evidence:** The Infisical public-key item was deleted and follow-up shared/personal reads found it absent; no matching private-key item was found in Production, Development, or Staging. After the matching private/public Bitwarden notes were verified as one Ed25519 pair, both were permanently deleted; a subsequent search returned zero Optimon items, Bitwarden was locked, and the temporary session bridge was removed. Wartortle and Blastoise confirmed both old local files absent. The Optimon GitHub repository returned `NO_DEPLOY_KEYS`; none of the five listed GitHub account keys matched. Rotom, Gateway, NAS, and PVE had no copies under the old filenames. No private key, public key payload, token, or session material is recorded here.
- **Limitations and outstanding work:** This audit does not establish physical erasure from uninspected historical backups or provider retention. Eleven other AI assistant-tagged authorized-key lines remain unchanged pending owner/source identification; they were not matched to this Optimon pair. Replacement-hardware PVE recovery remains untested.

## 2026-12-24 — Verify Optimon recovery-key scope

- **Files changed:** `runbook/07-Users-and-Permissions.md` and this history.
- **Status:** **Verified** removal of the public Infisical recovery entry and the identity of the exact private/public Bitwarden pair. **Outstanding:** Bitwarden copies remain until GitHub deploy-key registration and Wartortle/Blastoise local copies are verified.
- **Changes:** Reconciled the current Optimon key-removal record with the successful Infisical API deletion and the remaining vault, GitHub, and client evidence.
- **Evidence:** The Infisical public item was deleted through the documented API and follow-up reads returned not found for both shared and personal types. A private scan found no matching Infisical private-key item. The two exact Bitwarden Secure Notes in `Rotom Recovery / Rotom` decode to a matching Ed25519 pair. The public key does not match any of five public SSH keys listed by GitHub for Jared's account. The available GitHub connector rejects the repository deploy-key endpoint; the deploy-key registration and Wartortle/Blastoise local copies were not verified. No key payload or secret was recorded.
- **USB follow-up:** After publication of RS commit `fde74ad`, `pve-recovery/rotom-support.tar` was refreshed and compared byte for byte with `git archive HEAD`. After publication of follow-up commit `7364118`, the archive was advanced again and compared byte for byte; the preceding archive was preserved at the USB root as `rotom-support.tar.before-7364118`. The older archive backup `rotom-support.tar.before-fde74ad` and previous complete bundle remain as rollback copies. The USB was unmounted before VM passthrough was removed, and VM 100 remained running.
- **Outstanding:** The two Bitwarden notes were retained because repository/client registration could not yet be verified. Eleven additional AI assistant-tagged authorized-key lines remain unchanged pending owner/source identification. The replacement-hardware recovery flow remains untested.

## 2026-12-24 — Refresh and verify the PVE recovery USB

- **Files changed:** `internals/tooling/pve-recovery/README.md`, `runbook/01-Rotom-Server-Inventory.md`, `runbook/07-Users-and-Permissions.md`, and this history.
- **Status:** **Verified** the rebuilt 128GB physical recovery bundle and its AI PVE authorization source.
- **Changes:** Updated the current recovery status after rebuilding the base bundle from committed RS and verifying its PVE `ai` recovery file. Preserved the separate host-snapshot supplement and previous bundle as rollback material.
- **Evidence:** PVE identified the USB by label `128GB`, model `USB DISK 3.0`, and serial `070D3763AF01D337`. The guarded builder reported each written file compared. The USB `/pve-recovery/keys/authorized/ai/authorized_keys` matched live PVE `/home/ai/.ssh/authorized_keys` byte for byte, and `rotom-support.tar` matched the committed RS archive byte for byte. Pinned sudo and Restic package hashes and the existing PVE host-snapshot archive hash matched their reviewed values. The host-snapshot archive was not regenerated. The old bundle remains at `pve-recovery.before-ai-refresh-20261224`; the drive was unmounted before USB passthrough was removed, and VM 100 remained running.
- **Outstanding:** Optimon key removal remains blocked by Infisical CLI 404 responses; Bitwarden is locked. Eleven additional AI assistant-tagged authorized-key lines did not match the available public-key recovery set and remain unchanged pending owner/source identification. A physical erase of any prior flash contents is not established.

## 2026-12-24 — Audit four-host SSH naming and authorization

- **Files changed:** `runbook/01-Rotom-Server-Inventory.md`, `runbook/07-Users-and-Permissions.md`, and this history.
- **Status:** **Verified** four-host authorized-key labels, retired Rotom authorization removal, and Rotom sshd Match correction. **Outstanding:** Optimon recovery-key removal and PVE recovery USB refresh.
- **Changes:** Recorded the 11 authorized-key comment updates, byte-preserving key evidence, the exact Rotom rollback paths, and the corrected `Match User ai` policy. Added the unresolved Optimon key cleanup status so retained vault copies and unverified GitHub/client registrations are not described as removed.
- **Evidence:** Public-key fingerprints were matched before changing comments; no public-key bytes changed. `sshd -t` passed and effective settings for `ai`, `jared`, `fran`, and `root` were identical before and after the Match correction. Current four-host `authorized_keys` recovery entries were privately compared byte for byte with their live files. The old public Optimon entry remains in Infisical after its delete request returned HTTP 404; no matching private Infisical item was found across the three environments. Bitwarden is locked pending a fresh owner-only session bridge. Wartortle and Blastoise login output predates the comment-only changes and reload.
- **Outstanding:** Complete Optimon deletion only after a supported vault path and any remaining GitHub/client copy are verified. Identify the owners/sources for eleven additional AI assistant-tagged authorized-key lines that do not match the available client recovery public keys; do not remove these lines without verification. Refresh and verify the physical PVE recovery USB after the committed RS update.

## 2026-12-24 — Migrate Rotom and PVE recovery names

- **Files changed:** `internals/agents/rotom-global-AGENTS.md`, `/home/ai/.former-ai/AGENTS.md`, `guide/PVE-and-Rotom-Total-Loss-Recovery.md`, `guide/PVE-Recovery-Online-and-USB-Methods.md`, `internals/tooling/pve-recovery/README.md`, `internals/tooling/pve-recovery/START-HERE.txt`, `internals/tooling/pve-recovery/prepare-bitwarden-inputs.py`, `internals/tooling/pve-recovery/build-usb-bundle.py`, `internals/tooling/pve-recovery/online-recovery-launcher.sh`, `internals/tooling/pve-recovery/ONLINE-COMMAND.txt`, `internals/tooling/pve-recovery/tests/test-bitwarden-inputs.py`, `internals/tooling/pve-recovery/tests/test-bootstrap.py`, `internals/tooling/repository/test-rr-runbooks`, `runbook/01-Rotom-Server-Inventory.md`, `runbook/02-Docker-Services.md`, `runbook/07-Users-and-Permissions.md`, `runbook/08-Rotom-Directory-Tree.txt`, and this history.
- **Status:** Local active file paths, Infisical recovery copies, PVE builder source paths, and 13 Rotom/PVE Bitwarden recovery notes now use `ai`. The online launcher and its short command now pin the committed AI recovery builder. The physical PVE recovery USB has not been refreshed; Rotom currently exposes only its VM system disk, with no removable target attached.
- **Changes:** Added AI-named Infisical recovery copies for Rotom's three host-login key pairs, separate GitHub recovery key pair, `authorized_keys`, `known_hosts`, and current SSH config, plus the AI Rotom App PEM. The PVE `ai` `authorized_keys` source was copied to `/ssh/pve/users/ai/authorized_keys/authorized_keys`; both PVE builders now select that source. Renamed the local GitHub recovery pair and App PEM paths, updated Rotom's SSH config and App credential helper, and kept the previous-name local files and Infisical entries as rollback copies. No server authorized-key file, account policy, Wartortle or Blastoise SSH config, or GitHub deploy-key label was changed.
- **Evidence:** Each Rotom AI-named Infisical value was read back privately and compared byte for byte with its current local source. The PVE AI source was compared byte for byte with both its retained legacy source and `/home/ai/.ssh/authorized_keys` via the verified `ai-pve` alias. Rotom's `ssh -G github.com` now selects the AI-named key with strict host checking; the private/public fingerprints match, and the key comment now says `rotom-ai-rs-2026-12-24`. The old GitHub key recovery entries did not decode as file payloads; the AI-named pair was instead seeded from the valid local pair and read back exactly. The App PEM parsed successfully; RC-scoped GitHub App credential issuance passed after the path change with its credential output suppressed. No direct GitHub SSH connection was attempted. After commit `010b1e5036d3e27957d4407eddc8c34dd7eebda2` was pushed, the GitHub source archive was downloaded and its SHA-256 matched `2ea5e1ee078a523e380ca8223f0c93cc2a5c008c5e2db2bf20a9d91920b13af2`. The published launcher at commit `ab93b82f637f16f18fdd2c4d21e762f78ee2a3b7` matched its recorded SHA-256 `bf93706cf0c64a1cafe0561cc0b78206d61260b089d0b9288d7f46bfc70882dc`; online command and launcher synthetic tests passed.
- **Impact:** Rotom host access remains on the same key bytes and verified AI aliases. Previous-name local files were moved to dated AI-named rollback filenames after exact Bitwarden item verification; old Infisical entries remain as rollback copies. The active global instructions and tracked backup now describe this verified state, while the unprovisioned Steam Deck alias remains outside the four-host change. The CRIF review found current Home Infrastructure Support and ChatGPT Custom Instructions sources still describe the old server accounts or aliases; those downstream repositories need owner-authorized review and were not modified. Rotom Compose and the AI Project Registry have no material impact from this change. Refresh and verify the physical recovery USB from the final committed PVE recovery revision when the drive is attached. The external GitHub deploy-key label remains unchanged.

## 2026-12-24 — Reconcile Wartortle and Blastoise Bitwarden SSH recovery copies

- **Files changed:** `runbook/01-Rotom-Server-Inventory.md`, `runbook/07-Users-and-Permissions.md`, and this history.
- **Status:** Completed for the 16 client key-file notes and two SSH config notes in the personal Bitwarden vault. This does not complete review of Rotom outbound or GitHub recovery items or the PVE recovery source path.
- **Changes:** Updated the existing Wartortle and Blastoise private/public SSH key Secure Notes in place from `to_former-ai` names and restore locators to `to_ai`, preserving key payloads. Refreshed each existing SSH config note from the supplied current config. No Bitwarden items were deleted or duplicated. Retained old-name Infisical entries as rollback copies.
- **Evidence:** Before writes, all 16 key payloads were compared byte for byte with the matching new-name Infisical entries. After each update, exact-item readback confirmed the title, folder, note contents, and payload; final private comparisons confirmed the new item set, absence of old-name client items, unchanged payloads, and exact config-note bytes. No secret values or hashes were printed. The Bitwarden CLI was locked and its owner-only temporary session bridge was removed after verification.
- **Impact:** Wartortle and Blastoise now have recovered files in their `to_ai` form in the personal Bitwarden vault, matching the verified Infisical copies and supplied client configs. Old-name Infisical entries remain available for rollback pending the remaining recovery-source review.

## 2026-12-24 — Verify cleaned Wartortle and Blastoise SSH configs

- **Files changed:** `runbook/01-Rotom-Server-Inventory.md`, `runbook/07-Users-and-Permissions.md`, and this history.
- **Status:** Jared reported removing obsolete aliases from both live client configs and supplied the updated contents. The Infisical recovery copies were updated and verified.
- **Changes:** Replaced the Wartortle and Blastoise personal Infisical config entries with the attached updated files after removal of all `former-ai-*` Host blocks. Preserved the separate personal `jared` aliases, all four `ai-*` aliases per client, GitHub settings, and Blastoise's Steam Deck entry. No client file was changed by this session.
- **Evidence:** Each attached config was written to its existing Infisical `config` secret, read back, Base64-decoded and compared byte for byte. Read-only `ssh -G -F` checks resolve all eight `ai-*` aliases to the expected account `ai`, host, destination-specific key basename, and strict host-key checking; neither config contains a `former-ai-*` block. No SSH connection was attempted in this session; the earlier successful client login reports remain separate evidence. Bitwarden was locked during this config-only check; its later reconciliation is recorded above.
- **Impact:** Infisical now stores the cleaned configs supplied after the owner-reported live client change. Bitwarden key and config notes were reconciled in the subsequent entry above.


## 2026-12-24 — Refresh personal SSH config recovery copies

- **Files changed:** `runbook/01-Rotom-Server-Inventory.md`, `runbook/07-Users-and-Permissions.md`, and this history.
- **Status:** Infisical config recovery copies updated and byte-verified against the current config text Jared supplied. Live Wartortle and Blastoise config files were not edited in this session; obsolete aliases remain there.
- **Changes:** Updated `/ssh/wartortle/users/jared/config/config` and `/ssh/blastoise/users/jared/config/config` in the personal Infisical `prod` project to the supplied current file bytes. Existing `ai-*` aliases and all unrelated entries were preserved. No Bitwarden item or live client file was changed.
- **Evidence:** Both saved values were read back, Base64-decoded and compared byte for byte with the supplied SSH config text. Read-only `ssh -G -F` checks resolve all eight `ai-*` aliases to their expected `ai` user, host, `to_ai` key, and strict host-checking setting. The checks also show Wartortle's obsolete `former-ai-gateway`, `former-ai-nas`, and `former-ai-pve` blocks and Blastoise's obsolete `former-ai-rotom`, `former-ai-gateway`, `former-ai-nas`, and `former-ai-pve` blocks still set `User former-ai`, while the corresponding current server accounts are `ai`. No SSH connections were attempted and no live client file was changed. Previous owner-reported `ai-*` key-only login results remain separate evidence. Bitwarden remained locked in this assistant execution session, so no Bitwarden items were read or written.
- **Impact:** The Infisical config recovery copies now represent the supplied current client configs. Remove the stale `former-ai-*` blocks from each live config and re-save the resulting exact bytes to Infisical before retiring old-name key entries. The overall personal recovery-copy migration remains incomplete.

## 2026-12-24 — Create and verify AI SSH key entries in personal Infisical

- **Files changed:** `runbook/01-Rotom-Server-Inventory.md`, `runbook/07-Users-and-Permissions.md`, and this history.
- **Status:** The 16 new-name private/public key entries were created and read back successfully. The client config and Bitwarden portions of the personal recovery-copy migration remain incomplete.
- **Changes:** Created Wartortle and Blastoise `to_ai` private/public key entries in the personal Infisical `prod` project from their retained `to_former-ai` source entries. Preserved all old-name entries. Updated current-state documentation; did not change either saved client config or any live client files.
- **Evidence:** A private comparison retrieved all 16 old and new entries, decoded each as a nonempty Base64 file, and confirmed byte-for-byte equality without printing values or hashes. Both stored client config entries still contain AI assistant-era aliases and paths. Current Wartortle and Blastoise config files were not available for comparison. Bitwarden was locked in this assistant execution session; no Bitwarden item was read or written. The earlier CLI update attempt failed because the target entries did not exist; the new entries were then created through the authorized Infisical project API and read back.
- **Impact:** Infisical now has valid `to_ai` key-file copies while retaining rollback sources. Do not remove old-name entries or treat the full personal recovery migration as complete until the current client configs and Bitwarden copies are reconciled.
- **Cross-repository impact:** Reviewed CRIF workflow and relationships at `ebf14f8b93177b7819b6df5851d2333f93571112`. The RS-to-RC relationship remains unaffected; the Rotom Compose README at `a2649e68383e386d0068d5d4ba17107ce4deda1a` confirms RS retains operational and recovery authority. APR routing at `a2c3d9ed9be2aa58e4ae1308cbe15db3eb344bee` and ChatGPT Custom Instructions at `48625f86214e50f453e6e6fac7860fc1e8f9b8e4` need no update. HIS project-system at `ae8b1672034afc2e30be4f42bc12c9719fd6e7c9` still describes the server account and dedicated SSH aliases as `former-ai`; this is a material downstream mismatch to report for separately authorized HIS maintenance. No downstream repository was changed.

## 2026-12-24 — Check personal SSH recovery entries after Seafile removal

- **Files changed:** `runbook/01-Rotom-Server-Inventory.md`, `runbook/07-Users-and-Permissions.md`, and this history.
- **Status:** Read-only checks completed in Infisical; no vault values were changed. Bitwarden was not available in the assistant execution session.
- **Evidence:** The `rotom-personal-recovery` profile read the Rotom Personal Recovery `prod` paths. All 16 old-name entries (eight private/public pairs) decode as nonempty Base64 files; all 16 corresponding `to_ai` entries exist but do not decode as Base64 file payloads. Both client config entries decode but still contain AI assistant-era aliases and identity paths, with no expected `ai-*` alias blocks. A targeted Infisical update returned that the target secret did not exist, so no write occurred. The Bitwarden CLI remained locked in this execution session.
- **Impact:** The old-name Infisical copies remain the only verified current key-file payloads accessible to this execution session. Do not use the new-name entries for recovery or delete old-name entries until the Infisical read/write discrepancy, Bitwarden copies, and authoritative client configs are reconciled.

## 2026-12-24 — Remove Seafile SSH recovery copies

- **Files changed:** `runbook/01-Rotom-Server-Inventory.md`, `runbook/07-Users-and-Permissions.md`, and this history.
- **Status:** Jared reported deleting the Wartortle and Blastoise SSH recovery copies because they are no longer needed. Rotom's synchronized library was locally verified empty.
- **Changes:** Recorded Seafile's removal as a current access and recovery state. No key bytes, client files, personal vault entries, remote server configuration, or server-side trash were changed by this session.
- **Evidence:** `seaf-cli list` identifies `shared-folder` at `/home/jared/seafile/shared-folder`; `seaf-cli status` reports `synchronized`; the local synchronized directory has no child files or directories. Infisical and Bitwarden content, Seafile trash/server-side retention, NAS snapshots, and Restic copies were not checked; no physical-erasure claim is made.
- **Impact:** Seafile is no longer a current SSH recovery source. Retain existing client/server rollback files until the remaining personal recovery sources and cleanup are reconciled.

## 2026-12-24 — Rename Wartortle and Blastoise AI SSH key pairs

- **Files changed:** `runbook/01-Rotom-Server-Inventory.md`, `runbook/07-Users-and-Permissions.md`, and this history.
- **Status:** Implemented. Wartortle's supplied terminal transcript passes all four post-rename BatchMode checks. Blastoise's matching result is owner-reported.
- **Changes:** Renamed each client's four server-account key pairs from `id_ed25519_jared_<client>_to_former-ai_<host>` to `id_ed25519_jared_<client>_to_ai_<host>` and updated SSH config identity paths. The corresponding Seafile recovery copies were moved to `to_ai` basenames without altering key bytes, and their config entries changed to `ai-*` and `User ai`. Jared confirmed the Infisical and Bitwarden copies had been byte-checked before the client rename. Timestamped local SSH config backups were created; their personal paths are retained in the supplied terminal reports, not this public history. The commands did not remove live client `former-ai-*` Host aliases.
- **Evidence:** Wartortle reported successful BatchMode logins as `ai` to `rotom`, `Cloud-Gateway-Ultra`, `UNAS-2`, and `pve`. Jared reported the same four results from Blastoise. The recovery-vault entry names and config-copy readback were not independently checked in this session. The Rotom Seafile copies were updated, their `ai-*` settings passed read-only checks, and local sync reported `synchronized`. Required runbook, document, lint, and publisher tests passed; `git diff --check` and an isolated site preview with key-path assertions passed.
- **Cross-repository impact:** Reviewed the canonical CRIF README, workflow, and public relationships at `main` revision `ebf14f8b93177b7819b6df5851d2333f93571112`. This records client access paths in RS; no downstream repository, Rotom Compose configuration, source-routing contract, or installed integration change was identified. No downstream repository was modified.
- **Outstanding:** Confirm current Infisical and Bitwarden copy names and config values; inspect and retire stale client `former-ai-*` aliases if present. Rotom's prior outbound key copies and separate GitHub recovery/App labels still need their own recovery-copy migration. The PVE recovery builders still use the legacy Infisical/Bitwarden source path for the unchanged PVE authorized keys. Refresh and verify the physical recovery USB when available.

## 2026-12-24 — Complete four-host AI assistant-account rename

- **Files changed:** `guide/PVE-Recovery-Online-and-USB-Methods.md`, `guide/PVE-and-Rotom-Total-Loss-Recovery.md`, `internals/agents/rotom-global-AGENTS.md`, PVE Recovery `README.md`, `START-HERE.txt`, `ONLINE-COMMAND.txt`, `assemble-recovery-bundle.py`, `bootstrap.sh`, `build-usb-bundle.py`, `online-recovery-launcher.sh`, `prepare-bitwarden-inputs.py`, `tests/test-bitwarden-inputs.py`, `tests/test-bootstrap.py`, `internals/tooling/repository/test-rr-runbooks`, `runbook/01-Rotom-Server-Inventory.md`, `02-Docker-Services.md`, `06-Maintenance-and-Automation.md`, `07-Users-and-Permissions.md`, and this history.
- **Status:** Live account rename and client login verification implemented; documentation, recovery code, and targeted repository checks pass. The current Online Recovery source archive and launcher pins are pushed and checksum-verified. The physical USB refresh remains outstanding because no recovery USB was attached to Rotom.
- **Changes:** Rotom, Gateway, NAS, and PVE use account `ai` at preserved UID:GID values `1003:1003`, `1000:1000`, `1005:1005`, and `1002:1002`. Homes, passwords, authorized-key bytes, sudo access, shells, and intended supplementary groups remain preserved. Migrated Rotom's missed account-specific sudo defaults from former-ai to ai, retaining the global 120-minute timestamp policy. Wartortle and Blastoise now use strict `ai-*` aliases; Rotom uses its three outbound `ai-*` aliases and local administration. Renamed the NAS SSH Match drop-in to `21-ai-auth.conf` and corrected current Gateway and PVE SSH comment labels. Updated current-state records and the PVE recovery bootstrap, bundle builders, and validator to provision and verify `ai`; pending personal-vault migration, recovery builders still map the byte-preserved PVE authorization from the old `/ssh/pve/users/former-ai` source to the new `ai` bundle path.
- **Evidence:** Gateway, NAS, and PVE each returned `ai` with the expected numeric identity and group membership; `former-ai` passwd and group lookups returned no entry. Their `/home/ai/.ssh` directories are `0700`, authorized-key files `0600`, `sshd -t` passed, `/etc/sudoers.d/ai` passed targeted `visudo -cf`, and `sudo -n id -u` returned `0`. NAS retained its full SSH allowlist and `/usr/local/bin/rsync-shell` forced command after the file rename and reload. Wartortle and Blastoise reported successful key-only login to all four hosts; Rotom's three outbound aliases and sudo passed. On Rotom, the former sudoers file contained only the two expected former-ai timestamp defaults; the replacement ai file is root-owned mode 0440, full visudo -c passed, and a separate assistant execution session returned 0 from sudo -n id -u after Jared authenticated in his terminal. The active `/home/ai/.former-ai/AGENTS.md` and its tracked backup now agree on current aliases and account names. The final isolated site preview passed its rendered-content checks for runbook 02, 06, and 07. The Rotom Seafile shared-folder ACL checks passed for directory read, traversal, and write permission without modifying content. No rename timer/service or failed systemd unit remained. The first Gateway account move safely refused while the old session still had a process; its staging was rolled back before the verified cutover proceeded after sessions exited.
- **Recovery copies:** Root-only preflight and host-specific rollback copies remain on Gateway, NAS, and PVE. Rotom's former sudoers file was preserved as a root-only rollback copy. The NAS's pre-rename SSH drop-in and Gateway and PVE SSH configs also have exact backups. Exact root-only backup paths are omitted from this public history. Pre-existing vendor and Jared sudoers permission warnings on NAS and PVE were not changed.
- **Cross-repository impact:** No Rotom Compose deployment configuration or other downstream repository required a change. The PVE Online Recovery source pin now targets the pushed recovery-code change, and the standalone command pins the pushed launcher; the GitHub archive and launcher checksums were verified. The physical USB needs a refresh after publication.
- **Outstanding:** Wartortle and Blastoise key-pair filenames, their Seafile synchronized copies, and Jared's personal Infisical and Bitwarden recovery entries still contain AI assistant-era names. The separate Rotom GitHub deploy/recovery key and AI Rotom App PEM names also remain unchanged pending verified personal recovery-copy migration. Keep existing key files until those copies and paths are migrated and byte-checked. The PVE recovery builders still use the legacy Infisical/Bitwarden source path for the unchanged PVE authorized keys. Refresh and verify the physical recovery USB when it is available. Appliance reboot and firmware-update persistence and a full replacement-PVE recovery remain unverified.

## 2026-12-24 — Repair Rotom AI account references

- **Files changed:** `internals/agents/rotom-global-AGENTS.md`, `internals/tooling/repository/rs`, `internals/tooling/repository/test-rr-runbooks`, `internals/tooling/rotom-compose/ai-rotom-rc-credential`, `runbook/01-Rotom-Server-Inventory.md`, `runbook/02-Docker-Services.md`, `runbook/06-Maintenance-and-Automation.md`, `runbook/07-Users-and-Permissions.md`, `runbook/08-Rotom-Directory-Tree.txt`, and this history.
- **Status:** Implemented and verified locally; external client and direct remote-login checks remain outstanding.
- **Changes:** Updated the guarded `rs` user allowlist for local account `ai`, documented its verified UID:GID `1003:1003` and `/home/ai` paths, and kept remote Gateway, NAS, and PVE `former-ai` identities unchanged. Updated and installed the root-owned RC credential-wrapper candidate for `ai`. Corrected the local SSH identity paths, AI Rotom App key path, project trust path, local Git credential-helper paths, and Bitwarden symlink after the home rename.
- **Evidence:** `rs path` resolves `/home/ai/projects/rotom-support`; the installed `/usr/local/bin/rs` matches the tracked source. AI Rotom App credential issuance and an RC checkout credential request through the installed wrapper passed with output suppressed. `ssh -G` resolves the three remote `former-ai` aliases to the moved local key paths. `bw --version` returns `2026.11.2`. Runbook, document, RS lint, RS CLI, RC wrapper rejection, publisher-source, syntax/configuration, and whitespace checks passed. The isolated rendered-site preview passed without publication. No downstream tracked repository content or remote server account was changed.
- **Cross-repository impact:** CRIF review found the Rotom Compose credential-wrapper installation is the relevant installed integration. The Compose repository's tracked deployment configuration and RS-to-HIS/registry routing contracts do not need updates. Eleven local checkout credential-helper settings were pointed at the AI-owned helper; no downstream tracked source was modified.
- **Outstanding:** Reauthenticate the three outbound SSH aliases and verify Seafile effective access after the rename. The external `former-ai-rotom` target-user update remains unverified and must follow the separate client access paths.

## 2026-12-24 — Roll back staged Rotom AI account

- **Files changed:** `runbook/01-Rotom-Server-Inventory.md`, `runbook/07-Users-and-Permissions.md`, and this history.
- **Status:** Reverted.
- **Changes:** Removed the staged `ai` account and its private home, private group, and `/etc/sudoers.d/ai` rule. The only home contents were `/etc/skel` shell files and temporary AI assistant CLI `--version` artifacts. Kept the existing `former-ai` account, home, keys, and policy intact. The in-place account rename remains the selected migration approach and has not been performed.
- **Evidence:** Before removal, the `ai` account had no processes, no SSH authorization, and no transferred AI assistant home data; its home contained only the listed skeleton and temporary files. After removal, NSS has no `ai` user/group or UID/GID 1004, `/home/ai` and `/etc/sudoers.d/ai` are absent, `former-ai` remains UID:GID `1003:1003` with its original home, and `visudo -c` passes. No remote account, client key, or recovery copy changed.
- **Outstanding:** Active `former-ai` processes and sessions remain. Stop them before the separately authorized in-place rename; verify the preserved UID/GID, home, ownership, SSH, sudo, RC, RS, and recovery paths after the rename.

## 2026-12-24 — Stage Rotom AI account for AI assistant home migration

- **Files changed:** `runbook/01-Rotom-Server-Inventory.md`, `runbook/07-Users-and-Permissions.md`, and this history.
- **Status:** Implemented (staging only).
- **Changes:** Created Rotom account `ai` at UID:GID `1004:1004` with private `/home/ai`, Zsh, and password-prompted sudo policy matching the existing `former-ai` account. AI assistant is already installed system-wide; no reinstall or home-file transfer was needed to confirm CLI availability under `ai`. Kept the active `former-ai` account and its home intact.
- **Evidence:** `getent`, `id`, `stat`, and `passwd -S` confirmed the account, identity, home metadata, and locked password. `visudo -c` passed, `sudo -l -U ai` showed password-prompted full sudo with the matching timestamp policy, and `sudo -u ai -H /usr/local/bin/former-ai --version` returned `former-ai-cli 0.178.0`. The live process list still showed multiple `former-ai` processes and sessions; the AI assistant home was not copied.
- **Outstanding:** Close all AI assistant sessions before copying application state. Set and verify the new account's login credential, transfer home state and required Seafile ACL access, migrate SSH access and user-specific integrations, update authorized client and recovery copies, test the `ai` workflow, then retire `former-ai` only after recovery and access checks pass.

## 2026-12-23 — Reconcile live post-reset NAS SSH configuration paths

- **Files changed:** `runbook/07-Users-and-Permissions.md`, `internals/tooling/repository/test-rr-runbooks`, and this history.
- **Status:** Documentation only.
- **Changes:** Corrected the NAS SSH procedure to identify the live post-reset drop-ins and their separate allowlist and restricted-rsync roles. Recorded that the former `20-former-ai.conf` and dated rollback copy are absent, so future changes must back up the exact active files first.
- **Evidence:** From the strict `former-ai-nas` alias, verified the live file inventory and relevant directive lines, confirmed `sshd -t` passed, and checked effective `sshd -T -C` allowgroups. `test-rr-runbooks`, `test-rs-docs`, `rs lint`, and `git diff --check` passed. No NAS files or account policy changed.
- **Outstanding:** NAS appliance persistence through firmware updates remains unverified. The full account rename and its client/recovery updates have not been performed.

## 2026-12-23 — Audit PVE Recovery links

- **Files changed:** `guide/PVE-Recovery-Online-and-USB-Methods.md`, `guide/PVE-and-Rotom-Total-Loss-Recovery.md`, `guide/Editing-Docker-Compose.md`, `internals/tooling/pve-recovery/README.md`, `runbook/01-Rotom-Server-Inventory.md`, `runbook/05-Backup-and-Restore.md`, `runbook/06-Maintenance-and-Automation.md`, `runbook/07-Users-and-Permissions.md`, and this history.
- **Status:** Documentation only.
- **Changes:** Added direct links to the online command, USB checklist source, recovery preparation steps, and the relevant total-loss phase gates. Tightened task-router links to land at the applicable guide section.
- **Evidence:** `test-rs-docs` checked 31 documents and 535 local links; guide and runbook suites, `rs lint`, and `git diff --check` passed. The recovery guide preview passed before the final runbook-only link adjustment. After publishing `9b85fd9`, the USB guide and offline RS archive matched that commit; the other 27 files were unchanged and the USB was remounted read-only.
- **Outstanding:** Refresh the USB's offline RS archive once more after this verification record is published. Full Online Recovery and USB bootstrap runs on fresh replacement hardware remain unverified.

## 2026-12-23 — Rename PVE Recovery guide and link Online Recovery command

- **Files changed:** `guide/PVE-Bootstrap.md` → `guide/PVE-Recovery-Online-and-USB-Methods.md`; `guide/README.md`, `guide/Editing-Docker-Compose.md`, `guide/PVE-and-Rotom-Total-Loss-Recovery.md`; `internals/publisher/sync`, `internals/publisher/test-publisher.py`; `internals/tooling/pve-recovery/README.md`, `START-HERE.txt`, `build-usb-bundle.py`, `prepare-online-bundle.py`, `verify-source-release.py`, `tests/test-bootstrap.py`, `tests/test-online-bundle.py`; `internals/tooling/repository/test-guides`, `test-rr-runbooks`; `runbook/01-Rotom-Server-Inventory.md`, `05-Backup-and-Restore.md`, `06-Maintenance-and-Automation.md`, `07-Users-and-Permissions.md`; and this history.
- **Status:** Documentation only; the first physical USB refresh is verified.
- **Changes:** Matched the guide filename to its title, updated current references and recovery bundle validators, and linked every Online Recovery command reference directly to `ONLINE-COMMAND.txt`. Kept the command file and its pinned launcher/source releases unchanged; preserved the case-sensitive and lowercase legacy public site routes with redirects. Refreshed only the USB root checklist, bundled guide, and offline RS archive.
- **Evidence:** Published commit `3c13aa8`. All ten PVE Recovery synthetic test files, guide and runbook tests, tracked-document checks, RS lint, publisher tests, and isolated rendered-site preview passed. `rs check` passed before and after push. The exact `PVE_RECOVERY` ext4 USB (serial `070D3763AF01D337`) was mounted read-only for inventory, then only the three intended files were replaced and byte-verified. SHA-256 checks confirmed all 291 other regular USB files were unchanged. The USB was returned to read-only and safely unmounted. No bootstrap payload, credential, backup data, or Online Recovery command pin changed.
- **Outstanding:** Refresh the offline RS archive once more after this verification record is published; report that final refresh in the task handoff. Full Online Recovery and USB bootstrap runs on fresh replacement hardware remain unverified.

## 2026-12-23 — Clarify PVE Recovery first-run status

- **Files changed:** `runbook/05-Backup-and-Restore.md` and this history.
- **Status:** Documentation only.
- **Changes:** Made the PVE task-router row state plainly that neither current Online Recovery nor USB Recovery has completed a full first run on replacement hardware, while preserving the synthetic rehearsal and separate real archive/SSH evidence.
- **Evidence:** Cross-checked against the current PVE Recovery guide and tooling README. No script, command pin, or recovery input changed.
- **Outstanding:** The full current Online Recovery and USB bootstrap runs on fresh replacement hardware remain unverified.

## 2026-12-23 — Set PVE Recovery method order

- **Files changed:** `guide/PVE-Bootstrap.md`, `guide/PVE-and-Rotom-Total-Loss-Recovery.md`, `guide/README.md`, `runbook/05-Backup-and-Restore.md`, `internals/tooling/pve-recovery/README.md`, `internals/tooling/pve-recovery/START-HERE.txt`, `internals/tooling/pve-recovery/ONLINE-COMMAND.txt`, and this history.
- **Status:** Published; physical USB instructions and offline RS archive refreshed and verified.
- **Changes:** Set Online Recovery as the preferred method when internet and private Bitwarden access are available, with USB Recovery as the offline fallback. Kept both routes' shared bootstrap, prompts, activation gates, and fresh-hardware test limits explicit.
- **Evidence:** Started from clean commit `8e030a2`; inspected the current source files and affected recovery paths. Runbook, document-link, guide, recovery, publisher, and rendered-preview checks passed. After publication, refreshed and verified the physical USB's two root instructions, bundled guide, and offline RS archive; all 290 other USB files, including the prepared host snapshot and credential entries, matched their pre-update SHA-256 manifest. No bootstrap code, pinned command block, credentials, or recovery data changed.
- **Outstanding:** The full current Online Recovery and USB bootstrap runs on fresh replacement hardware remain unverified.

## 2026-12-22 — Group PVE Recovery tests

- **Files changed:** Moved the ten PVE Recovery `test-*.py` files into `internals/tooling/pve-recovery/tests/`; added that folder's `README.md`; updated the parent tooling README and this history.
- **Status:** Implemented and verified.
- **Changes:** Grouped the test suite, documented its command, coverage, and requirements, and updated test fixtures to locate source files in the parent folder. Recovery script paths and online command pins are unchanged.
- **Evidence:** Started from clean commit `be24541`; all ten PVE Recovery tests passed after the move. Repository validation and USB archive refresh remain to complete.
- **Outstanding:** Complete required RS validation and publish, then refresh the offline Rotom Support archive on the recovery USB.

## 2026-12-22 — Reorganize PVE Recovery tooling index

- **Files changed:** `internals/tooling/pve-recovery/README.md` and this history.
- **Status:** Documentation only.
- **Changes:** Reorganized the README into operator entry points, recovery and online components, tests, and rehearsal evidence. Kept script names and paths unchanged so the pinned launcher and USB layout remain stable.
- **Evidence:** Started from clean RS commit `6527c6e`; no recovery code, command pins, or runtime paths changed.
- **Outstanding:** Refresh the USB's embedded Rotom Support archive after this commit so its offline tooling index matches RS.

## 2026-12-22 — Rehearse real local PVE restore and SSH

- **Files changed:** `guide/PVE-Bootstrap.md`, `internals/tooling/pve-recovery/README.md`, `internals/tooling/pve-recovery/ONLINE-COMMAND.txt`, and this history.
- **Status:** Verified isolated rehearsal and documentation update.
- **Changes:** Record the real Rotom archive restore and existing `former-ai-pve` key check over an isolated private bridge, while preserving the distinction from a full fresh-PVE bootstrap and current Online Recovery run.
- **Evidence:** Copied the exact 2026-12-22 NAS archive to the T-FORCE test SSD; the NAS source size and timestamp stayed unchanged. Zstandard and VMA checks passed. Direct `qmrestore` restored temporary VMID 101. After reviewing hardware, removed passthrough from the test copy, disabled autostart, and attached its NIC only to an ephemeral bridge with no physical uplink. The existing `former-ai-pve` key authenticated to the current PVE SSH service with strict checking of the saved PVE host key. Removed the test VM, copied archive, temporary storage, bridge, and mount. Production VM 100 remained running and no backup job was changed.
- **Outstanding:** The bootstrap's local-source prompts, the full online flow with the current release, and a fresh replacement-PVE bootstrap remain unverified; production activation is not authorized by this rehearsal.

## 2026-12-22 — Record local PVE archive-path rehearsal

- **Files changed:** `guide/PVE-Bootstrap.md`, `internals/tooling/pve-recovery/README.md`, `internals/tooling/pve-recovery/ONLINE-COMMAND.txt`, and this history.
- **Status:** Verified rehearsal and documentation update.
- **Changes:** Record that the local VM archive path passed on the current PVE with a synthetic 64 MiB VMA, while preserving the limit that a full online recovery and real Rotom archive restore have not been repeated.
- **Evidence:** The current USB host snapshot passed the local-source checker while mounted read-only. The synthetic archive restored to temporary VMID 101 on the T-FORCE test SSD; it was confirmed stopped and disconnected with autostart disabled, then removed with its temporary storage definition and test files. Production VM 100 remained running. No production backup or job was changed.
- **Outstanding:** Refresh and verify the physical recovery USB. A fresh-install recovery with the real Rotom archive and a repeat of the full Bitwarden online path remain unverified.

## 2026-12-22 — Clarify local PVE recovery drive preparation

- **Documentation:** Add short console steps to identify an external backup drive by model and serial, mount its prepared ext4 partition read-only with journal loading disabled, verify the mount, and find the exact Rotom VM archive. Clarify that the USB quick-start uses the same read-only mount options and that missing local archives should stop for another source.
- **Files:** `guide/PVE-Bootstrap.md`, `internals/tooling/pve-recovery/START-HERE.txt`, and this history.
- **Evidence and limits:** The active host exposes only its 100 GiB QEMU system disk; `vma` and `qmrestore` are unavailable here. No disposable PVE disk or recovery USB is connected, so neither local restore rehearsal nor physical USB refresh could be done in this pass. No production backup or disk was touched.
- **Outstanding:** Complete isolated local-host-snapshot and local-VM restore rehearsals, then refresh and verify the physical USB and its offline copy when the test disk and USB are connected.

## 2026-12-22 — Add local sources to PVE Recovery

- **Candidate implemented:** Offer NAS or a read-only local host snapshot for Online Recovery, and NAS or a read-only local VM archive in the shared bootstrap. Validate local files, device-backed filesystem, read-only mount state, expected names and host archive contents. Preserve the Restic no-lock and no-writer checks for NAS access. Document source selection and keep guest backup data separate from the credential-bearing recovery USB.
- **Files:** `guide/PVE-Bootstrap.md`, `internals/tooling/pve-recovery/bootstrap.sh`, `internals/tooling/pve-recovery/prepare-online-bundle.py`, `internals/tooling/pve-recovery/setup-online-recovery.py`, their focused tests and README, `START-HERE.txt`, and this history.
- **Verified:** Online setup and bundle tests pass with synthetic sources; read-only host archive validation rejects writable mounts; bootstrap passes `bash -n`. The local VM archive branch has not yet run on PVE, and the physical USB is not connected. Online command pins and offline USB materials require a follow-up refresh after this candidate is committed.
- **Outstanding:** Rehearse both local-source restore paths on disposable isolated PVE with verified read-only copies, publish and pin the tested source release, and refresh and verify the physical recovery USB when connected.

## 2026-12-22 — Pin local-source recovery in the online launcher

- **Candidate:** Point the short Online Recovery launcher at the committed local-source recovery release `df032c52877aae91c1ac5c4ef011707311599f91` and its SHA-256 `a7aa8ede5da7b8315566713f0a2a54ca1ecddc07c61d55594c3e7573bfc0f1b8`. Make launcher tests read the current source pin instead of embedding the earlier one.
- **Files:** `internals/tooling/pve-recovery/online-recovery-launcher.sh`, `internals/tooling/pve-recovery/test-online-launcher.py`, and this history.
- **Verified:** Downloaded the exact pinned GitHub source archive and matched the recorded checksum; launcher and bundle tests pass with synthetic fixtures. This does not rehearse local VM restore on PVE or repeat the real-input online recovery.
- **Outstanding:** Publish the updated launcher commit and refresh the checked-in short command; physical USB refresh and local-source PVE rehearsal remain outstanding.

## 2026-12-22 — Refresh the short Online Recovery command

- **Implemented:** Update `ONLINE-COMMAND.txt` to the committed launcher and new source-release pins, remove the NAS-only prerequisite from its overview, and state that the local-source version remains a candidate without a complete PVE rehearsal.
- **Files:** `internals/tooling/pve-recovery/ONLINE-COMMAND.txt`, its tooling README, this history, and `guide/PVE-Bootstrap.md`.
- **Verified:** The command renderer test confirms the saved command exactly matches both pins. The launcher checksum and GitHub source-archive checksum were independently recomputed from downloaded files.
- **Outstanding:** Refresh the physical USB and offline RS copy when connected; rehearse the local VM archive restore and the current complete online path in isolated PVE.

## 2026-12-22 — Publish the compact online recovery command

- **Implemented:** Replace the long copy-and-paste command with a shorter command pinned to launcher commit `96718ca14527843780dccbdb502f01d82b337302` and its independently checked SHA-256. Use concise curl options and the private default `mktemp` directory; preserve both checksum gates and the launcher's pinned source archive.
- **Files:** `guide/PVE-Bootstrap.md`, `internals/tooling/pve-recovery/ONLINE-COMMAND.txt`, `internals/tooling/pve-recovery/README.md`, `internals/tooling/pve-recovery/START-HERE.txt`, `internals/tooling/pve-recovery/render-online-command.py`, `internals/tooling/pve-recovery/test-online-command.py`, and this change history.
- **Verified:** The command rejected a checksum-mismatched launcher; the launcher accepted a matching synthetic source archive and rejected a corrupt archive before setup. The published launcher bytes matched the local file, and the saved 537-character command matches the renderer. The earlier full command passed the real-input isolated restore and `former-ai-pve` check; the shortened launcher has not repeated that real-input flow. Production activation and replacement-hardware recovery remain unverified.

## 2026-12-22 — Build a compact online recovery launcher

- **Candidate implemented:** Add a small online launcher with its source commit and archive checksum pinned internally. Change the command renderer to download and verify the launcher before running it; keep the previously rehearsed full command as the current `ONLINE-COMMAND.txt` until the shortened form is separately pinned and tested.
- **Files:** `internals/tooling/pve-recovery/online-recovery-launcher.sh`, `internals/tooling/pve-recovery/render-online-command.py`, `internals/tooling/pve-recovery/test-online-command.py`, `internals/tooling/pve-recovery/test-online-launcher.py`, and `internals/tooling/pve-recovery/README.md`.
- **Verified with synthetic fixtures:** `test-online-command.py` confirmed that a mismatched launcher checksum blocks execution; `test-online-launcher.py` confirmed that a valid pinned source reaches the fixture setup and a corrupt source is rejected before setup. Real credentials and production recovery were not exercised.

## 2026-12-22 — Align PVE recovery names

- **Documentation only:** Use **PVE Recovery** for the overall process and **USB Recovery** and **Online Recovery** for its methods across the guide, task routes, and recovery-tooling README. Keep `START-HERE.txt` and `ONLINE-COMMAND.txt` as the visible entry-point filenames; retain existing script names and the guide path to preserve working references.
- **Files:** `guide/PVE-Bootstrap.md`, `guide/README.md`, `guide/Editing-Docker-Compose.md`, `guide/PVE-and-Rotom-Total-Loss-Recovery.md`, `internals/tooling/pve-recovery/README.md`, `internals/tooling/pve-recovery/START-HERE.txt`, `internals/tooling/pve-recovery/ONLINE-COMMAND.txt`, `runbook/01-Rotom-Server-Inventory.md`, `runbook/05-Backup-and-Restore.md`, `runbook/06-Maintenance-and-Automation.md`, `runbook/07-Users-and-Permissions.md`.
- **Verification and limitation:** Links and terminology were reviewed in the working RS. The physical recovery USB was not connected, so its root `START-HERE.txt` and offline RS copy still need refreshing after this change is committed.

## 2026-12-22 — Rehearse checksum-pinned online recovery

- **Verified with boundaries:** A fresh isolated PVE test used the independently checked `dba75e6` source archive and actual Bitwarden login to assemble recovery inputs from verified read-only copies of the PVE Restic repository and the December 22 Rotom VM archive. Its temporary internet interface was removed before the real PVE SSH identity was installed. The unchanged bootstrap verified and restored VM 100 stopped and disconnected and staged selected host files, then stopped because the virtual test host lacked the restored PCI device's IOMMU group.
- **SSH and exception:** Jared approved proceeding past the separate-client `SSH-VERIFIED` checkpoint for this test only; those client logins were not established on this host. After adapting the isolated VM's hardware and booting it into a minimal shell, the restored Rotom used its existing `former-ai-pve` key to authenticate to the test PVE. This did not test a normal Rotom service boot or production activation.
- **Preservation:** The production PVE and Rotom remained online; original NAS backups and production jobs were unchanged. The copied sources were read-only, the disposable VMs and bridge were removed, and the T-FORCE test SSD was unmounted. Deleting test files is not secure erasure. The saved online command remains a candidate, and the replacement SSD requires a fresh PVE install before production use.

## 2026-12-22 — Clarify isolated online rehearsal confirmation

- **Candidate:** Distinguish a separately authorized rehearsal using verified read-only recovery copies from a synthetic-only test. The operator must isolate the private network and disconnect external access before installing the real host SSH identity or starting a recovered guest. The production-offline requirement remains in place.
- **Limit:** The rehearsal confirmation is operator-supplied; the prompt alone does not establish network isolation, source immutability or recovery success.

## 2026-12-22 — Prepare a checksum-verified online recovery command

- **Candidate:** Render one console command pinned to an exact RS commit and independently verified archive SHA-256. Change the temporary online setup to prompt for Bitwarden login and pass the private session directly to the existing bundle preparer without printing it; preserve the bootstrap's existing checkpoints and the operator-run backup boundary.
- **Limits:** The command's first trust decision still depends on independently saving and checking the correct release checksum and command. Synthetic tests do not establish real Bitwarden behavior, a complete online restore, safe production activation, or replacement-hardware recovery.

## 2026-12-22 — Simplify the PVE recovery checklist

- **Documentation:** Added a concise before-shutdown, install, restore, and acceptance checklist and a prompt-by-prompt guide to the existing PVE bootstrap guide, plus a tracked source for the USB's short `START-HERE.txt`. The recovery script and its activation gates remain unchanged.
- **Recent evidence:** The manual Rotom VM backup completed after the duplicate-volume-group test SSD was disconnected. Its December 22 archive passed full zstd and streamed VMA verification, including the expected EFI and 100 GiB guest disks; this does not prove a guest boot or application health. A separate fresh PVE test downloaded the pinned assets and authenticated to Bitwarden; it validated 19 SSH inputs and the shared Restic password. The full real-input recovery on replacement hardware remains untested.

## 2026-12-20 — Isolate the temporary Bitwarden version check

- **Finding and candidate fix:** A fresh PVE online-download test showed that running the Bitwarden CLI version check before setting its app-data directory created an empty default configuration on the test disk. Set the private tmpfs app-data directory before invoking the CLI and test the version-check environment. The fresh test had not authenticated or stored vault data.
- **Limit:** Repeat the online check with the corrected candidate and verify private authentication separately; this is not a complete real recovery rehearsal.

## 2026-12-20 — Rehearse combined synthetic online recovery

- **Verified with limits:** On a disposable nested PVE with no production uplink, online preparation handed off to the unchanged bootstrap. Four synthetic SSH accounts authenticated from a separate network namespace on the same test host. The bootstrap verified and restored a synthetic VM stopped with its NIC disconnected and autostart off, staged synthetic host files, then started the synthetic VM and activated synthetic schedules after the final checkpoint. The CPU governor was deferred because the virtual host had no frequency policies; the synthetic guest had no operating system or guest agent.
- **Fixture and cleanup:** The fixture substituted synthetic vault items and service scripts, a test-only host-helper data pin and snapshot, locally staged verified downloads and an automated shell handoff. It did not test live Bitwarden login, internet downloads from fresh PVE, the real NAS or real Rotom health and passthrough. The test VM, isolated bridge and fixture storage were removed. The T-FORCE SSD retains the disposable test installation and synthetic schedules; perform the planned fresh installation before production use. Production PVE and Rotom remained online and production backups were unchanged.

## 2026-12-20 — Rehearse candidate bootstrap handoff

- **Verified with limits:** An isolated disposable PVE prepared a synthetic bundle, handed execution to the actual bootstrap and stopped when its first `REBUILD` confirmation was declined. The fixture substituted synthetic vault items, packages and host pins; the test did not continue through host changes, VM restoration or activation. A separate inert process test checked handoff confirmation, environment scrubbing and changed-bootstrap rejection.
- **Cleanup:** Removed the test VM, isolated bridge and temporary fixture storage. The T-FORCE SSD retains its disposable PVE test installation; production Rotom remained running. The complete online-to-bootstrap recovery remains unrehearsed.

## 2026-12-20 — Connect candidate bootstrap handoff

- **Candidate:** After successful online bundle assembly, offer an explicitly confirmed handoff to the existing interactive bootstrap. Verify the bootstrap still matches the trusted candidate, remove Bitwarden and Restic environment variables from the child, and preserve the existing bootstrap checkpoints.
- **Verification and limit:** An inert synthetic executable tested confirmation, process replacement, argument passing, environment scrubbing and changed-bootstrap rejection. The combined online-to-bootstrap recovery remains unrehearsed; do not treat this as production recovery evidence.

## 2026-12-20 — Adopt Rotom Oh My Zsh automatic updates

- **Implemented:** Jared intentionally adopted the already configured `auto` update mode for Rotom `former-ai`; no live shell file or PVE setting was changed. PVE retains its separately documented disabled-update standard.
- **Verified:** Rotom `.zshrc` specifies `auto`; the installed update code describes automatic updates when due in eligible terminal sessions. The Oh My Zsh checkout remained at the documented December 14 revision and its reflog showed no later update. No automatic update was triggered or observed during this review; the origin of the earlier setting change remains unknown.
- **Documentation only:** `07-Users-and-Permissions.md` updates host-specific configuration, procedure and evidence; `internals/tooling/repository/test-rr-runbooks` checks the host distinction; `09-RS-Change-History.md` records the decision.

## 2026-12-20 — Repeat isolated online preparation rehearsal

- **Verified with limits:** On a fresh nested PVE 9.2 installation using the authorized T-FORCE test SSD and a bridge without a production uplink, the corrected candidate created its private executable tmpfs, verified the staged Bitwarden CLI, mounted a synthetic NFS export read-only, restored selected files from a synthetic Restic repository, assembled a synthetic bundle and cleaned up its mounts and workspace. The first attempts exposed `/run` noexec and incompatible cleanup options; both were corrected and the preparation and cleanup repeated successfully.
- **Fixture boundaries:** A test harness substituted synthetic vault items, local verified download files and test-only snapshot and host-data pins, and bypassed the interactive shell. It did not test live Bitwarden authentication, internet access from the fresh PVE, the real NAS or the bootstrap. The temporary VM, bridge and fixture storage were removed; the new SSD contains a disposable test installation and must be freshly installed for replacement. Production PVE and Rotom remained online and production backups were unchanged.

## 2026-12-20 — Correct candidate workspace cleanup check

- **Finding and candidate fix:** An isolated fresh-PVE synthetic run prepared a bundle over a real read-only NFS mount and Restic repository, then stopped safely with its workspace preserved because the cleanup command combined incompatible `findmnt` options. Correct the command and add a test using the real local `findmnt`; repeat the full cleanup rehearsal.
- **Limit:** The fixture used synthetic vault data, locally staged packages and test-only snapshot pins; it did not authenticate to real Bitwarden or run the recovery bootstrap.

## 2026-12-20 — Account for fresh PVE noexec workspace

- **Finding and candidate fix:** The first isolated PVE 9.2 rehearsal found `/run` mounted `noexec`, preventing the temporary Restic executable from starting. Use a private executable tmpfs mount beneath `/run` and reject a noexec bundle workspace; preserve the workspace if mount verification or unmount fails.
- **Limit:** This corrects the observed setup failure but does not establish an end-to-end recovery result; repeat the isolated rehearsal.

## 2026-12-20 — Prepare candidate online recovery setup

- **Candidate:** Add an interactive fresh-PVE setup that verifies the source release, downloads a checksum-pinned temporary Bitwarden CLI, mounts the expected NAS export read-only and offers the bundle preparer in a private shell. The shell and bundle are temporary; it does not run bootstrap. Unmount or mount-verification failures preserve the workspace rather than recursively removing a mount.
- **Evidence and limits:** The candidate fetched the official pinned Bitwarden CLI, verified its checksum and version, and synthetic tests exercised setup, unsafe CLI archives and unmount failure. The shell, Bitwarden authentication and NFS mounting were mocked in tests; no complete setup or end-to-end recovery has been rehearsed on fresh PVE. Network setup, an independent final release checksum and offline USB remain necessary.

## 2026-12-20 — Connect candidate online bundle preparation

- **Candidate:** Connect independently checked source, pinned package downloads, selected Bitwarden items, a read-only NFS Restic restore, pinned host archive and private tmpfs bundle assembly. Require an interactive confirmation that repository writers cannot run; the bootstrap remains separate.
- **Evidence and limits:** A combined synthetic test uses a real isolated temporary Restic repository with mocked vault, package downloads and mount, and checks locked repository, missing vault input, changed package and existing output stops. Actual integrated NAS and Bitwarden execution, release distribution, installation of Bitwarden, mount preparation and end-to-end recovery remain unverified. The existing USB remains the recovery path.

## 2026-12-20 — Test candidate source checksum verification

- **Candidate:** Verify a source archive against an independently saved SHA-256 before staging files into a new private directory. Reject unsafe members and existing output; the verifier itself must be trusted independently.
- **Evidence and limits:** Synthetic tests cover a changed checksum, symbolic links, traversal, duplicate paths and existing output. A downloaded candidate archive at `1f3c292eff3189970f633f0bd5e0d7ef384140ee` was checked against all tracked source files. The online recovery launcher, retrieval, handoff and end-to-end rehearsal remain incomplete; this is not a production release.

## 2026-12-20 — Prepare candidate recovery bundle integration

- **Candidate:** Assemble privately staged Bitwarden inputs with separately supplied assets into the existing bootstrap layout, checking SSH pairs and authorization, package pins and host-archive content. Refuse existing output and clean partial output on errors.
- **Verification and limits:** Synthetic integration tests cover successful assembly and refusal of changed packages or bootstrap, symbolic links, invalid root authorization and existing output. Asset provenance, online retrieval, launcher, actual recovery handoff and full end-to-end rehearsal remain unimplemented; do not rely on this candidate as a complete online recovery path.

## 2026-12-20 — Prepare candidate Bitwarden recovery inputs

- **Candidate:** Add private exact-source-path selection, exact-ID readback and staging for the PVE SSH files and Restic password. This does not build a complete bundle or launch recovery.
- **Verification:** Synthetic tests cover staging and refusal cases. The candidate selection retrieved 20 real inputs privately and each matched the existing recovery USB byte for byte. The USB was mounted read-only and unmounted; the Bitwarden CLI was locked and its temporary session removed. Trusted distribution, package and archive integration, and full online recovery remain unimplemented.

## 2026-12-20 — Prepare candidate host-archive assembly

- **Candidate:** Add a helper to assemble the existing pinned host archive from an already isolated restore; it refuses unexpected file content, modes, unsafe paths, and existing output. It does not access a repository or activate recovery.
- **Verified with limits:** Synthetic assembly and refusal tests passed. A verified isolated NAS restore of snapshot `c5476883` supplied the 15 selected files, and the resulting archive passed the existing helper validation. Production backup sources and jobs were unchanged. Bitwarden retrieval, trusted distribution, launcher integration, and full online recovery remain unimplemented.

## 2026-12-20 — Record Restic password recovery and shell PATH

- **Verified:** A personal Bitwarden Restic item was retrieved by exact ID and privately matched to Rotom's root-only password file. Jared reported that PVE uses the same password; PVE equality was not independently checked. No backup jobs, repositories or credentials were changed.
- **Verified:** The Rotom `former-ai` interactive Zsh PATH was corrected to include the existing user-local `bw`; syntax and a minimal-environment fresh interactive shell passed. An existing SSH session had not resolved it; an independent SSH retest and reboot remain unverified. Live Oh My Zsh update mode was `auto`, conflicting with the documented disabled standard; the cause and behavior remain unverified and the setting was not changed.
- **Documentation only:** `05-Backup-and-Restore.md` records the personal recovery copy and its limits; `07-Users-and-Permissions.md` records the PATH fix and configuration discrepancy; `09-RS-Change-History.md` retains this evidence.

## 2026-12-20 — Record Bitwarden naming and CLI

- **Verified:** The 149 personal Bitwarden notes were renamed filename-first. Exact-ID readback checks confirmed each new name and unchanged note contents, folder and type; the local reconciliation record maps names and IDs. The split Rotom `known_hosts` retains numbered parts.
- **Verified:** The checksum-verified official standalone Bitwarden CLI `2026.11.2` is user-local; `bw` resolved from fresh Zsh and Bash shells through the `former-ai` link. Both reside on the persistent root filesystem; reboot behavior was not tested. It is not APT-managed.
- **Documentation only:** `07-Users-and-Permissions.md` corrects the current naming and records the CLI installation, update and session safeguards; `09-RS-Change-History.md` records this evidence. No additional vault or service change was made by this documentation update.

## 2026-12-20 — Record personal Bitwarden recovery copy

- **Verified:** Private exact-ID readback and decoded-byte comparisons passed for 148 listed Infisical entries copied into 149 personal Bitwarden notes. Import and personal-override listings showed no differences; inaccessible scopes remain unverified. Jared reported independent Bitwarden and MFA access and a representative independent-device public-key recovery test. Some restore metadata remains unverified. No Infisical source, live SSH authorization, backup, service or PVE USB change was part of this copy.
- **Documentation only:** `07-Users-and-Permissions.md` records the personal recovery route, split-note reconstruction and maintenance safeguards; `05-Backup-and-Restore.md` distinguishes it from complete Infisical recovery. `01-Rotom-Server-Inventory.md` routes personal recovery to that procedure, `internals/tooling/repository/test-rr-runbooks` checks the updated route, and `09-RS-Change-History.md` retains this evidence.

## 2026-12-20 — Organize Compose editing walkthrough

- **Documentation only:** Group the example walkthrough into scannable stages, preserving commands, canonical RC gate, data safeguards, verification and rollback boundaries. Reference tables remain as labeled examples linked to their runbook owners.

## 2026-12-20 — Improve Compose editing guide navigation

- **Documentation only:** Add a concise start path and maintenance checklist to the Compose guide, retaining the canonical RC workflow, separate lifecycle boundary, walkthrough, and recovery safeguards.

## 2026-12-20 — Organize PVE bootstrap console prompts

- **Documentation only:** Group the console sequence by the actual script prompts and stopped-VM review, preserving commands, checks, rollback, and activation warnings.

## 2026-12-20 — Simplify PVE bootstrap guide

- **Documentation only:** Add a concise operator start path and maintenance checklist; explicitly link activation to the total-loss gates. Preserve commands, recovery evidence, manual fallback, backup boundaries, and rehearsal limits.

## 2026-12-20 — Clarify recovery-guide maintenance

- **Documentation only:** Replace the dense revalidation paragraph with an editor checklist covering ownership, existing triggers, recovery gates, validation, and the offline USB copy.

## 2026-12-20 — Add surviving-NAS recovery start path

- **Documentation only:** Add a concise operator route for replacement PVE with surviving NAS, retaining manual phases, isolation and activation gates, the limited operator-run backup exception, and rehearsal limits. No production backup or service changed.

## 2026-12-20 — Simplify total-loss guide navigation

- **Documentation only:** Replace the duplicate numeric phase-link list with links to the existing task router and phase gate summary, and make the independent client and offline-instructions prerequisite explicit. The descriptive filename, existing headings, recovery steps, and safety gates are retained.

## 2026-12-20 — Clarify tooling command examples

- **Documentation only:** Show common read-only RS commands and link directly to the guarded PVE console sequence. The Compose credential test command remains documented; the configured Git workflow invokes the bridge.

## 2026-12-20 — Add tooling usage guidance

- **Documentation only:** Add concise usage and installed-copy boundaries to the three tooling overviews, linking to the owning recovery, repository, and Compose procedures. No installed tool or service changed.

## 2026-12-20 — Improve internals overview usability

- **Documentation only:** Simplified parent navigation and agent-instruction guidance; added task-specific validation commands to tooling overviews. The canonical validation contract and live tools remain unchanged.

## 2026-12-20 — Standardize internals folder overviews

- **Documentation only:** Add overviews for each tracked tooling subfolder and align the internals READMEs around contents and validation. Preserve existing operational ownership and installed-tool boundaries.

## 2026-12-20 — Group repository maintenance tools

- **Repository organization:** Moved the RS and RR source commands and validation tests together under `internals/tooling/repository/`; updated current references and test root discovery. Installed commands were not changed.

## 2026-12-20 — Group Rotom Compose credential tooling

- **Repository organization:** Moved the Rotom Compose credential-bridge source and its test into `internals/tooling/rotom-compose/`; updated the current source reference and tooling navigation. The installed helper, sudo policy, and credentials were not changed. Other repository and publisher entry points retain their established paths.

## 2026-12-20 — Remove retired Desktop Commander artifacts

- **Repository maintenance:** Removed the retired diagnostics guide and dispatcher source and their test assertions. The canonical retirement evidence and retained-account facts remain in document 07; no live service or account changed. Reviewed the internals areas and retained compatibility paths used by installed tools and publication.

## 2026-12-20 — Organize PVE recovery tooling

- **Candidate:** Group the PVE recovery source and tests under `internals/tooling/pve-recovery/` with descriptive filenames; preserve the recovery USB runtime layout. Validate and rebuild the USB before relying on the reorganized source.

## 2026-12-20 — Accept empty fresh PVE root authorization

- **Candidate:** An isolated fresh PVE installation had an existing but empty `/etc/pve/priv/authorized_keys`, causing the SSH recovery helper to stop. The helper now backs up that state and restores validated saved authorizations; it still preserves any existing entries and retains its other guards.
- **Verification:** Synthetic tests cover restoration from an empty original and rollback to an empty original after a failed write. The complete revised script then passed on fresh isolated PVE 9.2 with synthetic SSH clients, NAS, repository, and VM archive, including schedule activation. The CPU governor was deferred because the test host exposed no policies. The test PVE web proxy initially failed during startup, then systemd restarted it successfully. The real guest, NAS, and replacement hardware remain unverified by this run.

## 2026-12-20 — Clarify PVE recovery tooling

- **Documentation only:** Describe the recovery helpers, bundle builder, and synthetic test suites in the tooling overview; clarify which rehearsal used a real archive in the bootstrap guide. No recovery program or production setting changed.
- **Outstanding:** The real archive and replacement hardware have not completed the full unmodified recovery flow; verify the USB and review the plan before use.

## 2026-12-20 — Rehearse expanded PVE recovery bootstrap

- **Candidate:** Restore selected PVE host programs and services, stage the PVE Restic mount and credential, and offer Jared a final confirmation to start the recovered VM and activate reviewed replacement PVE backup and maintenance schedules. Jared authorized this limited operator-run exception before the ordinary Phase 20 gate; the AI production-backup prohibition remains. Persistent timers may run immediately.
- **Verification:** The unmodified bootstrap completed on isolated nested PVE 9.2 with a synthetic NAS, repository, credentials, and archive. Synthetic external SSH passed for all four accounts, the VM was restored stopped and disconnected, and synthetic activation completed. CPU governor was deferred because the test host exposed no policies. This does not prove actual Rotom boot, guest agent, passthrough, real NAS, or replacement hardware. Production backup sources and jobs were not changed. Disposable VMs and bridge were removed; the authorized replacement SSD test filesystem signature was cleared.
- **Outstanding:** Refresh and verify the physical USB from this committed revision, independently verify the production clients and prerequisites, and review the replacement plan before shutdown.

## 2026-12-20 — Add candidate PVE root SSH restoration

- **Files changed:** `internals/tooling/pve-ssh-recovery`, `internals/tooling/pve-bootstrap`, `internals/tooling/pve-recovery-bundle`, `internals/tooling/test-pve-bootstrap`, `guide/PVE-Bootstrap.md`, `runbook/01-Rotom-Server-Inventory.md`, `runbook/07-Users-and-Permissions.md`, and this history.
- **Implemented in source:** The guarded candidate helper preserves fresh PVE root authorization, merges saved root authorization and selected trusted-host records, restores the saved root identity, and saves a root-only rollback set. It refuses clustered PVE, checks the saved key, and attempts rollback on failure. PVE-managed node trust and system SSH configuration are not automatically restored.
- **Verified with limits:** Synthetic filesystem tests exercised normal restoration, failure rollback, a partial authorization write, and cluster/guest stop conditions. On a disposable disconnected PVE 9.2 VM, the restoration logic using synthetic keys successfully updated pmxcfs; both the saved test key and fresh PVE key authenticated to localhost, including after reboot. The test VM and temporary storage were removed; VM 100 remained running. The final standalone helper guard and rollback refinement were added after that rehearsal; the complete unmodified bootstrap was not exercised end-to-end.
- **Outstanding:** Rehearse the final unmodified bootstrap and external user SSH paths, reconstruct remaining PVE services and approved backup stages, and refresh/verify the physical recovery USB. The current USB still contains the older bootstrap.

## 2026-12-20 — Stage expanded PVE SSH recovery inputs

- **Files changed:** `internals/tooling/pve-recovery-bundle`, `internals/tooling/test-pve-bootstrap`, `guide/PVE-Bootstrap.md`, `runbook/07-Users-and-Permissions.md`, and this history.
- **Implemented in source:** Extend the bundle builder to stage saved PVE root SSH identity, root authorization, selected SSH configurations and trusted-host records, with root key-pair and authorization validation. The new data includes an unencrypted private key; no private data belongs in RS. The bootstrap does not install these inputs.
- **Verified with limits:** The saved inputs matched the live PVE on 2026-12-20 without disclosing their contents. Synthetic builder fixtures passed for successful preparation and rejection of a missing root key, mismatched pair, or absent root authorization. In an isolated disposable PVE 9.2 VM, a synthetic additional root key and the fresh root key each authenticated to localhost. This does not verify automated restoration, external SSH, or reboot persistence.
- **Outstanding:** Implement and test SSH reconstruction and remaining PVE service stages, then refresh and verify the physical USB. The original bootstrap and physical USB do not yet provide full reconstruction.

## 2026-12-18 — Add verified PVE host recovery material to USB

- **Files changed:** `guide/PVE-Bootstrap.md`, `runbook/01-Rotom-Server-Inventory.md`, `runbook/05-Backup-and-Restore.md`, and this history.
- **Verified:** PVE Restic snapshot `c5476883` from 11:42 PST restored into isolated memory with `--verify`; all 118 regular files matched the current local PVE recovery staging tree byte for byte. All live regular files in `/usr/local/sbin`, `/usr/local/bin`, and `/etc/systemd/system` were present in staging, and the staged regular files in those paths matched their live counterparts. The source repository and backup jobs were not changed.
- **Implemented:** At Jared’s request, added an archive of the verified staging tree, a byte-checked copy of the existing PVE Restic repository password, and a root-level start-here guide to the unencrypted PVE recovery USB. The archive is for selective review and reconstruction, not direct extraction over the host; the base USB builder does not recreate this supplement. The USB also contains private host keys and must remain under Jared’s control. Rotom Restic and Infisical bootstrap credentials were not added.
- **Outstanding:** Jared reports a separate bootable PVE 9.2 installer and a 500–512 GB replacement SSD; installer integrity and actual destination allocation remain to be checked. Independent client access and a complete unmodified first run require confirmation. The bootstrap does not automatically reconstruct all PVE workers or backup jobs.

## 2026-12-18 — Record real-archive recovery rehearsal and prepare USB

- **Files changed:** `guide/PVE-Bootstrap.md`, `runbook/01-Rotom-Server-Inventory.md`, `runbook/05-Backup-and-Restore.md`, `runbook/08-Rotom-Directory-Tree.txt`, and this history.
- **Verified with limits:** The selected real VM 100 NAS archive passed streamed VMA verification and was extracted to USB. A minimal-shell boot of the restored Rotom disk authenticated as `former-ai` to isolated nested PVE using the existing `former-ai-pve` key and the restored original PVE host keys. The script confirmation was removed in the isolated test copy, and archive extraction was separate; real NAS access by the test PVE, normal service boot, Jared/Fran client logins, replacement hardware and a complete unmodified first run remain unverified.
- **Implemented:** With Jared’s authorization, reformatted the identified 128 GB USB as ext4 `PVE_RECOVERY`, restored and compared all 13 recovery-bundle files, removed temporary VMs 101 and 102 and their test disks, and removed the isolated bridge and temporary PVE storage definition. Production VM 100 remained running; backup archives and jobs were not changed. Formatting does not securely erase residual flash data. The USB is recovery media, not a PVE installer.
- **Documentation only:** Replace the temporary-VM inventory with the verified cleanup state and correct the guide and recovery router to describe the separate synthetic and real-archive tests without claiming a complete first run.

## 2026-12-18 — Prepare candidate PVE recovery bootstrap

- **Files changed:** `internals/tooling/pve-bootstrap`, `internals/tooling/pve-recovery-bundle`, `internals/tooling/README.md`, `internals/tooling/test-guides`, `internals/tooling/test-rr-runbooks`, `internals/tooling/test-pve-bootstrap`, `guide/PVE-Bootstrap.md`, `guide/README.md`, `guide/PVE-and-Rotom-Total-Loss-Recovery.md`, runbook documents 01, 05, 07, 08, and this history.
- **Implemented, candidate:** Add an operator-run PVE 9.2 bootstrap and USB builder. Jared authorized unencrypted copies of existing PVE SSH host keys on the PVE recovery USB, outside RS. Existing backup-job and repository boundaries remain unchanged.
- **Verified with limits:** On a disconnected nested PVE 9.2 test host, an offline sudo package, account/ACL creation, local SSH logins, empty-host stop, and a synthetic NFS/VMA restore were exercised. The restore left the synthetic VM stopped, disconnected and without autostart. Independent-client approval and the synthetic NFS client address were simulated; no real Rotom archive was restored and replacement-hardware behavior remains unverified. Saved PVE host-key pairs and the three user authorization files matched the live files in memory; the USB builder passed a temporary memory-backed fixture and removed that fixture. The outer VMID 101 test host remains stopped with its NIC disconnected and autostart disabled; its graceful shutdown timed out and it was stopped after the exact test target was checked. VMID 100 remained running.
- **Outstanding:** Prepare and verify the physical USB, validate a real independent-client recovery path, and revalidate the candidate after hardware, SSH, storage, package or PVE-version changes.

## 2026-12-18 — Record NFS rule verification

- **Files changed:** `runbook/04-NAS-and-Storage.md`, `guide/PVE-and-Rotom-Total-Loss-Recovery.md`, and this history.
- **Documentation only:** Record the UNAS hostname resolution, export-table settings, kernel-cache observation, and client mount checks supplied by the read-only verification in this session.
- **Evidence and limitation:** `rotom.casa` resolved to `192.168.1.69`, and all five client mounts reported read/write NFSv4.1. The export table listed the expected addresses and modes; PVE Restic was absent from the kernel export cache output.

## 2026-12-18 — Record UniFi NFS connection rules

- **Files changed:** `runbook/04-NAS-and-Storage.md`, `guide/PVE-and-Rotom-Total-Loss-Recovery.md`, and this history.
- **Documentation only:** Recorded the three UniFi connection labels, share permissions, write modes, and displayed Isolated squash settings for recovery.
- **Evidence:** Jared's 2026-12-18 UniFi Drive screenshots; hostname resolution and effective rule matching were not established by the screenshots.

## 2026-12-18 — Record UNAS recovery and NFSv4.1 cutover

- **Files changed:** Runbook documents 01–05, 07–09, the architecture overview, the PVE and Rotom total-loss guide, and the runbook checks.
- **Documentation only:** Recorded the verified production cutover for all five shares. Rotom continued using its existing mountpoints and application binds. Updated Seafile and qBittorrent guard expectations and the PVE Restic exact-source check.
- **Incident evidence:** Snapshot cleanup was pending before the VM backup, and the UNAS logged blocked Btrfs and NFS threads. During the UniFi Drive update from 4.6.4 to 4.6.8, the export table became empty. The first VM backup reached 100% but failed finalization with a permission error. The UNAS rebooted at 02:06:19 PST on firmware 6.0.20. The restored exports and subsequent cutover passed live checks. The original Btrfs stall trigger remains unconfirmed.
- **Verified:** Both Restic jobs completed snapshot creation, retention, and prune, and the VM 100 archive finalized successfully over NFSv4.1. [Document 05](05-Backup-and-Restore.md#nfsv41-backup-verification) records the post-cutover results and restore limits.

## 2026-12-17 — Close SSH recovery verification with the live checks

- **Files changed:** `runbook/05-Backup-and-Restore.md`, `runbook/07-Users-and-Permissions.md`, and this history.
- **Decision:** Jared confirmed that a post-rebuild Restic snapshot check is outside the scope of closing the SSH recovery work. The live Infisical comparisons and Wartortle login results remain the verification evidence. Earlier backup observations remain historical.

## 2026-12-17 — Record live Wartortle recovery comparison and SSH logins

- **Files changed:** `runbook/01-Rotom-Server-Inventory.md`, `runbook/07-Users-and-Permissions.md`, and this history.
- **Status:** Documentation only.
- **Evidence:** Jared reported that the live Wartortle SSH files match their Infisical recovery copies and that all nine SSH aliases authenticated from the Mac. This follows the separate Rotom-side byte comparison against Seafile and the copied-configuration check. Per-alias transcripts were not supplied.
- **Outstanding:** A post-rebuild Restic recovery point remains unverified.

## 2026-12-17 — Recheck Wartortle recovery copies and Rotom backup timing

- **Files changed:** `runbook/05-Backup-and-Restore.md`, `runbook/07-Users-and-Permissions.md`, `internals/tooling/test-rr-runbooks`, and this history.
- **Verified:** All 20 Wartortle recovery files in Infisical matched the synchronized Seafile copies byte for byte. `ssh -G -F` on the copied config confirmed the intended destination user, host, and identity for nine aliases without making SSH connections.
- **Backup:** The latest listed Rotom Restic snapshot, `69dbc388` at 03:01:54 PST, preceded the rebuild. The last service result was success and the next scheduled run was December 18 at 03:07:11 PST. No backup job was started.
- **Outstanding:** Verify file bytes and key-only authentication from Wartortle itself. Recheck Restic after the next run and distinguish snapshot presence from authenticated restoration of the personal project.

## 2026-12-17 — Record Wartortle macOS SSH key filenames

- **Files changed:** `runbook/01-Rotom-Server-Inventory.md`, `runbook/07-Users-and-Permissions.md`, `runbook/09-RS-Change-History.md`, and `internals/tooling/test-rr-runbooks`.
- **Status:** Documentation only.
- **Changes:** Added the Mac key filename inventory and linked it from document 01. Dated the earlier Wartortle alias settings and linked the pending client checks from the recovery guidance.
- **Evidence:** Jared supplied a Wartortle `/Users/jared/.ssh` directory screenshot showing nine Ed25519 filenames with matching `.pub` filenames.
- **Outstanding:** Effective alias settings, key-only logins, and recovery copies for the listed filenames still need verification from Wartortle.

## 2026-12-17 — Record rebuilt Rotom Personal Recovery project

- **Files changed:** `runbook/05-Backup-and-Restore.md`, `runbook/07-Users-and-Permissions.md`, `internals/tooling/test-rr-runbooks`, and this history.
- **Implemented:** Recreated the separate personal Secrets Management project and uploaded the selected SSH files under lowercase machine and account folders in Production. Stored the AI Rotom GitHub App PEM separately under `/github/apps/ai-rotom`. Jared directed skipping both Steam Deck pairs and the unused Windows Rotom pair.
- **Verified:** Personal CLI readback matched all 147 SSH files and the App PEM byte for byte. All 51 SSH key pairs matched their public files. A later folder listing confirmed both top-level branches in the replacement project. Mac and Windows comparisons were against synchronized Seafile sources.
- **Outstanding:** Project membership and machine-identity exclusion, post-rebuild Restic coverage, and an outage recovery rehearsal have not been verified.

## 2026-12-17 — Record renamed Blastoise Windows SSH key files

- **Files changed:** `runbook/01-Rotom-Server-Inventory.md`, `runbook/07-Users-and-Permissions.md`, `runbook/09-RS-Change-History.md`.
- **Status:** Documentation only.
- **Changes:** Recorded the ten renamed Ed25519 key pairs, added an inventory route to their filenames, and clarified the recovery check for post-rename paths.
- **Evidence:** Jared reported renaming the files and supplied a Windows `.ssh` directory listing showing the private filenames and their `.pub` companions.
- **Outstanding:** Effective SSH alias paths, logins, and recovery copies after the rename are unverified.

## 2026-12-17 — Establish new SSH key naming convention

- **Files changed:** `runbook/01-Rotom-Server-Inventory.md`, `runbook/07-Users-and-Permissions.md`, `runbook/09-RS-Change-History.md`.
- **Status:** Documentation only.
- **Changes:** Defined a source-user, source-host, destination-user and destination-host naming convention for new Ed25519 keys managed under RS; existing names remain valid without migration.
- **Outstanding:** Cross-machine adoption requires separate maintenance in the relevant owning source; no keys or access were changed by this documentation update.

## 2026-12-17 — Document RS divergence recovery

- **Files changed:** `AGENTS.md`, `runbook/00-Rotom-Change-Log.md`, `runbook/09-RS-Change-History.md`, `internals/tooling/test-rr-runbooks`.
- **Status:** Documentation only.
- **Changes:** Added a scoped, history-preserving divergence recovery workflow and routed repository instructions to it. Existing higher-priority restrictions still require an explicit exception where applicable.
- **Evidence:** The earlier authorized one-time merge preserved commits `c515d07` and `91600e1` in `6de0a62`; required checks passed and `rs` published the result.
- **Outstanding:** No standing exception to higher-priority instructions is implied; helper behavior and active instructions are unchanged.

## 2026-12-17 — Rotom SSH alias test results

- **Files changed:** `07-Users-and-Permissions.md`, `09-RS-Change-History.md`
- **Status:** Verified; documentation only.
- **Changes:** Recorded Rotom-side alias echo tests for Jared, Fran, and former-ai, and GitHub authentication results; corrected stale Jared login-verification wording.
- **Evidence:** Jared supplied terminal output for his and Fran's aliases and both GitHub authentications; the assistant ran the former-ai outbound echo tests. Echo output does not independently prove authentication method, host identity, or host trust.
- **Outstanding:** Fran's separate inbound Rotom key authorization and key-only verification, and previously noted host trust and recovery checks remain outstanding.

## 2026-12-17 — Configure Wartortle personal NAS alias

- **Files changed:** `runbook/07-Users-and-Permissions.md` and this history.
- **Implemented and verified:** Added Wartortle's `nas` SSH alias for Jared's existing NAS key. Effective SSH settings selected the intended user, address, and identity; a strict host-checking, key-only remote echo returned the expected marker. No NAS authorization or SSH policy changed.
- **Outstanding:** The recovery copy of the changed Mac SSH config has not been checked or updated; NAS reboot or firmware-update persistence remains unverified.

## 2026-12-17 — Record Windows SSH alias test

- **Files changed:** `runbook/07-Users-and-Permissions.md`, `runbook/09-RS-Change-History.md`.
- **Status:** Documentation only.
- **Changes:** Recorded the owner-supplied Windows results for eight server aliases, GitHub authentication, and the powered-off Steam Deck timeout; dedicated Steam Deck access remains deferred.
- **Evidence:** Jared supplied the test summary and explained that the Steam Deck was off; the test date and server accounts and authentication methods were not provided.
- **Outstanding:** Steam Deck access was not tested successfully; the results were not independently repeated and do not establish reboot or firmware-update persistence.

## 2026-12-17 — Restore Wartortle personal SSH access to NAS

- **Files changed:** `runbook/07-Users-and-Permissions.md` and this history.
- **Implemented and verified:** Backed up Jared's NAS authorized-key file and appended the matching Mac public key, preserving prior bytes and file ownership and mode. Readback confirmed the existing Rotom and Windows keys, and Jared's strict key-only command returned `UNAS-2` and `jared`. The Wartortle `former-ai-nas` login also remained functional. No SSH policy changed.
- **Outstanding:** NAS reboot or firmware-update persistence and recovery-copy coverage for the changed authorization remain unverified; other post-reset checks remain as recorded in document 07.

## 2026-12-17 — Verify Blastoise personal SSH access to NAS

- **Files changed:** `runbook/07-Users-and-Permissions.md` and this history.
- **Implemented and verified:** Backed up Jared's NAS authorized-key file and appended the supplied Windows public key, preserving the prior bytes, ownership and mode. Jared's Windows SSH debug transcript confirmed public-key authentication as `jared` to `UNAS-2` with the expected fingerprint and a match to the existing Windows host-key entry. No SSH policy changed.
- **Outstanding:** Other post-reset client and personal login checks, Windows file recovery copies, and NAS reboot or firmware-update persistence remain unverified.

## 2026-12-17 — Retire Desktop Commander and record NAS access recovery

- **Files changed:** `runbook/01-Rotom-Server-Inventory.md`, `runbook/07-Users-and-Permissions.md`, `runbook/08-Rotom-Directory-Tree.txt`, `guide/README.md`, `guide/ChatGPT-Desktop-Commander.md`, `guide/PVE-and-Rotom-Total-Loss-Recovery.md`, `internals/tooling/test-rr-runbooks`, `internals/tooling/test-guides`, and this history.
- **Implemented and verified:** Removed the Rotom service, application, registration and diagnostic keys; removed matching Gateway and PVE remote keys and dispatchers. PVE `former-ai` access remained functional. NAS root output confirmed its key and dispatcher absent following reset. Retained the Rotom account and residual files because Infisical uses numeric UID 1001; PVE authorized-keys backup remains.
- **NAS recovery:** A mis-scoped SSH allowlist change during Fran setup caused lockout; the NAS was reset and accounts rebuilt. Dedicated Rotom `former-ai` login and the pre-reload allowlist/rsync restriction were verified. Other client keys and login tests, post-reset `unifi-drive` membership, complete storage verification, and full SSH/sudo policy restoration remain outstanding. Preserve historical records as pre-reset evidence.

## 2026-12-17 — Record Jared GitHub SSH key rename

- **Files changed:** `runbook/07-Users-and-Permissions.md`, `internals/tooling/test-rr-runbooks`, and this history file.
- **Implemented and verified:** Renamed Jared’s existing Rotom GitHub key pair and updated his SSH config; the public/private pair matched and effective SSH configuration selected the new name. GitHub authentication after the rename was not tested. No key was regenerated. Corrected the adjacent client register to reflect the verified Jared key-based logins to Gateway, NAS and PVE; appliance update persistence remains unverified.

## 2026-12-17 — Verify Jared’s Rotom AI assistant SSH logins

- **Files changed:** `runbook/07-Users-and-Permissions.md` and this history file.
- **Verified:** At Jared’s direction, all four aliases authenticated from his Rotom account as `former-ai` to the expected host and UID with strict host checking.
- **Outstanding:** Independent local host trust, unrelated-key rejection, and recovery access checks remain unverified. Standing native AI assistant self-SSH and PVE administration boundaries remain in effect.

## 2026-12-17 — Configure Jared's Rotom AI assistant SSH aliases

- **Files changed:** `runbook/07-Users-and-Permissions.md` and this history file.
- **Implemented:** At Jared's direction, created three dedicated key pairs, preserved the existing Rotom pair, configured four personal `former-ai-*` aliases and added matching public keys to the four destination accounts. PVE was a task-specific exception.
- **Verified and outstanding:** Effective client settings select the expected destinations and keys. Jared's own logins, independent local host trust, negative-key rejection and recovery access remain unverified. No private key values were recorded.

## 2026-12-17 — Record PVE preflight for Jared's proposed AI assistant SSH path

- **Files changed:** `runbook/07-Users-and-Permissions.md` and this history file.
- **Status:** Documentation only; PVE preflight verified, access path not implemented.
- **Evidence:** Under Jared's task-specific direction, the existing strict `former-ai-pve` connection returned host `pve` and UID 1002 `former-ai`. The account home and SSH files had expected ownership and modes; `sudo -l -U former-ai` showed full sudo, `sshd -t` passed, effective policy allowed public-key authentication, and four authorized keys were present. The PVE private/public pair is absent from Jared's Rotom SSH directory. No target or client files changed.
- **Outstanding:** PVE administration remains Jared-executed. Rotom self-SSH host trust remains unverified. The four requested personal aliases remain unimplemented and unverified.

## 2026-12-17 — Record Jared's proposed Rotom AI assistant SSH client path

- **Files changed:** `runbook/01-Rotom-Server-Inventory.md`, `runbook/07-Users-and-Permissions.md`, and this history file.
- **Status:** Documentation only; proposed access path, not implemented.
- **Changes:** Route Jared's requested `former-ai-*` aliases to the personal SSH access register and record the narrow proposed `jared`-to-local-`former-ai` exception separately from native AI assistant's local administration rule. Record the read-only preflight and preserve the PVE Jared-executed boundary.
- **Verified:** Rotom's existing Jared key pair matched, but its public key was absent from local `former-ai` `authorized_keys`. Gateway and NAS strict AI assistant connections succeeded; account/key-file metadata, SSH syntax, and effective public-key policy were inspected; Jared's key was absent from both authorized-key files. No key, client config, target account, or access control changed.
- **Cross-repository impact:** HIS's current project system still directs native AI assistant to administer Rotom locally; this proposal is limited to Jared's personal SSH client, so no HIS change is required. No downstream repository was modified.
- **Outstanding:** PVE destination preflight remains Jared-executed. Rotom host trust for a local self-SSH alias has not been independently established. All four requested aliases remain unimplemented and unverified.

## 2026-12-17 — Use AI Rotom App for Rotom Compose

- **Files changed:** `runbook/02-Docker-Services.md`, `runbook/07-Users-and-Permissions.md`, `internals/tooling/ai-rotom-rc-credential`, `internals/tooling/test-ai-rotom-rc-credential`, and this history file.
- **Implemented:** RC Git remains under `jared` and uses HTTPS and a narrowly scoped root-owned credential wrapper and sudoers rule to obtain only an RC-scoped App token from the `former-ai` helper. The App private key remains `former-ai`-restricted. No Compose definitions or container lifecycles changed.
- **Verified:** The RC checkout was clean before and after; the App issued an RC-scoped token, Git credential fill succeeded, a Git push dry run reported up to date, sudoers syntax passed, extra wrapper arguments, an unrelated host and an unrelated repository were denied, and the installed wrapper matched the tracked candidate. Git push dry-run is not a completed write.
- **Recovery and limits:** Document 02 owns diagnosis and separately authorized rollback. The existing SSH credential remains in place; no automatic fallback was enabled. The App key had earlier been in a synchronized folder and has a user-verified personal Infisical recovery copy; later backup and outage recovery remain unverified.

## 2026-12-17 — Support AI Rotom App authentication for RS

- **Files changed:** `internals/tooling/rs`, `internals/tooling/test-rs-cli`, `runbook/06-Maintenance-and-Automation.md`, `runbook/07-Users-and-Permissions.md`, and this history file.
- **Changes:** Permit only the exact RS SSH and HTTPS origins in the guarded helper; configure Rotom's checkout to use the AI Rotom App over HTTPS, retaining SSH support for independent checkouts and the existing deploy key for separately authorized recovery.
- **Evidence and limitations:** The App issued an RS-scoped token. Jared reported a byte-matching personal Infisical recovery copy of the App key and retained the existing key despite its earlier presence in a synchronized folder. A post-copy backup and Rotom-outage recovery are unverified. The Mac helper and checkout were not changed or tested.
- **Recovery:** Follow document 06; preserve the SSH credential and do not bypass `rs` guardrails.

## 2026-12-17 — Record AI assistant Seafile shared-folder access

- **Files changed:** `runbook/01-Rotom-Server-Inventory.md`, `runbook/06-Maintenance-and-Automation.md`, `runbook/07-Users-and-Permissions.md`, `runbook/08-Rotom-Directory-Tree.txt`, and this history file.
- **Status:** Implemented and verified on Rotom; documentation only for this RS update. Jared's existing Seafile client remains the only sync client, and no Seafile server, Compose, NAS, or account configuration changed.
- **Changes:** Record AI assistant read/traverse access throughout `/home/jared/seafile/`, write access limited to its `shared-folder` subtree, inherited ACLs for new shared-folder content, and the `/home/former-ai/seafile/shared-folder` symlink. Preserve Jared ownership and keep Jared's Seafile client state inaccessible.
- **Verified:** On 2026-12-17, live ACL inspection confirmed traversal-only access through `/home/jared`, read/traverse ACLs on the Seafile root, and read/write ACLs on the shared-folder tree. As `former-ai`, listing and reading succeeded, a create/read/delete probe through the symlink passed, and a write probe at `/home/jared/seafile/` was denied. `seafile-client-jared.service` remained active and `seaf-cli status` reported `shared-folder` synchronized.
- **Cross-repository impact:** CRIF review found no required downstream change: Rotom Compose deployment contracts and the AI diagnostic scope are unaffected; the registered Home Infrastructure Support relationship remains a compatible reference to RS operational authority. No downstream repository was modified.
- **Outstanding:** ACL inheritance for future Seafile top-level folders is configured on `/home/jared/seafile`; future shared-folder content inherits its writable ACL. Recheck effective access after relevant ACL or client-path changes.

## 2026-12-17 — Record Rotom Compose agent entry point

- **Files changed:** `runbook/02-Docker-Services.md`, `runbook/08-Rotom-Directory-Tree.txt`, `internals/tooling/test-rr-runbooks`, and this history file.
- **Status:** Implemented; the explicitly requested non-secret RC `AGENTS.md` is added to the reviewed RC allowlist and the live working tree. Its RC commit and publication follow the documented owner-context procedure.
- **Changes:** Record the agent entry point and permit adding that exact reviewed file without broadening the allowed deployment content. The file routes to RS for operations and retains existing service-action and permission boundaries.
- **Verified:** The RC working tree was initially clean at `a843f268ea5738a8c2a06c7996637e1e332bb1ec` and its `main` matched GitHub. The new file is root-owned, mode `0644`, and a fresh read-only AI assistant session opened through `/home/former-ai/projects/rotom-compose` received its instructions and correctly identified their operational authority and service-action limits. No container lifecycle action was performed.
- **Recovery:** If removal is separately authorized, reconcile the RC and RS records through their documented Git workflows; preserve intervening changes and do not rewrite history.

## 2026-12-16 — Remove the former RS path

- **Files changed:** `runbook/01-Rotom-Server-Inventory.md`, `runbook/06-Maintenance-and-Automation.md`, `runbook/08-Rotom-Directory-Tree.txt`, and this history file.
- **Status:** Implemented at Jared's explicit request. Removed only the temporary `/home/former-ai/rotom-support` compatibility symlink after verifying its exact target.
- **Verified:** `/home/former-ai/projects/rotom-support` is the actual directory, not a symlink; the former path is absent. The `rs` resolver already points to the new checkout. Repository data and history remain in place; the independent RC navigation shortcut remains unchanged.
- **Changes:** Correct current references while preserving the earlier relocation entry as historical evidence. Existing clients must open the new RS path directly.

## 2026-12-16 — Consolidate native project navigation

- **Files changed:** `runbook/01-Rotom-Server-Inventory.md`, `runbook/06-Maintenance-and-Automation.md`, `runbook/07-Users-and-Permissions.md`, `runbook/08-Rotom-Directory-Tree.txt`, and this history file.
- **Status:** Implemented; existing RS checkout relocated to `/home/former-ai/projects/rotom-support`. RC remains at `/srv/rotom/stacks` with a navigation symlink at `/home/former-ai/projects/rotom-compose`.
- **Changes:** Update current checkout references, the local `rs` resolver and AI assistant trusted-project entry. Keep `/home/former-ai/rotom-support` as a compatibility symlink to the single moved checkout. Preserve historical entries, existing ownership and permissions, repository-specific credentials, service configuration, backup configuration and independent recovery clients. Deduplicate navigation shortcuts by resolved repository identity.
- **Verified:** Before relocation, `rs check` passed at baseline `45c5e0a`. A same-filesystem rename preserved every inventoried repository file's bytes, inode, owner and mode. After relocation, `rs path` from outside the repository resolves the new location, `rs status` reports the same clean `main` checkout and origin, the AI assistant configuration parses with the new trusted-project path, and both symlinks resolve to their intended existing repositories.
- **Recovery:** The move's prior resolver and AI assistant configuration were retained locally for targeted rollback. Reversal would move the same checkout back after removing only its compatibility symlink and reconcile only these path settings; preserve any intervening work. The RC shortcut can be removed independently without touching `/srv/rotom/stacks`.
- **Outstanding:** A fresh external client's project selection and an independent recovery drill were not tested by the filesystem relocation checks.

## 2026-12-16 — Record Homepage DNS monitoring fix

- **Files changed:** `runbook/02-Docker-Services.md`, `runbook/06-Maintenance-and-Automation.md`, and this history file.
- **Status:** Documentation only; the Rotom Compose change and targeted Homepage recreation were completed earlier in this chat.
- **Changes:** Record Homepage's explicit LAN DNS resolver and the observed cause, temporary restart result, and container-side verification for recurring Infisical and PVE red status indicators. Preserve the unresolved detail that Docker's default DNS forwarding failure was not further isolated.
- **Evidence:** Rotom Compose commit `a843f26` adds `dns: 192.168.1.1` to the Homepage service. On 2026-12-16, both LAN DNS queries succeeded; before the change Homepage logs and in-container lookups showed `EAI_AGAIN`, while direct queries to `192.168.1.1` succeeded. After the targeted Compose recreation, Homepage was healthy, ten repeated lookups per hostname resolved, and HTTPS requests for both monitored routes returned `200`.
- **Outstanding:** The underlying failure within Docker's default DNS forwarding path remains unisolated.

## 2026-12-16 — Record quiet SSH mail notices on Rotom and PVE

- **Files changed:** `runbook/06-Maintenance-and-Automation.md` and this history file.
- **Status:** Documentation only in this RS task; the host changes were implemented earlier in this chat.
- **Changes:** Record that both hosts use `pam_mail.so standard noenv nopen` in `/etc/pam.d/sshd` to suppress the SSH login mail notice while retaining local mail. The visual login headers remain unchanged.
- **Evidence:** Direct readback on both hosts showed the same one-line PAM change, root ownership and mode `0644`; `/usr/sbin/sshd -t` passed and SSH remained active on each. Metadata-matched rollback copies remain at `/root/sshd.pam-mail-20261216` on both hosts. Jared's personal SSH login was not independently retested after the change.

## 2026-12-16 — Record user-confirmed memory-upgrade acceptance

- **Files changed:** `runbook/01-Rotom-Server-Inventory.md` and this history file.
- **Status:** Verified by Jared's report for the two remaining access checks; no live configuration changed in this documentation task.
- **Changes:** Record that direct PVE sign-in from an independent client and authenticated sign-in to one Rotom application passed after the 22 GiB VM restart. This resolves the access checks left open in the earlier JAR-108 entry; the exact client and application were not specified. Jared's decision to omit a post-change scheduled-backup observation remains in effect.
- **Evidence:** Jared's confirmation in the 2026-12-16 chat that both requested sign-ins passed. The previous JAR-108 entry contains the direct VM, memory, service, storage, and passthrough checks. This entry does not claim an independently observed sign-in or a recovery drill.

## 2026-12-16 — Record JAR-108 memory upgrade

- **Files changed:** `runbook/01-Rotom-Server-Inventory.md`, `guide/PVE-and-Rotom-Total-Loss-Recovery.md`, and this history file.
- **Status:** Implemented and verified for the approved 22 GiB Rotom VM allocation. Jared installed the two 16 GB modules; AI assistant changed only VMID 100's memory setting under Jared's task-specific direction. No backup settings or jobs changed.
- **Changes:** Record PVE's 32 GB physical memory and Rotom's current `22528` MiB fixed allocation, replacing the guide's prior 12 GiB recovery input. Preserve the need to size a replacement host for the guest plus PVE overhead and to inspect older archive configurations. The target is 22 GiB because allocating the entire host capacity to Rotom would leave inadequate room for PVE.
- **Evidence:** PVE recognized two 16 GB modules and reported 31.2 GiB usable memory. The guarded VM job gracefully shut down VMID 100, changed `memory` from `12288` to `22528`, preserved `balloon: 0` and other configuration, restarted the VM, and exited successfully at 12:15:40 PST. Later read-only checks found VMID 100 running, PVE `MemAvailable` about 7.1 GiB with negligible swap use and zero current memory PSI, and Rotom reporting about 21.4 GiB guest memory. All 32 intended containers were running, none unhealthy; Seafile, Infisical, Audiobookshelf, and checked websites responded, and the NAS mounts and passthrough devices were present. The original 12 GiB setting is retained as the rollback value for lower-capacity hardware.
- **Outstanding:** Jared chose to omit post-change scheduled-backup observation. Representative authenticated application behavior and an independent recovery-path exercise were not rechecked after this VM restart; earlier recovery-access confirmation remains the pre-change basis.

## 2026-12-16 — Record Caddy NAS boot recovery

- **Files changed:** `runbook/01-Rotom-Server-Inventory.md`, `runbook/02-Docker-Services.md`, `runbook/04-NAS-and-Storage.md`, `runbook/06-Maintenance-and-Automation.md`, `internals/tooling/test-rr-runbooks`, and this history file; outside RS, Rotom `/usr/local/sbin/rotom-nas-docker-recovery` was updated earlier in this task.
- **Status:** Caddy restoration and the helper update were implemented; Caddy health and the helper's healthy-state path were verified. This RS update records the final supported state. No Compose, NAS export, mount configuration, service unit, application data, certificate, or backup setting changed.
- **Changes:** Record Caddy's existing read-only `/mnt/nas-libraries/games` bind and the boot-time mount failure that left it exited despite `unless-stopped`. The installed NAS recovery helper now checks Caddy after the exact Libraries NFS source and Games directory, before the other Libraries path gates; it no longer checks retired `nginx-proxy-manager`. Route matching proxy outages to the mount recovery procedure and add Caddy to its preflight and verification. A root-only pre-change helper copy remains at `/root/rotom-nas-docker-recovery.pre-caddy-20261216` for rollback.
- **Evidence:** On 2026-12-16 Docker recorded Caddy exit `128` with `open /mnt/nas-libraries/games: no such device`; the Libraries NFS mount became active after the initial boot attempt. The enabled recovery service retried the mount and recovered seven other eligible containers, but its prior target list skipped Caddy. After targeted `docker start caddy` and the helper change, Caddy was running and healthy with zero restarts; the helper syntax check and a live healthy-state run passed, reporting Caddy already running and no unrelated container restart. Trusted local-SNI HTTPS returned `200` for `rotom.casa`, `support.rotom.casa`, and `secrets.rotom.casa`; local HTTP returned `308`, and Rotom's public-address HTTPS probe returned `200` with certificate verification. CRIF review at `4ad1b112cd14b4e462792e3546979b16d99e94d1` found the scoped RS change compatible with Rotom Compose and HIS references; no downstream repository update was required.
- **Outstanding:** A post-change reboot and independent off-network reachability check remain untested. The successful helper run exercised its already-running branch, not Caddy's mount-failure recovery branch.

## 2026-12-16 — Correct APR discovery source in tracked global instructions

- **Files changed:** `internals/agents/rotom-global-AGENTS.md` and this history file.
- **Status:** Documentation only; the active Rotom `former-ai` user-level instructions already use the current APR URL. No infrastructure, installed skill, active instruction, or permission changed.
- **Changes:** Replace the retired `ai-projects` discovery URL with the canonical `ai-project-registry` URL in the tracked global-instructions source. Preserve all other instructions.
- **Evidence:** APR README at commit `5c7a930cf661ca1d65ae6712bc2e0974199c801f` identifies the canonical URL. The tracked discovery line was compared with `/home/former-ai/.former-ai/AGENTS.md`; CRIF review found no downstream repository update required for this scoped correction. Validation and publication results are reported with this task.
- **Outstanding:** The active user-level file includes a CRIF section absent from the tracked source; synchronizing it requires separate authorization.

## 2026-12-15 — Add ChatGPT Desktop Commander four-machine guide

- **Files changed:** `guide/ChatGPT-Desktop-Commander.md`, `guide/README.md`, `runbook/01-Rotom-Server-Inventory.md`, `runbook/07-Users-and-Permissions.md`, `internals/tooling/test-guides`, and this history file.
- **Status:** Documentation only; read-only Desktop Commander checks verified. No infrastructure, account, key, permission, or service setting changed.
- **Changes:** Add a supplementary ChatGPT quick start covering local Rotom checks and the three restricted direct SSH destinations. Route usage to the guide while document 07 retains the access and repair contract; add guide validation coverage.
- **Evidence:** On 2026-12-15 the connected Rotom device returned `rotom` and `desktopcmd`, output for the listed local uptime, memory, and disk checks, and the expected Gateway, NAS, and PVE identities. Document 07 holds the earlier remote health, resources, and denial evidence. Documentation checks are recorded in the task completion report.
- **Outstanding:** Ordinary ChatGPT use with native AI assistant stopped, reboot persistence, and Gateway/NAS firmware persistence remain untested; follow document 07 after those events.

## 2026-12-15 — Harden and reverify ChatGPT Desktop Commander on Rotom

- **Files changed:** `runbook/01-Rotom-Server-Inventory.md`, `runbook/07-Users-and-Permissions.md`, `internals/tooling/test-rr-runbooks`, and this history file; outside RS, `/etc/systemd/system/desktop-commander.service.d/20-filesystem-sandbox.conf` on Rotom. The private HIS project system was updated separately.
- **Status:** Implemented and verified on Rotom. No destination account, SSH key, dispatcher, firmware, backup, or recovery client changed.
- **Changes:** Add a root-owned systemd drop-in with `ProtectSystem=strict`, `ProtectHome=yes`, and `ReadWritePaths=/opt/desktop-commander`, preserving the agent's existing `desktopcmd` identity, `NoNewPrivileges`, private temporary directory, and state under `/opt`. Add a concise ChatGPT diagnostic and agent-recovery path to document 07 and route the result from 01. Do not add agents or scheduled probes.
- **Evidence:** Before activation, an isolated transient unit could read the agent SSH config and write its state, while `/home` was hidden and `/etc` read-only. The merged unit passed `systemd-analyze verify`; after restart it was active as `desktopcmd` and reappeared online in ChatGPT Desktop Commander. Actual connected-agent calls returned `identity`, `health`, and `resources` from Gateway, NAS, and PVE, and all three rejected an unknown request. The agent's mount view showed `/etc` read-only and `/opt/desktop-commander` writable, with `/home/former-ai` hidden. The service retained no-new-privileges and private temporary files.
- **Outstanding:** An ordinary ChatGPT session with native AI assistant stopped, host or appliance reboot persistence, Gateway/NAS firmware persistence, and independent Rotom-outage recovery were not tested. Future application updates may need a review of writable paths. Do not treat the agent's own command filters as an SSH security boundary.

## 2026-12-15 — Route ChatGPT diagnostics when native AI assistant is unavailable

- **Files changed:** `runbook/01-Rotom-Server-Inventory.md`, `runbook/07-Users-and-Permissions.md`, `internals/tooling/test-rr-runbooks`, and this history file; the private HIS project system was updated separately.
- **Status:** Documentation only. No account, key, agent, destination, or infrastructure setting changed.
- **Changes:** State that ChatGPT can and should use the existing authorized Desktop Commander connection for `identity`, `health`, and `resources` on a verified, reachable Gateway, NAS, or PVE when native AI assistant is unavailable. Clarify that the AI assistant CLI is not a runtime dependency, while the destination `former-ai` SSH account and all forced-command restrictions remain required. Route the task from document 01 and preserve the stop condition for an unavailable or unverified path.
- **Evidence:** The preceding dated entries record actual ChatGPT Desktop Commander diagnostics and denial checks on all three destinations. This update records the intended use of that verified path; it does not retest connectivity, reboot persistence, or independent Rotom-outage recovery.

## 2026-12-15 — Activate restricted Desktop Commander diagnostics on PVE

- **Files changed:** `runbook/01-Rotom-Server-Inventory.md`, `runbook/07-Users-and-Permissions.md`, and this history file; outside RS, PVE `/usr/local/sbin/desktopcmd-diagnostics` and the `former-ai` authorized-key file.
- **Status:** Implemented and verified under Jared's explicit task-specific direction for AI assistant to perform the PVE work. The standing **PVE — Jared executes** boundary remains for later tasks.
- **Changes:** Install the same fixed-command dispatcher already active on Gateway and NAS as `root:root` mode `0755` on PVE. Preserve PVE's prior `former-ai` keys in a metadata-matched backup, then append only the PVE-specific source-restricted, forwarding-disabled forced-command public key. Do not change the PVE account, sudo, SSH daemon policy, or personal administrator access.
- **Evidence:** Direct `former-ai-pve` preflight showed ready sudo, valid `sshd -t`, a mode `0600` authorized-key file, and no prior dispatcher, backup, or Desktop Commander entry. The installed dispatcher SHA-256 matched tracked source `afbc3e772e663743f31cfa678f92d12943ae8477406a6c5b42b9fe486796ebb7`. The actual Desktop Commander agent returned PVE identity, running health, and resource output. Its restricted key accepted all three approved requests and rejected an unknown command, empty shell, SFTP, and sudo request with exit `126`; PTY and forwarding were denied. PVE rejected the unrelated Gateway-only key at authentication. The existing Rotom `former-ai-pve` connection still worked, and the temporary PVE sudo ticket was cleared.
- **Outstanding:** Independent Wartortle/Blastoise sessions and reboot persistence were not retested. Gateway and NAS appliance firmware persistence remains untested. No Rotom outage recovery rehearsal was performed.

## 2026-12-14 — Add restricted Desktop Commander diagnostics for Gateway and NAS

- **Files changed:** `runbook/01-Rotom-Server-Inventory.md`, `runbook/07-Users-and-Permissions.md`, `internals/tooling/desktopcmd-diagnostics`, `internals/tooling/test-rr-runbooks`, and this history file; outside RS, Rotom `/opt/desktop-commander/.ssh`, Gateway and NAS `/usr/local/sbin/desktopcmd-diagnostics` and `former-ai` authorized-key files.
- **Status:** Gateway and NAS implemented and verified. PVE client key and alias staged only on Rotom; PVE destination installation remains **Jared-executed** and unverified.
- **Changes:** Keep the existing locked `desktopcmd` agent and add distinct direct SSH identities for Gateway, NAS, and pending PVE. Install the same fixed-command, root-owned dispatcher on Gateway and NAS, then append one source-restricted, forwarding-disabled, forced-command key per destination without changing existing accounts, sudo, SSH daemon policy, personal keys, Docker, or the agent service. Preserve metadata-matched Gateway/NAS pre-append key files. The interface permits only `identity`, `health`, and `resources`.
- **Evidence:** Starting RS checkout was clean at `f6449e0`; `rs check` passed before edits. Rotom source address was `192.168.1.69`, and the three live Ed25519 host keys matched Rotom's previously verified trust entries. Gateway/NAS dispatcher SHA-256 matched the tracked source; key-file and service-account modes matched the documented contract. Actual Desktop Commander tool calls returned both destination identities, health, and resource output. On both hosts all three allowed requests succeeded; an unknown request, empty shell, SFTP, and a sudo request exited `126`; PTY and forwarding were denied. Each key was rejected by the other destination at authentication. Existing Rotom `former-ai` connections still worked, `desktopcmd` could not read `/home/former-ai/.ssh/config`, and its service remained active as `desktopcmd`.
- **Outstanding:** Jared must perform the PVE-side installation and preserve its separate administrator recovery path. Wartortle and Blastoise independent sessions were not retested here. Rotom reboot and Gateway/NAS reboot or firmware-update persistence were not tested; check the exact key and dispatcher after each such event. Do not treat Desktop Commander's own command filters as the destination security boundary.

## 2026-12-14 — Synchronize the installed RS publisher builder

- **Files changed:** `runbook/06-Maintenance-and-Automation.md` and this history file; outside RS, `/usr/local/lib/rotom-support/build-input.py`.
- **Status:** Implemented and verified on Rotom. No published site, container, timer definition, or other live configuration was changed by the installation.
- **Changes:** After the preceding RS cleanup was published, replace the installed publisher builder with the tracked version that removes only unused mappings for retired `internals/website/` paths. Preserve its `nobody:nogroup` owner and `0644` mode. This closes the installed-copy difference recorded in the preceding entry without rewriting that historical record.
- **Evidence:** The starting RS checkout was clean at `5cb3e66`. The prior installed file matched the pre-cleanup tracked version byte for byte, and the publisher service was inactive. The replacement was staged, byte-compared, and moved into place atomically; the installed result matches the tracked source, parses as Python, and retains its prior owner and mode. The publisher timer remains active. `sudo -n /usr/local/sbin/rotom-support-sync --validate-only` built RS revision `5cb3e66` successfully without publication.
- **Outstanding:** No fresh operational audit of other live services was performed.

## 2026-12-14 — Remove stale RS support references

- **Files changed:** `guide/Editing-Docker-Compose.md`, `internals/agents/README.md`, `internals/agents/rotom-global-AGENTS.md`, `internals/publisher/build-input.py`, and this history file.
- **Status:** RS cleanup only. No active global instruction, installed publisher, service, or other live configuration was changed.
- **Changes:** Match the tracked global-instruction backup to the active Rotom `former-ai` file's dedicated SSH selection and failure safeguards; correct the agent-support index's claim of an opening note that the backup does not have; remove publisher link mappings for retired, untracked `internals/website/` files; and correct spacing in the supplementary Compose guide.
- **Evidence:** A byte comparison found the tracked backup differed from `/home/former-ai/.former-ai/AGENTS.md` before this update and matched after it. The publisher mappings named only paths absent from the tracked RS set. The installed publisher builder under `/usr/local/lib/rotom-support` differs from the new tracked source only by those dead mappings; the installed sync script still matches its tracked source. The working tree began clean at `283ed27`. Numbered-runbook, guide, document-link and checker self-tests, publisher source-selection, lint, syntax, and whitespace checks passed; the document checker verified 425 local links. The isolated pinned-image site preview rendered the new history entry and agent index; its first targeted assertion used the wrong MkDocs page path, and the corrected directory-index path passed. No live site was published by the preview.
- **Outstanding:** No fresh operational audit of live services was performed. The installed publisher builder retains the harmless dead mappings until a separately authorized live update; publication verification follows the guarded RS commit/check/push workflow.

## 2026-12-14 — Plan complete recovery of secrets.rotom.casa

- **Files changed:** `runbook/01-Rotom-Server-Inventory.md`, `runbook/02-Docker-Services.md`, `runbook/05-Backup-and-Restore.md`, `runbook/07-Users-and-Permissions.md`, `guide/PVE-and-Rotom-Total-Loss-Recovery.md`, `internals/tooling/test-rr-runbooks`, `internals/tooling/test-guides`, and this history file.
- **Status:** Proposed, documentation only. No credential, key, vault, backup, host, or escrow state changed.
- **Changes:** Add the canonical plan for restoring the full Infisical instance and everything hosted at `secrets.rotom.casa`, route it from the task index, service runbook, identity runbook, and total-loss guide, and identify the independent data and bootstrap requirements for a whole-site loss. Preserve the accepted on-site backup policy. Record the read-only personal-project audit without treating it as a cleanup decision.
- **Evidence:** Jared clarified that the target is everything on `secrets.rotom.casa`. Optimon Planning Methodology `universal-ai-planning-process.md` blob `f1263f2b45dbfa5fd822d325ae57b10e7cdcc699` supplied the ten-stage planning baseline. Existing RS documents 02, 03, 05, and 07 and the total-loss guide supplied the current recovery and authority boundaries; the 2026-12-14 read-only vault/source comparison supplied the specific SSH findings.
- **Outstanding:** Complete vault-wide inventory, independent bootstrap and whole-site source decision, post-expansion backup proof, authenticated retrieval from an isolated restored Infisical instance, and all-scope reconciliation remain unverified. The written plan is not a recovery-readiness result.

## 2026-12-14 — Extend AI assistant password-or-key SSH to Gateway, NAS, and PVE

- **Files changed:** `runbook/07-Users-and-Permissions.md`, `internals/tooling/test-rr-runbooks`, and this history file; outside RS, the `former-ai` SSH Match blocks changed on Gateway, NAS, and PVE. Rotom's earlier change remains documented in the preceding entry.
- **Status:** Implemented and verified on Gateway and NAS under Jared's scoped request and on PVE under his explicit one-task override of the standing Jared-executes boundary. That boundary remains in force for future PVE work.
- **Evidence:** Each host's existing `former-ai` password was set, effective SSH initially required `publickey`, and a metadata-matched key-only SSH configuration backup was retained. After each targeted edit, `sshd -t` passed; effective `former-ai` settings offered password and public-key authentication with `AuthenticationMethods any`; root or `jared` settings remained as before; `ssh` reloaded and stayed active; a fresh key-only `former-ai-*` login succeeded; and no systemd units were failed. NAS retained its `root`, `unifi-drive-ssh`, and `former-ai` group allowlist and the restricted rsync `ForceCommand`.
- **Outstanding:** Actual password login from Jared's phone, independent off-network reachability, and appliance reboot or update persistence were not tested. The Rotom client aliases still use keys only.

## 2026-12-14 — Record Rotom AI assistant SSH password-or-key access

- **Files changed:** `runbook/07-Users-and-Permissions.md`, `internals/tooling/test-rr-runbooks`, and this history file; outside RS, Rotom's `/etc/ssh/sshd_config` gained the authorized `former-ai` password-or-key exception.
- **Status:** Implemented on Rotom and documented. Gateway, NAS, and PVE retain key-only `former-ai` SSH.
- **Evidence:** Before the edit, effective `sshd -T -C` required `publickey` and disabled password login for Rotom `former-ai`; the account password was set. A metadata-matched local SSH configuration backup was retained. After the targeted edit, `sshd -t` passed, `ssh` reloaded and remained active, effective `former-ai` settings offered public-key and password authentication with `AuthenticationMethods any`, `jared` settings were unchanged, and no systemd units were failed.
- **Outstanding:** A real password login from Jared's phone, a fresh key login from Wartortle or Blastoise, and independent off-network reachability were not tested in this session.

## 2026-12-14 — Complete Rotom, Gateway, and NAS personal SSH recovery expansion

- **Files changed:** `internals/tooling/test-rr-runbooks`, `runbook/01-Rotom-Server-Inventory.md`, `runbook/05-Backup-and-Restore.md`, `runbook/07-Users-and-Permissions.md`, and this history file; outside RS, the Rotom Personal Recovery production project gained the Gateway and NAS folders and 50 new recovery entries.
- **Status:** Implemented and verified within the three authorized host folders. No source SSH file, SSH access rule, service, backup job, or schedule changed.
- **Changes:** After Jared authorized creating the two folders missing at the earlier preflight, store exact-byte Base64 copies of the applicable Rotom, Gateway, and NAS client and host key pairs, authorized-key files, trust files, and SSH configuration. Retain account-specific uppercase names and the four pre-existing entries in the three target folders. Update the recovery and backup guidance from the verified result.
- **Evidence:** The source inventory held 30 Rotom, 11 Gateway, and 13 NAS files. All 15 private/public pairs parsed and matched. The three prior Rotom entries and one prior Gateway entry matched their sources before upload; final export preserved all four values. All 54 final entries decoded to the source bytes, and every source matched its pre-upload bytes. Owner-only memory-backed staging files were absent afterward. Jared's personal CLI read the project while the separate machine identity was denied. Restic's latest listed snapshot `370e8edc` was made at 03:07 PST before this upload; the enabled timer's next run was scheduled for December 15 at 03:01 PST.
- **Outstanding:** A subsequent scheduled Restic recovery point containing the new entries has not been verified. A broad export of the unrelated Blastoise folder listed 25 names, but direct personal lookups found both omitted `UNASSIGNED_ID_ED25519_ROTOM_WINDOWS` entries; this task did not edit that folder. A full Infisical membership audit, restored-instance authenticated retrieval, all server authorization paths, and appliance firmware-update persistence remain separate checks.

## 2026-12-14 — Add new Web UI credential provisioning gate

- **Files changed:** `runbook/01-Rotom-Server-Inventory.md`, `runbook/02-Docker-Services.md`, `runbook/03-Network-and-Domains.md`, `runbook/07-Users-and-Permissions.md`, `internals/tooling/test-rr-runbooks`, and this history file.
- **Status:** Documentation only for the future installation workflow; read-only verification of prerequisites. No application login, proxy route, credential, or RC configuration was changed.
- **Changes:** Route every new authenticated Docker or non-Docker Web UI through the ordered primary, secondary, and tertiary Infisical credential choices, verified per-app secret recording, default-account check, and pre-exposure gate. Document the accepted shared-password dependency and manual fallback while preserving the existing `ROTOM_<SERVICE>[_<ACCOUNT>]_CREDENTIALS` format.
- **Evidence:** JAR-110's updated requirements and Jared's implementation instruction; read-only exact-key checks found all three candidate entries with nonempty `User:` and `Password:` fields, Infisical and CaddyUI containers running, local Infisical status HTTP `200`, CaddyUI redirect HTTP `303`, and a clean RC working tree. `rs check` passed before edits; numbered-runbook, document-link, lint, guide, publisher-source, whitespace, and isolated site-preview checks passed after the edits. This did not test whether an application accepts the candidate values, account provisioning, or external exposure.
- **Outstanding:** No new application was available for a pilot. Validate the gate against the first separately authorized installation and verify its application-specific account and route behavior before claiming end-to-end automatic provisioning.

## 2026-12-14 — Stop SSH recovery expansion at missing production folders

- **Files changed:** `internals/tooling/test-rr-runbooks`, `runbook/01-Rotom-Server-Inventory.md`, `runbook/05-Backup-and-Restore.md`, `runbook/07-Users-and-Permissions.md`, and this history file.
- **Status:** Documentation only, based on a read-only preflight. No SSH file, Infisical secret or folder, service, backup job, or schedule was changed.
- **Evidence:** The Rotom `former-ai` account and dedicated Gateway/NAS aliases were verified; both appliance logins succeeded. Metadata inventory found two Jared-owned and four `former-ai`-owned Rotom client key pairs, three host identity pairs on each server, the distinct authorized-key and SSH configuration files, and NAS server configuration fragments. Jared's personal Infisical CLI could retrieve the existing Rotom `SSH_CONFIG`; the Rotom AI Assistant identity could not. The personal production `/ssh` listing had `Blastoise`, `Rotom`, and `Wartortle` only; `/ssh/Rotom` retained its three existing entries. `rs check` passed before documentation edits. The Rotom Restic timer was enabled and active, with a successful last service result and next activation scheduled for December 15 at 03:01 PST.
- **Outstanding:** The requested existing `/ssh/Gateway` and `/ssh/NAS` folders are absent. Resolve that destination discrepancy before uploading. No new decoded-byte or pair checks, entry-preservation readback, or subsequent Restic recovery-point proof was possible for the stopped expansion. Existing personal recovery entries and source files were left intact.

## 2026-12-14 — Standardize current AI assistant SSH aliases and recovery coverage

- **Files changed:** `internals/agents/rotom-global-AGENTS.md`, `runbook/01-Rotom-Server-Inventory.md`, `runbook/07-Users-and-Permissions.md`, and this history file.
- **Status:** Implemented on Wartortle, Blastoise, and Rotom; all eleven server paths passed key-only tests during the migration. Steam Deck alias is documentation only.
- **Changes:** Rename the eleven active server aliases across Wartortle, Blastoise, and Rotom to `former-ai-rotom`, `former-ai-gateway`, `former-ai-nas`, and `former-ai-pve` as applicable, preserving keys, destinations, host trust, personal aliases, and server policy. Update current RS routing and recovery guidance. Wartortle `SSH_CONFIG` was refreshed in personal recovery production; Rotom `former-ai` `SSH_CONFIG` was added there without changing the existing RS GitHub key secrets. Blastoise `SSH_CONFIG` was updated in place after its local rename.
- **Evidence:** All eleven direct key-only logins succeeded during migration; corresponding `ssh -G` settings matched saved pre-change configurations apart from alias names. Blastoise’s four successful tests and final config were reported by its client-local AI assistant session. Zsh Tab completion listed the new aliases on Wartortle and Rotom. The Wartortle, Blastoise, and Rotom recovery entries were retrieved, decoded, and compared byte for byte with their final client files. Wartortle and Rotom retained owner-only config modes and recoverable local baselines. Fresh read-only AI routing first stopped on the temporary discrepancy with older published HIS and RS sources. After publication, fresh Wartortle and Rotom sessions selected the new aliases from HIS, RS, and SS without a naming conflict and preserved local Rotom and deferred Steam Deck stop behavior.
- **Outstanding:** A later fresh read-only Blastoise session briefly could not resolve Rotom or reach port 22 on the other targets; a final strict key-only retry succeeded on all four aliases. Wartortle’s four and Rotom’s three aliases also passed again, yielding eleven current successful connections. A fresh Blastoise AI session routed to the new names after publication; a noninteractive PowerShell completion check did not offer SSH host aliases, so interactive Tab completion remains unverified. Command Center appdata inspection was blocked by existing filesystem permissions. No Steam Deck access was provisioned.

## 2026-12-14 — Close out server AI assistant shell implementation with appliance Bash accepted

- **Files changed:** `runbook/07-Users-and-Permissions.md` and `runbook/09-RS-Change-History.md`.
- **Status:** Documentation only. Jared's final decision accepts Bash for the existing Gateway and NAS `former-ai` accounts; the active server implementation is complete with Zsh and Oh My Zsh on Rotom and PVE. No live configuration changed in this closeout.
- **Changes:** Scope the current Zsh and Oh My Zsh standard to Rotom and PVE, retain Gateway and NAS on `/bin/bash`, and close the appliance Zsh installation as an outstanding blocker. Further Gateway or NAS shell changes require separate authorization. The earlier compatibility preflight and its limitations remain historical evidence in the entry below and in document 07.
- **Evidence:** Jared's final decision in this task and the previously recorded 2026-12-14 host verification in document 07 and the entries below. The numbered-runbook, document-link, publisher source-selection, lint, and whitespace checks passed. No new live verification was performed for this documentation closeout. The isolated site preview could not run because Docker access was denied and noninteractive sudo required a password; rendered-page verification remains unperformed.
- **Outstanding:** Preserve the recorded Rotom and PVE shell verification limits, Gateway and NAS reboot or firmware-update persistence limits, NAS firmware and package-method findings, independent recovery safeguards, and the standing Jared-executed PVE requirement. These limitations do not reopen the accepted Bash decision or the completed server implementation.

## 2026-12-14 — Recheck Gateway and NAS Zsh compatibility and persistence

- **Files changed:** `runbook/07-Users-and-Permissions.md` and this history file. No live appliance configuration changed.
- **Status:** Documentation only, based on read-only verification. Both `former-ai` accounts remain on Bash; Zsh and Oh My Zsh remain absent. The authorized install request stopped at unresolved package and firmware-update persistence blockers rather than changing the appliance overlays or package sources.
- **Evidence:** Gateway firmware reported `6.0.19`, and APT simulation proposed Debian arm64 `zsh` 5.9-8+b25 plus `zsh-common`; NAS APT metadata could not locate Zsh. Both hosts use overlay-backed root and home paths. Their enabled `/sbin/ubnt-dpkg-restore` scripts run after firmware updates and select only entries from `/etc/default/ubnt-dpkg-support`; neither list contains Zsh. Key-only `gateway-former-ai` and `nas-former-ai` access and the existing `/bin/bash` NSS shells were rechecked.
- **Outstanding:** A supported persistent Zsh installation and login-shell mechanism remains unestablished for both appliances; NAS firmware version was not resolved. No reboot or firmware-update persistence test was performed.

## 2026-12-14 — Complete directly authorized PVE AI assistant shell configuration

- **Files changed:** `runbook/07-Users-and-Permissions.md` and this history file; outside RS, only PVE `former-ai`'s user-scoped `.oh-my-zsh`, `.zshrc`, and NSS login shell.
- **Status:** Implemented and verified through `pve-former-ai` after Jared explicitly superseded the earlier Jared-executed PVE requirement for this Phase 5 shell task. The standing PVE administration boundary remains in place for other work. Gateway and NAS remain at their documented preflight stops.
- **Evidence:** PVE `former-ai` was UID:GID `1002:1002` with a private `0700` home on ext4, Bash login shell, and pre-existing Zsh 5.9 but no Zsh configuration. The official Oh My Zsh checkout matched upstream commit `119916dfc2629d3878b9b7ab33282249ac1856e1`; `.zshrc` syntax and startup tests passed before the shell switch. A retained Bash session remained available. A new interactive SSH login loaded the requested theme, git plugin, and disabled update mode. Noninteractive SSH used Zsh, explicit Bash still worked, sudo returned UID `0` with the existing ticket, and after `sudo -K` required a password again. Zero systemd units were failed. PVE has no installed AI assistant CLI; Rotom's AI assistant used the dedicated alias.
- **Outstanding:** Reboot persistence, a new password-prompted sudo authorization, and personal recovery were not retested in this session. The earlier entry below remains the dated record of the state before this PVE change.

## 2026-12-14 — Configure Rotom AI assistant Zsh and preflight other servers

- **Files changed:** `runbook/01-Rotom-Server-Inventory.md`, `runbook/07-Users-and-Permissions.md`, and this history file; outside RS, only Rotom `former-ai`'s user-scoped `.oh-my-zsh`, `.zshrc`, and NSS login shell.
- **Status:** Implemented and verified on Rotom. Gateway and NAS stopped at appliance compatibility or package-persistence preflight; PVE administration remains Jared-executed and pending. No SSH credential, sudo policy, personal account, or appliance configuration changed.
- **Evidence:** Rotom already had Zsh 5.9; its `former-ai` shell changed from `/bin/bash` to `/usr/bin/zsh` after the official Oh My Zsh checkout at `119916dfc2629d3878b9b7ab33282249ac1856e1` and `.zshrc` passed syntax and interactive checks. A fresh local interactive login loaded the theme, git plugin, and disabled update mode; AI assistant CLI `0.163.0`, `rs`, Bash, and sudo remained available. Noninteractive Zsh and explicit Bash commands ran. The existing 120-minute global sudo entitlement remained, and `sudo -K` made a fresh noninteractive sudo command require a password. Gateway firmware `6.0.19` had an overlay-backed root/home and a Zsh APT candidate but no verified supported update-persistence method; NAS had an overlay-backed root/home and no Zsh APT candidate. PVE had Zsh 5.9 and Git but no `former-ai` Oh My Zsh or Zsh configuration. All three remote accounts remained `/bin/bash`.
- **Outstanding:** Independent inbound Rotom SSH, reboot and firmware-update persistence, password-prompted sudo after clearing the ticket, and personal recovery were not rechecked in this session. NAS firmware identity and a supported package path remain unresolved. Jared must perform and verify the PVE shell change using the procedure in document 07.

## 2026-12-14 — Verify Rotom AI assistant SSH access to Gateway, NAS, and PVE

- **Files changed:** `runbook/01-Rotom-Server-Inventory.md`, `runbook/07-Users-and-Permissions.md`, and this history file; outside RS, Rotom's `former-ai` SSH config, three distinct client key pairs and host-trust entries, and the three destination `former-ai` authorized-key files.
- **Status:** Implemented and verified for direct `gateway-former-ai`, `nas-former-ai`, and `pve-former-ai` access from Rotom. PVE destination administration was Jared-executed. No destination account, sudo rule, SSH daemon policy, or personal credential changed.
- **Evidence:** Rotom's `ssh -G` selected the intended account, address, and distinct key for each alias; private keys were owner-only. Jared's Wartortle transcripts verified each destination's `former-ai` preflight, matching host fingerprint, preserved personal login, and targeted public-key append. Rotom key-only logins returned the expected host and UID; an unrelated key was rejected on each target. Each `authorized_keys` retained three entries and `former-ai:former-ai` mode `0600`. Password-prompted `sudo -v` led to UID `0` in a separate Rotom SSH session on each host; after `sudo -K`, noninteractive sudo required a password. Each host reported zero failed systemd units.
- **Outstanding:** Gateway and NAS reboot or firmware-update persistence remains untested. Rotom HIS skill installation and Steam Deck access are separate work; this documentation update does not activate them.

## 2026-12-14 — Verify Blastoise AI assistant access and both client-key recovery folders

- **Files changed:** `runbook/01-Rotom-Server-Inventory.md`, `runbook/07-Users-and-Permissions.md`, and this history file; outside RS, Blastoise's four client key pairs and SSH aliases, the four server `former-ai` authorized-key files, and Rotom Personal Recovery `/ssh/Blastoise`.
- **Status:** Implemented and verified for the four dedicated aliases and recovery values. No server account, sudo, or daemon policy changed in this phase.
- **Evidence:** Four distinct Blastoise public-key fingerprints were parsed before targeted append; each server file then held the existing Wartortle key plus the matching Blastoise key with `former-ai:former-ai` ownership and mode `0600`, and Mac login still worked. Jared's PowerShell 5.1 transcript showed four key-only `former-ai` logins, password-prompted `sudo -v`, UID `0` from a separate session, and `sudo -K`. Jared's Blastoise AI assistant handoff reports `ssh -G` checks, personal Infisical CLI upload of eight new key values and the updated config to `/ssh/Blastoise`, exact-byte retrieval matches for all nine, and temporary-file removal. A separate authenticated personal CLI retrieval matched all nine Wartortle values to the Mac files.
- **Outstanding:** The Windows client config, known-host entries, and Infisical byte checks were reported by the Blastoise session and not independently inspected on the Mac. A newer scheduled recovery backup and Gateway/NAS reboot or update persistence remain unverified.

## 2026-12-14 — Remove retired AI assistant migration rollback copies

- **Files changed:** `runbook/07-Users-and-Permissions.md` and this history file; outside RS, Jared's retired Rotom checkout and resolver copy, and the root-only `jared-former-ai` sudo rule copies on Rotom and PVE.
- **Status:** Removed by Jared's request. `/home/jared/rotom-support.retired-2026-12-14`, `/home/jared/.config/rr/repository.retired-2026-12-14`, and `/root/jared-former-ai.retired-2026-12-14` on both hosts are absent.
- **Evidence:** The retired checkout was owned by `jared`, clean with no untracked files at `557bffc`, and the original checkout path was already absent. Each root-only sudo copy contained exactly the two former `Defaults:jared` global timestamp lines; neither host had an active `/etc/sudoers.d/jared-former-ai` file. After removal, the active `former-ai` sudoers files passed targeted `visudo -cf` and live sudo still returned UID `0` on Rotom and PVE. Rotom's `former-ai` RS checkout remains the active path.

## 2026-12-14 — Establish the AI assistant-owned Rotom RS checkout

- **Files changed:** `internals/agents/rotom-global-AGENTS.md`, `runbook/01-Rotom-Server-Inventory.md`, `runbook/06-Maintenance-and-Automation.md`, `runbook/07-Users-and-Permissions.md`, `runbook/08-Rotom-Directory-Tree.txt`, and this history file; outside RS, Rotom's `former-ai` profile and GitHub deploy key.
- **Status:** `/home/former-ai/rotom-support` is the active Rotom checkout for `former-ai`. The former `/home/jared/rotom-support` path and Jared's resolver were retired after the first `former-ai` push; a clean rollback checkout remains at `/home/jared/rotom-support.retired-2026-12-14`.
- **Changes:** Created a distinct Ed25519 key for Rotom's `former-ai` account and registered its public key as a write-enabled deploy key for only `jaredwines/rotom-support`. Pinned GitHub's published Ed25519 host key in `former-ai`'s `known_hosts`, selected the distinct key in its SSH config, and cloned GitHub `main` into the new checkout. Configured `former-ai`'s RS resolver and an explicit Git author identity. Installed the tracked helper that permits `former-ai`, with a root-only copy of the prior helper for rollback. Jared's personal GitHub key was not copied.
- **Evidence:** The installed helper's SHA-256 matched the tracked source; GitHub host-key fingerprint matched GitHub's published value; SSH authentication identified the RS deploy key; `git ls-remote`, `rs path`, and `rs check` passed as `former-ai` on the new checkout. Required RS checks and an isolated site preview passed; `former-ai` committed and pushed `557bffc` through `rs`, and Jared's old checkout was clean at that revision before its path and resolver were retired. The personal Infisical CLI profile uploaded two Base64 key values to production `/ssh/Rotom`; both were retrieved and matched the staged exact-byte values, and the protected import file was removed. After Jared completed AI assistant login, a fresh ephemeral read-only AI assistant session loaded the active user-level and repository instructions and resolved `rs path` to `/home/former-ai/rotom-support`. The publisher timer deployed `70b447b` successfully.
- **Follow-up:** The Mac's six duplicate local edits matched `557bffc` byte-for-byte; after its `rs pull` stopped on the dirty tree, Jared authorized restoring only those six copies, and `rs pull` then reached `ac76fb5` with a clean checkout. If Rotom loses the deploy key, recover it through Jared's personal project or revoke it in GitHub and register a new one through an authorized administrator. Recheck project membership before relying on the recovery access boundary.

## 2026-12-14 — Allow AI assistant to use the RS helper during checkout migration

- **Files changed:** `internals/tooling/rs` and `runbook/09-RS-Change-History.md`.
- **Status:** Helper source updated; Rotom installation and checkout migration remain pending. This entry does not claim that `former-ai` can use RS yet.
- **Change:** Added `former-ai` to the helper's permitted local users while retaining `jared` and `fran`, the exact GitHub remote, branch, upstream, clean-tree checks, and stop-on-failure behavior.
- **Evidence:** Numbered runbook, document-link, lint, whitespace, and isolated RS CLI tests passed on the Mac. The live Rotom checkout was clean and fast-forwarded to GitHub `main` at `79ebc11` before this change.

## 2026-12-14 — Complete Wartortle AI assistant SSH access on PVE

- **Files changed:** `runbook/07-Users-and-Permissions.md` and `runbook/09-RS-Change-History.md`; outside RS, PVE's `former-ai` account, authorized Wartortle public key, SSH/sudo policy, and retirement of the `jared-former-ai` sudo rule on PVE and Rotom.
- **Status:** Implemented and verified. Wartortle now has working `*-former-ai` SSH access to Rotom, Gateway, NAS, and PVE. Blastoise remains outside this rollout.
- **Changes:** After Jared installed and unlocked PVE's `jared-former-ai` global sudo rule, created a regular PVE `former-ai` user with primary group `former-ai`, supplementary group `sudo`, the shared account password, Wartortle's public key, a 120-minute `former-ai` global sudo timestamp, and server-side key-only SSH. Removed the temporary PVE staging files. Once PVE passed, moved the two active `jared-former-ai` files to root-only retirement copies outside `/etc/sudoers.d/` and cleared Jared's global sudo tickets. Jared remains in the sudo group on both hosts, with normal password prompts.
- **Evidence:** `pve-former-ai` logged in by key, an unrelated personal key was rejected, `ssh pve` continued to work, and `sudo -v` prompted for the `former-ai` password. A separate `pve-former-ai` connection ran `sudo -n id -u` as UID `0`; `sudo -K` restored the password requirement. PVE's `former-ai` account is UID:GID `1002:1002`, with `0700` home and `.ssh`, `0600` authorized keys, and a `0440` sudoers file that passed targeted `visudo -cf`. `sshd -t`, effective `sshd -T -C` rules, active SSH service, and `systemctl --failed` passed. After retirement, `jared` retained `(ALL : ALL) ALL` but a fresh noninteractive sudo command required a password on both Rotom and PVE. All four Wartortle aliases still connected as `former-ai`.
- **Outstanding:** Jared will delete the temporary shared-password secret after closeout and must retain the password for future sudo. Infisical post-upload retrieval, a newer scheduled recovery snapshot, and appliance reboot/update persistence remain unverified. PVE's full `visudo -c` reported a pre-existing `jared-backup-launchers` file with incorrect mode; that unrelated file was not changed.

## 2026-12-14 — Establish Wartortle AI assistant SSH access on three hosts

- **Files changed:** `runbook/01-Rotom-Server-Inventory.md`, `runbook/07-Users-and-Permissions.md`, and `runbook/09-RS-Change-History.md`; outside RS, Wartortle's SSH client config and four new key pairs, Rotom's `former-ai` account and SSH/sudo policy, Cloud Gateway Ultra's corresponding account and policy, UNAS 2's corresponding account and policy, and eight new key secrets plus updated `SSH_CONFIG` in Rotom Personal Recovery.
- **Status:** Implemented and verified on Rotom, Gateway, and NAS from Wartortle. PVE account creation remains pending Jared's interactive sudo execution; its Mac key and alias are prepared but `pve-former-ai` is not functional. No Blastoise changes were made.
- **Changes:** Created regular `former-ai` users in their own primary group and the standard `sudo` group, set the temporary shared password without recording its value, authorized each matching Wartortle public key, and enforced server-side key-only SSH for `former-ai`. Added per-user global sudo timestamps lasting 120 minutes. On NAS, added the `former-ai` group to SSH `AllowGroups` without joining the restricted UniFi Drive group. Added the `*-former-ai` Mac aliases and stored Base64 recovery copies of the new Mac keys in the existing personal Infisical project. The existing personal accounts, keys, SSH aliases, and UniFi Drive Match were retained.
- **Evidence:** `ssh -G` selected the intended accounts and keys; the three aliases logged in by key, an unrelated personal key was rejected, and existing personal/root SSH still worked. Each account prompted for its password at `sudo -v`, permitted `sudo -n id -u` from a separate SSH connection, and required a password again after `sudo -K`. `sshd -t`, effective `sshd -T -C` settings, exact file ownership/modes, and `systemctl --failed` were checked. The Infisical UI reported eight created secrets and one updated secret; all nine import values matched the local source files before upload. This does not establish a post-upload retrieval match.
- **Outstanding:** PVE needs Jared-executed account and sudo configuration and a fresh `pve-former-ai` test. Gateway and NAS reboot/update persistence is untested and assumed potentially lost. Full `visudo -c` on each UniFi appliance reported two pre-existing vendor sudoers files with mode `0644`; the new `former-ai` rules passed targeted validation and live sudo. The temporary password secret remains until Jared removes it after all four hosts pass. A current scheduled backup of the newly uploaded recovery secrets and an Infisical retrieval test remain unverified.

- **Documentation validation:** Numbered-runbook, document-link, guide, publisher source-selection, lint, and whitespace checks passed. An isolated pinned-image preview on Rotom rendered the new 01 route and 07 section without publication. The Mac lacked Docker, so the preview used a disposable tracked-file copy on Rotom; that copy was removed afterward.

## 2026-12-13 — Clarify RS governance and Rotom operations titles

- **Files changed:** `README.md`, `guide/PVE-and-Rotom-Total-Loss-Recovery.md`, `runbook/00-Rotom-Change-Log.md`, `runbook/06-Maintenance-and-Automation.md`, `runbook/09-RS-Change-History.md`, and `runbook/README.md`.
- **Status:** Documentation only / Implemented and verified in the active RS checkout. No installed helper, publisher, or live service changed.
- **Changes:** Title document 00 **RS Governance and Change Control** and document 06 **Rotom Operations, Monitoring, and Automation**; align their current entry-point labels. Keep filenames, owners, procedures, and protected dated history unchanged.
- **Evidence:** In the active checkout, runbook, document-link, guide, publisher, lint, and whitespace checks passed. The isolated pinned-image preview rendered both new navigation labels and preserved the existing 00 and 06 compatibility anchors without publication. The earlier disposable pilot passed the same checks.
- **Outstanding:** The legacy `00-Rotom-Change-Log.md` filename remains for link and helper compatibility; no independent human navigation trial was performed.

## 2026-12-13 — Clarify failed-backup onboarding route

- **Files changed:** `runbook/01-Rotom-Server-Inventory.md` and `runbook/09-RS-Change-History.md`.
- **Status:** Documentation only / Implemented and verified in the active RS checkout. No backup system or live service changed.
- **Changes:** Split the combined backup task-router row so a failed scheduled backup points to document 06's timer diagnosis while explicitly directing readers to document 05's Backup Preservation Rule. Recovery-point selection and Jared-executed backup planning still route to document 05. No operational procedure or backup system changed.
- **Evidence:** A read-only onboarding walkthrough found that the prior failed-backup route passed through document 05 before reaching the timer procedure in 06. In the active checkout, the direct route and safety-rule links passed the runbook, document-link, guide, publisher, lint, and whitespace checks. An isolated pinned-image preview rendered the updated router and history entry without publication. The existing website, NAS, and RS-maintenance routes remain unchanged.
- **Outstanding:** No independent human onboarding trial has been performed.

## 2026-12-13 — Add a reusable RS site preview

- **Files changed:** `runbook/00-Rotom-Change-Log.md`, `runbook/09-RS-Change-History.md`, `internals/publisher/README.md`, and `internals/publisher/preview-site.py`.
- **Status:** Implemented / Verified in the active RS checkout. No installed publisher or live service was changed.
- **Changes:** Added a disposable pinned-image site preview for the existing conditional publication check. The current four-command validation checklist and `rs` helper remain unchanged. The preview does not publish or modify live infrastructure.
- **Evidence:** The reduced candidate passed static checks and the isolated preview in a disposable clone at baseline `27c48fd`. A broken onboarding link and a missing expected rendered string failed as intended. In the active checkout, runbook, guide, publisher, lint, syntax, and whitespace checks passed; the document checker passed with its documented `--include` option for the not-yet-tracked script. The isolated pinned-image preview rendered documents 00 and 09, confirmed the affected content and legacy `change-history` anchor, and did not publish.
- **Outstanding:** The installed publisher copy remains separate; this task did not change it.

## 2026-12-13 — Improve RS maintenance and onboarding paths

- **Files changed:** `README.md`, `runbook/00-Rotom-Change-Log.md`, `internals/tooling/test-rr-runbooks`, and `runbook/09-RS-Change-History.md`.
- **Status:** Documentation only / Verified by repository and read-only host checks. No installed tool, publisher, service, or live configuration changed.
- **Changes:** Added a first-task route from the shared onboarding page to application and storage procedures, made the read-only evidence and authorization sequence explicit, and added a maintenance check for separately installed helper, publisher, and agent-instruction copies. Extended structural coverage for the onboarding routes.
- **Evidence:** On Rotom, the active `rs` helper matches its tracked source, the active global AI assistant instructions match their tracked backup, and the publisher timer is active. The numbered-runbook, guide, document-link, publisher, lint, and whitespace checks passed. An isolated build using the pinned site image rendered the onboarding routes and maintenance guidance; a read-only walkthrough reached the 02 website and 04 NAS-mount preflight and stop conditions.
- **Outstanding:** This check did not inspect Mac active copies or change installed components. Future changes affecting them require their own host-specific synchronization check.

## 2026-12-13 — Clean current RS routing and stale references

- **Files changed:** `.gitignore`, `architecture/Rotom-Architecture-Diagram.md`, `guide/PVE-and-Rotom-Total-Loss-Recovery.md`, `internals/tooling/test-rr-runbooks`, `runbook/01-Rotom-Server-Inventory.md`, `runbook/02-Docker-Services.md`, `runbook/03-Network-and-Domains.md`, `runbook/04-NAS-and-Storage.md`, `runbook/05-Backup-and-Restore.md`, `runbook/06-Maintenance-and-Automation.md`, `runbook/07-Users-and-Permissions.md`, `runbook/08-Rotom-Directory-Tree.txt`, and `runbook/09-RS-Change-History.md`.
- **Status:** Documentation only / Verified from tracked-source comparison and read-only checks. No service, storage, backup, installed tool, or live configuration was changed.
- **Changes:** Routed operational-document headers separately to document 00's maintenance contract and document 09's protected history; removed a repeated one-line maintenance instruction already owned by 00. Corrected the directory-tree and total-loss-guide labels, and made the architecture diagram's mixed evidence dates explicit. Recast a Command Center legacy-proxy sentence as dated evidence and linked to the current Caddy route. Replaced a vague helper recovery-copy claim with the exact historical Mac `rr` path and an availability limit. Added the current RS package name to `.gitignore` and structural checks for the history routes and retired proxy wording.
- **Evidence:** The tracked source map assigns maintenance to 00 and history to 09. The current network reference records Command Center's public Caddy route without an IP access list; the prior proxy row and generated file belong to the 2026-12-07 historical cutover. The 2026-10-16 history identifies the Mac `rr` recovery copy; a read-only search for `rs*` and `rr*` files in Rotom's `/usr/local/bin` and `/usr/local/sbin` returned only the installed `rs` and `rr` commands. A read-only count found 24 Compose definitions under `/srv/rotom/stacks`, matching the documented total. Required RS, guide, publisher, link, CLI, and isolated pinned-site-preview checks passed before publication.
- **Outstanding:** The Mac `rr` recovery-copy path was not rechecked on the Mac. Existing operational **Needs Verification** items remain with their owners; this cleanup did not turn them into verified current state.

## 2026-12-13 — Verify Mac RS helper synchronization

- **Files changed:** `runbook/06-Maintenance-and-Automation.md` and `runbook/09-RS-Change-History.md`; outside RS, Mac `/usr/local/bin/rs` and its local RS checkout.
- **Status:** Verified from Jared's Mac Terminal output; documentation only on Rotom. This closes the Mac-helper outstanding item in the earlier synchronization entry without rewriting that historical record.
- **Changes:** Jared fast-forwarded his clean Mac RS checkout from `4871e15` to `d553193` through `rs pull`, checked the tracked helper's shell syntax, and installed it as `root:wheel` mode `0755` at `/usr/local/bin/rs`. The existing `/usr/local/bin/rr` compatibility wrapper was not changed.
- **Evidence:** The supplied terminal transcript shows the fast-forward succeeded, `cmp /usr/local/bin/rs internals/tooling/rs` reported no difference, and the installed `rs check` passed: clean checkout, complete tracked `00`–`09` set, lint pass, GitHub fetch pass, and `main` matching `origin/main` at `d553193`.
- **Outstanding:** The Mac global AI assistant instructions were not inspected as part of this helper synchronization.

## 2026-12-13 — Synchronize installed RS helper and global instructions

- **Files changed:** `internals/agents/rotom-global-AGENTS.md`, `runbook/06-Maintenance-and-Automation.md`, and `runbook/09-RS-Change-History.md`; outside RS, `/home/jared/.former-ai/AGENTS.md` and `/usr/local/bin/rs`.
- **Status:** Implemented / Verified. The tracked global-instructions backup and this entry are documentation changes; the active global instructions and installed helper were updated separately.
- **Changes:** Updated the active global instructions to identify `00`–`09` as the Core Numbered Reference Set and `09` as protected history. Copied the active file into its tracked backup, including its existing AI Project Discovery guidance. Installed the already tracked RS helper at `/usr/local/bin/rs`, so its required-file and lint checks include `09`.
- **Evidence:** Before installation, the installed helper differed from the tracked implementation only in the `09` checks and their messages. The active instructions differed from their tracked backup only by the previously added AI Project Discovery section. After synchronization, byte comparisons and the helper's isolated CLI tests passed; the installed helper reported the complete `00`–`09` set in `rs check` after commit.
- **Outstanding:** The Mac-installed `rs` helper was not inspected or changed in this Rotom-only task.

## 2026-12-13 — Separate RS maintenance rules from protected change history

- **Files changed:** `AGENTS.md`, `README.md`, `guide/PVE-and-Rotom-Total-Loss-Recovery.md`, `internals/tooling/rs`, `internals/tooling/test-rr-runbooks`, `internals/tooling/test-rs-cli`, `runbook/00-Rotom-Change-Log.md`, `runbook/01-Rotom-Server-Inventory.md`, `runbook/08-Rotom-Directory-Tree.txt`, `runbook/09-RS-Change-History.md`, and `runbook/README.md`.
- **Status:** Documentation only / Verified.
- **Changes:** Kept document 00's path, maintenance contract, and history anchor; moved all prior dated entries verbatim into document 09. Updated the source map, onboarding and offline-recovery references, numbered-set checks, and `rs` helper for the ten-file core set. No Rotom service or other live configuration changed.
- **Evidence:** Starting checkout `863578f` was clean and `rs check` passed. The original 422,709 history bytes are an exact suffix of document 09. Updated runbook, document-link, guide, RS CLI, publisher, lint, whitespace, and document-checker self-tests passed. An isolated build with the pinned MkDocs image produced the existing 00 page and new 09 page; the old `#change-history` anchor, router link, and newest prior entry rendered.
- **Outstanding:** The active global AI assistant instructions and their tracked backup still describe the `00`–`08` core set, and the installed `rs` helper has not yet received the tracked update. These separately installed instruction and helper copies require their own authorized synchronization; the current runbook and tracked helper own the updated RS structure.

## 2026-12-13 — Clarify mutable Jared Wines website content revision

- **Files changed:** `runbook/00-Rotom-Change-Log.md`, `runbook/02-Docker-Services.md`, and `internals/tooling/test-rr-runbooks`.
- **Status:** Documentation only; current site content and public response verified on 2026-12-13.
- **Changes:** Removed the outdated `dfaf5a6` checkout revision from current-state guidance and directed operators to inspect the deployed checkout's `HEAD`. Updated the runbook assertion; preserved the original revision in the dated activation record.
- **Evidence:** The clean VM-local `jaredwines.com` checkout was at `3d1e34d` on 2026-12-13, and the public HTTPS homepage returned `200`. RS was clean and matched GitHub `main` before this documentation change.
- **Outstanding:** None.

## 2026-12-13 — Activate Jared Wines website and public HTTPS

- **Files changed:** `runbook/00-Rotom-Change-Log.md`, `runbook/01-Rotom-Server-Inventory.md`, `runbook/02-Docker-Services.md`, `runbook/03-Network-and-Domains.md`, `architecture/Rotom-Architecture-System.md`, `guide/Editing-Docker-Compose.md`, `guide/PVE-and-Rotom-Total-Loss-Recovery.md`, `internals/tooling/test-rr-runbooks`, and `internals/tooling/test-guides`.
- **Status:** Implemented and verified on 2026-12-13; RS updated to the new supported state.
- **Changes:** At Jared's direction, fast-forwarded the VM-local `jaredwines.com` content checkout from `b417f6c` to GitHub `main` at `dfaf5a6`, started its existing Nginx container, and added one enabled CaddyUI route from `jaredwines.com` to the existing loopback-only `127.0.0.1:7777` upstream with automatic SSL and forced HTTPS. Caddy serves a separate certificate for the domain. No Compose, DNS, firewall, router, or unrelated Caddy route was changed; RC was unchanged. The former disabled legacy proxy record was not restored.
- **Evidence:** The existing container was running with zero restarts, its read-only content mount and loopback publication matched Compose, and direct homepage and PDF requests returned `200`. Caddy's live route forwarded to `127.0.0.1:7777`; trusted local-SNI HTTPS returned the expected page with `200`, HTTP returned `308`, the PDF returned `200`, and the served certificate named `jaredwines.com` with validity through 2027-03-13. A Rotom-origin public URL check returned trusted HTTPS `200` at `68.8.40.225`; a [three-node off-network HTTP probe](https://check-host.net/check-report/5f18f2cek275) returned `200` from Iran, Italy, and Poland. Aloha's local-SNI HTTPS still returned `200`.
- **Outstanding:** The external probe checked status and address, not response-body identity or independent certificate-chain trust. No cellular-browser check was supplied. The observed current state replaces the older stopped/no-route references; dated historical entries remain historical.

## 2026-12-11 — Correct current RS findings from the accuracy audit

- **Files changed:** `runbook/00-Rotom-Change-Log.md`, `runbook/01-Rotom-Server-Inventory.md`, `runbook/02-Docker-Services.md`, `runbook/04-NAS-and-Storage.md`, `runbook/05-Backup-and-Restore.md`, `runbook/07-Users-and-Permissions.md`, `architecture/Rotom-Architecture-System.md`, and `internals/tooling/test-rr-runbooks`.
- **Status:** Documentation only; current guidance corrected from dated audit evidence. No service, storage, credential, backup, or access setting changed.
- **Changes:** Corrected Jellyfin's current Libraries bind modes: movies and shows are writable, while games is read-only. Removed current guidance implying that the October 15 root rollback helper and shared-bridge archives are available pending a retention decision. Corrected the current workstation name to **Blastoise** without rewriting the October 18 historical entry or resolving the separate PVE root-key identity question. Refreshed update descriptions and added checks for the corrected current mount, rollback, and name assertions.
- **Evidence:** The December 9 read-only audit inspected Docker mount modes, the reviewed Rotom Compose change `1a53fa6`, and the guest root filesystem; it found no exact historical helper or matching shared-bridge archives. The current Jellyfin Compose file was re-read on December 11 and still specifies writable movies/shows and read-only games. Jared confirmed the workstation spelling. Root-only and Docker runtime checks were not repeated on December 11 because sudo required interactive authentication in this shell.
- **Outstanding:** Historical backup snapshots or external media were not searched for the old rollback files. Confirm an incident-specific recovery source before relying on one. PVE root-key ownership remains unverified, as already recorded in document 07.

## 2026-12-09 — Close selected on-site recovery audit checklist

- **Files changed:** `runbook/00-Rotom-Change-Log.md`, `runbook/01-Rotom-Server-Inventory.md`, `runbook/05-Backup-and-Restore.md`, and `runbook/07-Users-and-Permissions.md`.
- **Status:** Verified dated PVE and live Rotom checks; owner-confirmed client access and authenticated application sign-in; documentation only.
- **Changes:** Recorded the selected checklist's completion, exact PVE Restic and VM-archive recovery evidence, live Infisical/local credential availability, and Jared's accepted exclusions. No live service, credential, repository, backup job, schedule, or retention setting changed.
- **Evidence:** Jared supplied `FULL_REPOSITORY_READ=PASS` and an isolated restore of 118 files from PVE Restic snapshot `89432d02`; the December 9 VMID 100 VMA `qmrestore` to disposable VMID `991` ended `TASK OK`, and its configuration was absent at follow-up. The application command reported present NAS mounts, running containers, local HTTP responses, Paperless no-issues and Seafile no-errors checks. Jared reported authenticated sign-in and working direct client recovery access. Rotom read-only checks retrieved representative Blastoise/Wartortle SSH and application secrets without displaying values and found local backup/certificate inputs.
- **Outstanding:** The chosen checklist is closed, but this is not a complete RS, restored-application, outage, or blank-hardware audit. No post-import Rotom Restic point has yet been verified for the personal Infisical project; the existing schedule was accepted without another check. Off-site protection remains outside Jared's accepted scope.

## 2026-12-09 — Clear Seafile personal SSH file history

- **Files changed:** `runbook/00-Rotom-Change-Log.md` and `runbook/07-Users-and-Permissions.md`.
- **Status:** Implemented and verified for the live Seafile library; physical block and backup erasure not verified.
- **Changes:** With Jared's approval, cleared the entire `shared-folder` library's older trash/history through Seafile's library-wide cleanup. Its newer `FileTrash` database records persisted, so all 16 rows for that exact library were also removed. Existing synchronized files were preserved. The active client keys and Infisical recovery secrets were not changed.
- **Evidence:** The exact `shared-folder` library ID and absent live `ssh-keys` folder were checked before cleanup. The older trash view had 12 entries, including two key-folder entries; the newer table had 16 rows, including three key-folder matches. Both views reported zero afterward. The current file remained present and `seaf-cli status` reported synchronized.
- **Outstanding:** Seafile storage blocks and NAS/Restic recovery points may retain historical bytes; no garbage collection or backup change was made. Existing project-access and independent-recovery checks remain separate.

## 2026-12-09 — Import personal SSH recovery files into Infisical

- **Files changed:** `runbook/00-Rotom-Change-Log.md`, `runbook/01-Rotom-Server-Inventory.md`, `runbook/05-Backup-and-Restore.md`, `runbook/07-Users-and-Permissions.md`, and `internals/tooling/test-rr-runbooks`.
- **Status:** Implemented and verified for live retrieval; staging cleanup complete, post-import backup unverified by Jared's choice.
- **Changes:** Created separate **Rotom Personal Recovery** Secrets Management project with `prod` folders for Blastoise and Wartortle. Stored 34 SSH client files as Base64 values after direct file input changed trailing line endings; this preserves exact bytes. The existing **Rotom Credentials** project and machine identity were not changed. Added recovery routing and instructions without recording secret values.
- **Evidence:** On 2026-12-09, personal CLI login succeeded; all 34 values decoded byte-for-byte to the staged files, and reconstructed private/public material matched for 13 pairs. The Rotom automation identity was denied access to the separate project. A second exact-byte comparison passed before all 34 protected Rotom staging files were removed; the live Seafile sync path was absent. The Restic timer remained enabled and active, with the next run scheduled for 2026-12-10 03:05 PST. Jared chose to rely on that schedule without a post-import backup check. No restored-instance authentication check was performed.
- **Outstanding:** Seafile trash/history was not inspected; recheck project membership and independent Rotom recovery access. Do not claim a post-import Restic recovery point until verified. The accepted on-site scope does not cover site-wide loss.

## 2026-12-08 — Accept on-site backup scope

- **Files changed:** `runbook/00-Rotom-Change-Log.md`, `runbook/05-Backup-and-Restore.md`, and `guide/PVE-and-Rotom-Total-Loss-Recovery.md`.
- **Status:** Documentation only; Jared decided not to pursue an off-site backup.
- **Changes:** Removed off-site protection from the active gap-closure checklist and maximum-readiness requirements. Recorded the accepted on-site scope and its site-loss limitation in the backup runbook and recovery guide. No backup, snapshot, repository, schedule, or live service changed.
- **Evidence:** Jared's decision in the current chat. No new recovery test was performed.
- **Outstanding:** Existing on-site recovery checks retain their documented evidence limits; a site-wide loss remains outside the accepted recovery scope.

## 2026-12-08 — Verify NAS snapshots and bounded Infisical recovery

- **Files changed:** `runbook/00-Rotom-Change-Log.md`, `runbook/01-Rotom-Server-Inventory.md`, `runbook/02-Docker-Services.md`, `runbook/03-Network-and-Domains.md`, `runbook/05-Backup-and-Restore.md`, `runbook/06-Maintenance-and-Automation.md`, `runbook/07-Users-and-Permissions.md`, `architecture/Rotom-Architecture-Diagram.md`, `architecture/Rotom-Architecture-System.md`, and `guide/PVE-and-Rotom-Total-Loss-Recovery.md`.
- **Status:** Verified dated evidence and documentation update. A scoped root-only Restic staging tree and Docker-internal recovery containers/network were created for the Infisical rehearsal, then removed; no production service, backup source, NAS data, schedule, or retention rule was changed.
- **Changes:** Replaced current pending claims for the first Cloud scheduled snapshot, Libraries audiobook-directory coverage, external authenticated Infisical access, and isolated Infisical startup with bounded results. Recorded Cloud and Libraries 128-snapshot count limits and daily schedules without treating the limits as guaranteed days or the small-file test as full application recovery. Preserved older change-log entries as their dated history.
- **Evidence:** Jared's December 8 UniFi Drive screenshots and NAS shell output identified Cloud recovery point `ecf6685a-61f0-4342-81db-56a98464e091` and Libraries point `12e5f7e4-67eb-4b2e-bbe4-bdd6d6ce0e22`; a Windows isolated Cloud-file download matched the NAS SHA-256, and the Libraries point contained a nonempty Paperless file and the audiobook directory. Jared's cellular screenshot showed signed-in access to the Infisical Rotom organization overview. A scoped `restic restore --verify` from snapshot `7be18512` verified 7,569 Infisical files; recovered PostgreSQL passed dump and relation checks, Redis responded, and recovered Infisical returned health `200` on an internal network without published ports. Exact recovery cleanup followed Jared's explicit approval; production health, backup timer, NAS mount, and zero failed units were rechecked. Documents 03 and 05 retain details and limits.
- **Outstanding:** Full Seafile/Paperless NAS payload and application/database consistency, audiobook file recovery, and authenticated sign-in or secret retrieval from the recovered Infisical instance remain unverified. The bounded full repository-pack procedure and off-site recovery remain separate gaps; no complete claim-by-claim RS audit is implied.

## 2026-12-08 — Correct and complete isolated Restic restore rehearsal

- **Files changed:** `runbook/00-Rotom-Change-Log.md`, `runbook/01-Rotom-Server-Inventory.md`, `runbook/05-Backup-and-Restore.md`, `guide/PVE-and-Rotom-Total-Loss-Recovery.md`, `architecture/Rotom-Architecture-System.md`, and `internals/tooling/test-rr-runbooks`.
- **Status:** Verified isolated rehearsal and documentation update. Only a root-only temporary restore tree and two disposable network-isolated database containers were created, then removed; production services, repository data, backup settings, schedules, and NAS state were unchanged.
- **Changes:** The read-only preflight and database validators now use the exact local image IDs of the running Paperless and RomM database containers; a configured tag can be missing while its image is still present. The staging cleanup command now uses exact-target, non-forced, one-filesystem removal, matching the tested safe cleanup. Recorded the completed snapshot restore and narrowed remaining recovery claims across the owning runbook and supporting overview, guide, and architecture. No image pull, retag, or live-container replacement occurred.
- **Evidence:** On 2026-12-08, `paperless-db` reported configured `postgres:18` but that tag was absent locally; both running image IDs were present. Snapshot `7be18512` (15.426 GiB) restored 54,230 objects and verified all 41,426 files. All 25 discovered SQLite databases passed full integrity checks; isolated Paperless PostgreSQL and RomM MariaDB copies passed readiness, native checks, and logical dumps without a network or published ports. Exact-target cleanup removed both containers and the staging tree; root capacity returned, the timer stayed active, the selected snapshot remained listed, and zero systemd units failed. [Document 05](05-Backup-and-Restore.md#6-recovery-critical-historical-evidence) retains details and limits.
- **Outstanding:** NAS-side snapshot and media recovery, authenticated application/Infisical recovery, PVE and off-site recovery, and the bounded full repository-pack check remain separate. A retained root-only legacy-proxy SQLite staging file was found in the snapshot although the current worker no longer stages it; decide its local retention separately without altering existing snapshots. The rehearsal did not prove these gates or every RS claim.

## 2026-12-08 — Record focused Arcane and external Infisical verification

- **Files changed:** `runbook/00-Rotom-Change-Log.md`, `runbook/01-Rotom-Server-Inventory.md`, `runbook/02-Docker-Services.md`, `runbook/03-Network-and-Domains.md`, `runbook/06-Maintenance-and-Automation.md`, `runbook/07-Users-and-Permissions.md`, and `architecture/Rotom-Architecture-System.md`.
- **Status:** Verified read-only findings; documentation only. No Rotom configuration or service state was changed.
- **Changes:** Recorded Arcane's authenticated settings API and database agreement that image event watching and project-symlink following are disabled, without calling this a functional failure. Recorded a dated three-node external HTTPS response for Infisical without claiming authenticated access or lasting availability. Preserved earlier Arcane UI and intended-setting evidence as history.
- **Evidence:** Arcane authenticated `GET /api/environments/0/settings` and read-only SQLite settings inspection on 2026-12-08; [Check-Host report `5df51603k21b`](https://check-host.net/check-report/5df51603k21b) at 2026-12-08 20:05 PST (India, Poland, and Sweden nodes each received HTTPS `200` via `68.8.40.225`).
- **Outstanding:** Confirm Arcane's desired settings and actual automation behavior; verify authenticated external Infisical sign-in and isolated restore. This probe did not inspect the response body or independently validate certificate trust. Cloud snapshots and other previously unverified audit items remain open; no full claim-by-claim proof was established.

## 2026-12-08 — Correct supported RS audit findings

- **Files changed:** `runbook/00-Rotom-Change-Log.md` through `runbook/08-Rotom-Directory-Tree.txt`, `architecture/Rotom-Architecture-Diagram.md`, `architecture/Rotom-Architecture-System.md`, `guide/PVE-and-Rotom-Total-Loss-Recovery.md`, `internals/tooling/test-rr-runbooks`, and `internals/tooling/test-guides`.
- **Status:** Documentation only; current-state corrections verified by read-only checks. No Rotom service, NAS, or application state was changed.
- **Changes:** Corrected last-exit dates, Cloud mount metadata, the scheduled Restic result, Paperless count, Caddy route count, retained alerting files, publisher-copy and topology claims, and the LAN DNS diagnostic. Added Arcane's persisted-settings readback and marked its watcher/symlink discrepancies; aligned architecture and recovery guidance, including Infisical and intentionally stopped services. Preserved dated historical records.
- **Evidence:** 2026-12-08 read-only Docker, systemd, mount/path metadata, DNS, Caddy, Paperless, Arcane, and Restic checks recorded in the external one-time audit report; selected state was rechecked before editing. The scheduled snapshot was listed, not restored. Jared approved these RS-only corrections on 2026-12-08.
- **Outstanding:** Reconcile Arcane watcher/symlink controls in the app; verify the named publisher copy only if an external exact path is supplied; independently observe Cloud snapshots, application/Infisical restores, off-network access, and other audit items still labeled unverified. The Homepage Jared Wines card is a separate live-state issue, unchanged here. The one-time audit did not establish individual proof for every RS statement.

## 2026-12-08 — Withdraw the saved accuracy audit plan

- **Files changed:** `runbook/00-Rotom-Change-Log.md`, `runbook/01-Rotom-Server-Inventory.md`, `internals/tooling/test-rr-runbooks`.
- **Status:** Documentation only; plan removed at Jared's request.
- **Changes:** Removed the audit-plan section, its task-router link, and its seven structural assertions from commit `c9a3db6`. Preserved the newer onboarding guidance and all other existing content. The earlier save-plan entry remains historical evidence, not a standing audit instruction; no replacement audit procedure was added.
- **Evidence:** Jared's removal request on 2026-12-08; the starting checkout was clean and synchronized at `5e1b9fd`, and baseline checks passed. The plan and assertions still matched the original additions before removal.
- **Outstanding:** None for removal. No accuracy audit or live Rotom change was performed.

## 2026-12-07 — Add RS onboarding and upkeep guidance

- **Files changed:** `README.md`; `runbook/00-Rotom-Change-Log.md`.
- **Changes:** Added a shared quick-start path for people and AI assistants, clarified the runbook's authority boundary, and added onboarding review triggers and two simple routing checks to the canonical maintenance contract.
- **Status:** Documentation only. No Rotom live state was changed.
- **Validation:** `test-rr-runbooks`, `test-rs-docs`, `rs lint`, and `git diff --check` passed; the onboarding links and routing checks were reviewed.

## 2026-12-07 — Save the approved RS accuracy audit plan

- **Files changed:** `runbook/00-Rotom-Change-Log.md`, `runbook/01-Rotom-Server-Inventory.md`, `internals/tooling/test-rr-runbooks`.
- **Status:** Documentation only; approved plan, audit not performed.
- **Changes:** Saved the plan in document 00, the existing governance and required-check owner, with a task route in 01 and structural checks for its scope and approval boundary. Preserved full current-claim coverage of 00–08, review of other tracked RS content within its authority, read-only checks with sudo only when needed, dated evidence, distinct finding categories, and Jared's approval before corrections.
- **Evidence:** Jared confirmed the requirements in his message as the approved version on 2026-12-07. The checkout had no existing accuracy audit plan and was clean and synchronized at `e97b34c` before editing; baseline RS checks passed. This records a plan, not new live-state verification.
- **Outstanding:** Execute the read-only audit as a separate task, report evidence and limitations, and obtain Jared's approval before any RS corrections. No live configuration or service change is part of this documentation task.

## 2026-12-07 — Clarify Infisical and local secret-file roles

- **Files changed:** `runbook/00-Rotom-Change-Log.md`, `01-Rotom-Server-Inventory.md`, `02-Docker-Services.md`, `07-Users-and-Permissions.md`, `internals/tooling/test-rr-runbooks`.
- **Status:** Documentation only; live boundaries verified.
- **Changes:** Added one credential-source rule in 07: the AI assistant retrieves authorized task credentials from Infisical, while services and bootstrap tools retain the exact protected local files they consume. Added a decision route in 01, aligned the Audiobookshelf login example in 02 and 07, and added focused runbook checks. Documented how to handle deliberate copies and mismatches without treating the stores as automatic mirrors.
- **Evidence:** Live Infisical, Command Center, and Audiobookshelf Compose and file metadata were inspected without reading values. Infisical and Command Center consume protected host files; Audiobookshelf retains a root-only unmounted recovery copy. No credential, owner, mount, or service was changed.
- **Outstanding:** None for this documentation clarification; service-specific credential changes still require their own authorization and verification.

## 2026-12-07 — Confirm cloud cleanup and retire current Bitwarden references

- **Files changed:** `runbook/00-Rotom-Change-Log.md`, `01-Rotom-Server-Inventory.md`, `07-Users-and-Permissions.md`.
- **Status:** User-confirmed cloud cleanup; documentation only in this task.
- **Changes:** Jared confirmed the former machine account was removed and the Bitwarden Trash was cleaned up. Removed now-obsolete Bitwarden status from the current inventory and access guidance. The dated entries below retain the migration and retirement evidence.
- **Evidence:** Jared's confirmation in chat; no independent authenticated cloud verification was available. Rotom-local access removal and Infisical lookup were verified in the prior retirement task.
- **Outstanding:** None for current Rotom Bitwarden use. Older encrypted Restic snapshots may retain local-file copies until normal retention expires. Separate Infisical recovery, off-network reachability, and authenticated browser-login checks remain unverified.

## 2026-12-07 — Record Bitwarden machine-account removal

- **Files changed:** `runbook/00-Rotom-Change-Log.md`, `01-Rotom-Server-Inventory.md`, `07-Users-and-Permissions.md`.
- **Status:** User-confirmed cloud change; documentation only in this task.
- **Changes:** Jared reports removing the former **Rotom AI assistant** machine account from the Bitwarden website. Current RS no longer lists machine-account removal as pending; the older retirement entry remains dated evidence of the state before Jared's confirmation.
- **Evidence:** Jared's confirmation in chat. Rotom has no local Bitwarden token, CLI, or CLI cache; this task had no independent authenticated cloud access to verify the account deletion.
- **Outstanding:** Permanent deletion of the 17 retired secrets from Bitwarden Trash was not confirmed. Older encrypted Restic snapshots may retain local-file copies until normal retention expires. Infisical recovery, off-network reachability, and authenticated browser-login checks remain unverified.

## 2026-12-07 — Retire Rotom's Bitwarden source and local access

- **Files changed:** `runbook/00-Rotom-Change-Log.md`, `01-Rotom-Server-Inventory.md`, `05-Backup-and-Restore.md`, `07-Users-and-Permissions.md`.
- **Status:** Implemented / Verified, with cloud-account cleanup outstanding.
- **Changes:** Removed the 17 Rotom source secrets and their Bitwarden project from the active cloud listing; removed the local machine token, `bws` binary, and Jared/root CLI caches. Infisical is the sole current Rotom credential lookup path. Historical entries below remain dated evidence.
- **Evidence:** All 17 source values matched their Infisical counterparts in memory without printing them; direct Infisical retrieval succeeded. Bitwarden's active secret and project listings were empty after deletion. The local token, binary, and cache paths were absent afterward; the Infisical credential file retained `root:jared` mode `0640`.
- **Outstanding:** Delete the **Rotom AI assistant** machine account in the Bitwarden web app to revoke its token, and permanently delete the 17 retired secrets from Trash if immediate cloud erasure is desired; neither action is available through the installed machine-account CLI. The token may remain valid in Bitwarden until revoked, though its project and active secrets are gone. Older encrypted Restic snapshots may retain local-file copies until normal retention expires. Isolated Infisical restore, off-network reachability, and authenticated browser login remain unverified.

## 2026-12-07 — Deploy Infisical and migrate Rotom credentials

- **Files changed:** `runbook/00-Rotom-Change-Log.md`, `01-Rotom-Server-Inventory.md`, `02-Docker-Services.md`, `03-Network-and-Domains.md`, `05-Backup-and-Restore.md`, `06-Maintenance-and-Automation.md`, `07-Users-and-Permissions.md`, `08-Rotom-Directory-Tree.txt`.
- **Status:** Implemented / Verified with outstanding recovery and retirement checks.
- **Changes:** Clarified the exact-new-Compose-file RC registration rule; recorded the pinned three-container Infisical Platform stack, public CaddyUI route, Homepage card, and direct Infisical CLI credential workflow. Bitwarden remains an unchanged rollback source at Jared's direction. No MCP server or custom lookup helper is used.
- **Evidence:** RC commits `86bf136` and `e2ddf17`; direct Infisical status and public trusted HTTPS returned `200`, HTTP redirected `308`; Homepage API displayed its card and the Homepage container reached the endpoint; 17 Infisical keys, values, notes, and supported metadata matched the Bitwarden source in memory. The project-only machine identity completed disposable read/write/delete checks and a direct CLI lookup matched the source without printing the value. The protected CLI file is `root:jared` mode `0640`; the scheduled Restic include list covers `/srv` and its exclude list does not exclude Infisical.
- **Outstanding:** No isolated Infisical restore, independent off-network reachability check, or authenticated browser-login test has been completed. The next scheduled backup has not run since this deployment. Do not retire Bitwarden access until Jared handles that separately. Infisical free edition rejected a machine-identity trusted-IP restriction; its local credential file remains protected.

## 2026-12-07 — Set Jared's sudo authentication timeout to 120 minutes

- **Files changed:** `runbook/00-Rotom-Change-Log.md`, `runbook/07-Users-and-Permissions.md`.
- **Status:** Implemented / Verified; RS documentation only.
- **Changes:** Recorded Jared's current Rotom sudo authentication timestamp timeout of 120 minutes and global timestamp type in the identity/access reference.
- **Evidence:** On Rotom, `visudo -c` parsed the complete sudoers configuration successfully, and `sudo -l` reported `timestamp_type=global, timestamp_timeout=120` for Jared. The sudoers rule was changed before this RS update; no additional live configuration was changed during documentation work.
- **Outstanding:** None.

## 2026-12-07 — Use the RS checkout as the sole working source

- **Status:** Documentation only; decision recorded from Jared.
- **Files changed:** `AGENTS.md`, `README.md`, `runbook/00-Rotom-Change-Log.md`, `01-Rotom-Server-Inventory.md`, `06-Maintenance-and-Automation.md`, `runbook/README.md`, `08-Rotom-Directory-Tree.txt`, `architecture/README.md`, `guide/README.md`, `guide/PVE-and-Rotom-Total-Loss-Recovery.md`, `internals/agents/README.md`, `internals/agents/rotom-global-AGENTS.md`, `internals/tooling/test-rr-runbooks`; active `/home/jared/.former-ai/AGENTS.md` instructions.
- **Changes:** Jared uses the Rotom Support checkout resolved by `rs path` at `/home/jared/rotom-support`. Removed current instructions requiring a separate Available Sources copy or manual replacement. RS delivery uses `rs`; the public portal follows the pushed GitHub `main` revision automatically. Older entries below retain historical context and are superseded on this point by this decision.
- **Evidence:** Jared's explicit clarification. No live Rotom service or configuration changed.
- **Outstanding:** None.

## 2026-12-07 — Reorganize RS by task and authoritative owner

- **Status:** Documentation and repository-validation implementation only. Starting point: clean, synchronized `main` at `858afd0`; no pre-existing uncommitted work. No live Rotom configuration, backup, service, or installed helper/publisher was changed by this task. The normal RS push remains eligible for automatic website publication.
- **Files changed:** root `README.md`; `runbook/README.md` and all numbered `runbook/00-Rotom-Change-Log.md`, `01-Rotom-Server-Inventory.md`, `02-Docker-Services.md`, `03-Network-and-Domains.md`, `04-NAS-and-Storage.md`, `05-Backup-and-Restore.md`, `06-Maintenance-and-Automation.md`, `07-Users-and-Permissions.md`, `08-Rotom-Directory-Tree.txt`; `architecture/README.md`, `Rotom-Architecture-Diagram.md`, `Rotom-Architecture-System.md`; `guide/README.md`, `Editing-Docker-Compose.md`, `PVE-and-Rotom-Total-Loss-Recovery.md`; `internals/tooling/README.md`, `test-rr-runbooks`, `test-guides`. Added `internals/tooling/test-rs-docs`; removed only the empty `architecture/.gitkeep`.
- **Coverage:** All 39 previously tracked files reviewed. Twenty existing files edited, one empty placeholder removed, one checker added; eighteen files unchanged: `.gitignore`, repository `AGENTS.md`, `internals/README.md`, both `internals/agents/` files, all nine `internals/publisher/` files, and tooling `rs`, `rr`, `test-rs-cli`, `test-rr-cli`. The nine numbered owners and all document paths remain. Governance authority, agent instructions, installed tooling, publication configuration, and protected prior history are preserved.
- **Organization:** Added future-content placement and one required-validation policy in 00. Made the shared operational order explicit: authority/safety, task routing, procedures, current reference, uncertainty, historical evidence. Updated display titles for 00, 02, and 06, task routes, and descriptive section titles while retaining legacy anchors. Homepage remains in 06 for every card type, with its approved documented exception when a non-Docker service has no supported HTTP monitor; Docker registration remains in 02.

| Original location | Current home and preservation |
|---|---|
| 01 detailed Seafile server, client, and backup paragraphs | 02 server/Seahub contract; 05 protection and restore evidence; 06 client state and synchronization evidence; 01 now routes to them |
| 02 application workflows mixed with reference; persistence inside networking | Procedures grouped before reference; persistence and protected-mount facts in service contracts; monitoring policy and the Seerr exception in 06 |
| 03 CaddyUI procedure, route table, and cutover observations together | Route procedure before current tables; retired/cutover evidence after current uncertainty; current and historical route counts distinguished |
| 04/05/06 duplicated identity, schedule, protection, and validation detail | Identities in 07; schedules in 06; protection/retention/evidence in 05; required RS validation in 00, with action-critical inputs retained |
| 05 and 08 repeated recovery proofs and snapshot counts | Dated proof retained in 05; 08 retains topology and recovery-artifact paths plus owner pointers |
| 06 buried Homepage/publication procedures and DDNS under Arcane; 07 buried credentials | Prominent procedures and routers; separate DDNS/client/native-service references; credential procedure before reference |
| Architecture System request/protection diagrams duplicated in Architecture Diagram | Shared diagrams in Architecture Diagram, including the unique CaddyUI relationship; System retains explanatory tables and dated evidence |
| Total-loss guide Phase 1 PVE commands | Unchanged commands after replacement-PVE storage setup in Phase 6; all 21 phase identifiers and offline recovery inputs retained |

- **Corrections and evidence:** Reconciled the backup procedure and recovery prompt with 05's existing no-exception AI preservation rule; manual backup-system actions remain Jared-executed. Split production-candidate activation from final acceptance to remove a circular prerequisite. Matched three guest/two PVE NFS contracts, seven Libraries consumers, Cloud/Seafile/Audiobookshelf dependencies, retired NAS boundaries, public portal wording, Mac helper status, and stopped-service descriptions to their existing runbook evidence. Corrected the Compose guide's `caddy` folder and required RC review/commit/push gate. Separated RomM writable storage from file-delivery routing without inventing Caddy directives. Brought the already-recorded PVE root-key uncertainty into 07's outstanding list.
- **Verified:** Runbook and guide checks, the new tracked-document checker and its success/failure fixtures, offline RS lint/whitespace checks, publisher source-selection tests, and an isolated build using the pinned MkDocs image passed. Rendered local page/fragment links and published raw-file/source selection passed. Compared moved operational rules and command blocks; original dated change history remains byte-for-byte unchanged. Walked Homepage registration, RC editing, website/access diagnosis, seven-consumer NAS recovery, backup boundaries, credentials, publication, and total-loss phase gates. These are documentation walkthroughs, not new live recovery rehearsals.
- **Outstanding:** Existing operational uncertainties remain labeled in their owners, including the missing bounded repository-integrity-check procedure, exact RomM Caddy delivery configuration, and specific backup/NAS/application acceptance evidence. This reorganization does not resolve them by assumption. Available Sources replacement remains manual by Jared.
- **Recovery:** Use baseline `858afd0` and the section map above to prepare reviewed corrective file changes, validate them, then complete `rs commit`, `rs check`, and `rs push`. Do not reset history, force-push, bypass a safety failure, or overwrite unrelated work. Website recovery remains owned by 06.

## 2026-12-07 — Move Homepage card standard to monitoring guidance

- **Files changed:** `00-Rotom-Change-Log.md`, `01-Rotom-Server-Inventory.md`, `02-Docker-Services.md`, `06-Maintenance-and-Automation.md`, `internals/tooling/test-rr-runbooks`.
- **Status:** Documentation only.
- **Changes:** Moved the all-card standard to document 06, whose scope owns Homepage and monitoring guidance. Added an inventory task-router entry, linked Docker application registration to the general standard, and retained Docker-specific availability and deployment guidance in document 02. This makes explicit that card wording and ordering rules apply regardless of the underlying service type.
- **Evidence:** Canonical-owner review of runbook roles and current Homepage configuration. The current Homepage card changes and their verification are recorded in the prior entry below.
- **Outstanding:** Available Sources replacement remains manual by Jared.

## 2026-12-07 — Add bloat and evidence-date review criteria

- **Files changed:** `00-Rotom-Change-Log.md`, `internals/tooling/test-rr-runbooks`.
- **Status:** Documentation only.
- **Changes:** Made review for retrieval-impeding repetition and clear evidence dates an explicit part of the RS quality standard; required consolidation to preserve unique evidence, context, and safeguards. Extended repository checks for the policy and dated architecture claims.
- **Evidence:** Tracked RS review; runbook and guide checks, `rs lint`, and `git diff --check` passed.
- **Outstanding:** Subjective bloat review remains a human judgment; no safe automatic size threshold was identified. Available Sources replacement remains manual by Jared.

## 2026-12-07 — Standardize Homepage card content and ordering

- **Files changed:** `00-Rotom-Change-Log.md`, `02-Docker-Services.md`, `internals/tooling/test-rr-runbooks`.
- **Status:** Implemented / Verified.
- **Changes:** Applied the approved card title, concise noun-phrase description, placement, and ordering standard to the current Homepage cards. Added the standard for future and revised cards to the canonical registration procedure, identified the live card configuration file, and clarified that it is appdata outside the tracked RC allowlist. Added regression assertions for the standard.
- **Evidence:** Live `services.yaml` YAML parsed inside the Homepage container; all 35 cards had descriptions; the Libraries order and PVE `siteMonitor` were verified; the PVE monitor returned HTTP 200 from inside Homepage; the Homepage container was healthy and its page returned HTTP 200. A backup of the prior card configuration was retained at `services.yaml.before-card-standard-20261207`.
- **Outstanding:** Available Sources replacement remains manual by Jared.

## 2026-12-07 — Clarify dated architecture evidence and topology wording

- **Files changed:** `00-Rotom-Change-Log.md`, `architecture/Rotom-Architecture-System.md`, `08-Rotom-Directory-Tree.txt`, `internals/tooling/test-rr-runbooks`.
- **Status:** Documentation only.
- **Changes:** Marked the architecture service table as a dated orientation snapshot, distinguished dated observations from current RS facts, added brief entries for documented post-snapshot services, and corrected a sentence boundary in the current directory tree.
- **Evidence:** Compared the architecture inventory with current runbooks 01–04; `test-rr-runbooks`, `test-guides`, `rs lint`, `test-rs-cli`, `test-rr-cli`, publisher source-selection tests, and `git diff --check` passed.
- **Outstanding:** The architecture summary is not a live service-health audit; runbooks remain canonical for current state. Available Sources replacement remains manual by Jared.

## 2026-12-07 — Set RS audience and quality policy

- **Files changed:** `00-Rotom-Change-Log.md`, `01-Rotom-Server-Inventory.md`, `README.md`, `AGENTS.md`, `runbook/README.md`, `architecture/README.md`, `guide/README.md`, `internals/README.md`, `internals/tooling/test-rr-runbooks`.
- **Status:** Documentation only.
- **Changes:** Set the runbook's primary audience as AI assistants and the audience for all other current and future RS areas as AI assistants and humans. Added a shared quality rule to preserve accuracy, completeness, safety, evidence, useful context, and authority boundaries, and made audience fit part of future RS maintenance.
- **Evidence:** Adopted policy from Jared; `test-rr-runbooks`, `test-guides`, `rs lint`, and `git diff --check` passed.
- **Outstanding:** Available Sources replacement remains manual by Jared.

## 2026-12-07 — Rename Seafile sync folder and enable API-token access

- **Files changed:** `00-Rotom-Change-Log.md`, `01-Rotom-Server-Inventory.md`, `05-Backup-and-Restore.md`, `06-Maintenance-and-Automation.md`, and `08-Rotom-Directory-Tree.txt`.
- **Status:** Implemented / Verified.
- **Changes:** Updated the Seafile CLI sync location to `/home/jared/seafile/shared-folder` and documented the system-level `seafile-client-jared.service` unit, which runs as `jared`. Enabled `ENABLE_GET_AUTH_TOKEN_BY_SESSION` in persistent Seahub configuration.
- **Evidence:** The setting was checked, the Seafile container restarted and remained healthy, direct HTTP and local-SNI HTTPS returned redirects, and `seaf-cli status` reported the library synchronized at the lowercase path. The NAS guard passed before restart. The authenticated profile page was not independently checked.
- No credentials or token values are recorded here.

## 2026-12-07 — Clarify when a Caddy route is needed

- **Files changed:** `02-Docker-Services.md`, `03-Network-and-Domains.md`
- **Status:** Documentation only
- **Changes:** Clarified that CaddyUI routes are for operator-facing web UIs reached by a `*.rotom.casa` hostname; background-only applications and internal companion containers do not need routes. Preserved the existing public-by-default policy.

## 2026-12-07 — Generalize AI terminology and guide credential lookup

- **Files changed:** `00-Rotom-Change-Log.md`, `07-Users-and-Permissions.md`.
- **Status:** Documentation only.
- **Changes:** Set **AI assistant** as the general term in current RS instructions, reserving product names for product-specific procedures, exact resource names, and historical evidence. Added guidance to use the matching Rotom Bitwarden login when a task reaches a login prompt or clear authentication failure, with stop conditions for unrelated errors or rejected/missing credentials.
- **Evidence:** RS wording and diff review. No credentials were retrieved or changed.
- **Outstanding:** None. Available Sources replacement remains manual by Jared.

## 2026-12-07 — Protect backups and schedules from AI changes

- **Status:** Documentation policy only; no live backup jobs or repositories changed.
- **Changes:** Clarified that AI agents must leave all Rotom and PVE Restic/VM backups and their settings alone, including schedules and job enablement. Existing scheduled jobs must keep running; their configured retention may prune older backups. AI should inspect read-only and report concerns to Jared.
- **Supersedes:** The preceding backup preservation entry's wording that allowed an explicit-authorization exception or implied AI could leave live schedule changes for later authorization.
- **Outstanding:** Existing schedules retain their current automatic pruning behavior. No live settings or schedules were changed.

## 2026-12-07 — Protect existing Restic and VM backups from AI changes

- **Status:** Documentation policy only; no live backup jobs or repositories changed.
- **Changes:** Added a rule prohibiting AI agents from altering existing Rotom/PVE Restic snapshots, repository data, or VM archives, including launching configured retention/prune jobs. Clarified that backup inspection is read-only for AI and that Jared must authorize live changes to backup behavior. Updated documents 05 and 06 to match.
- **Outstanding:** Existing scheduled Rotom Restic, PVE Restic, and VM backup policies retain automatic cleanup behavior. Jared must authorize live policy changes if scheduled cleanup must also be prevented.

## 2026-12-07 — Remove the CaddyUI compatibility redirect

- **Files changed:** `00-Rotom-Change-Log.md`, `03-Network-and-Domains.md`.
- **Status:** Implemented / Verified.
- **Changes:** Removed the obsolete CaddyUI compatibility route. `caddy.rotom.casa` is now the only configured CaddyUI hostname. Updated the current route inventory while retaining the cutover results as historical evidence.
- **Evidence:** The exact Advanced Route row was removed from CaddyUI's SQLite database; its startup synchronization removed the matching route from Caddy's active configuration. The independent CaddyUI route remains in both. Local trusted HTTPS returned CaddyUI's expected `303` login redirect at `caddy.rotom.casa` and the standard `404` fallback at the removed hostname. The temporary root-only database backup passed `quick_check` and was removed after verification.
- **Outstanding:** None for this route removal. Available Sources replacement remains manual by Jared.

## 2026-12-07 — Document Bitwarden credential lookup

- **Files changed:** `00-Rotom-Change-Log.md`, `07-Users-and-Permissions.md`.
- **Status:** Documentation only.
- **Changes:** Added a safe lookup procedure for finding a requested secret by key name, retrieving it by ID, and parsing its `User:` and `Password:` value lines without displaying or logging credential contents. The procedure explicitly excludes changes during lookup.
- **Evidence:** RS diff review and the requested format decision in chat. No Bitwarden secret or token was accessed or changed for this documentation update.
- **Outstanding:** None. Available Sources replacement remains manual by Jared.

## 2026-12-07 — Combine Bitwarden application login secrets

- **Files changed:** `00-Rotom-Change-Log.md`, `01-Rotom-Server-Inventory.md`, `07-Users-and-Permissions.md`.
- **Status:** Implemented / Verified.
- **Changes:** Adopted one Bitwarden secret per application login, with `User:` and `Password:` lines in the value, a `ROTOM_<SERVICE>[_<ACCOUNT>]_CREDENTIALS` name, and a useful non-secret note. Converted 16 app logins in Rotom Credentials by updating their username entries and removing the 15 superseded password-only entries. Retained the separate Restic password secret unchanged.
- **Evidence:** Bitwarden SDK verification confirmed all 16 combined secret names, values, and notes in memory; the final project inventory contained 17 keys, including the unchanged Restic password key. No credential values were displayed or recorded. The Restic password value was not read.
- **Outstanding:** None for the Bitwarden conversion. Available Sources replacement remains manual by Jared.

## 2026-12-07 — Remove obsolete SQLite backup input and verify backup

- **Files changed:** `00-Rotom-Change-Log.md`, `05-Backup-and-Restore.md`.
- **Status:** Implemented / Verified from Jared-supplied output.
- **Changes:** Recorded removal of the obsolete required SQLite input from the installed Restic worker. The six remaining database inputs and checks, backup scope, and retention settings were preserved. Updated the current backup status and evidence.
- **Evidence:** Jared supplied the worker contents with the obsolete input absent; `sudo bash -n` returned without a syntax error; the manual launcher saved automatic snapshot `685317f7` on 2026-12-07 at 14:25:39, then completed retention and prune (`done`).
- **Outstanding:** The next scheduled timer-triggered backup has not yet been verified. Available Sources replacement remains manual by Jared.

## 2026-12-07 — Document Bitwarden credential workflow

- **Files changed:** `00-Rotom-Change-Log.md`, `01-Rotom-Server-Inventory.md`, `07-Users-and-Permissions.md`.
- **Status:** Documentation implemented; credential-file import completed; secret names standardized and verified; access policy updated per Jared's direction.
- **Changes:** Added when/how guidance, the `ROTOM_<SERVICE>[_<ACCOUNT>]_<FIELD>` naming rule, and a task-router link. Imported all 31 username/password fields from Jared's credential file into Rotom Credentials, skipping existing matching entries and preserving the unrelated CaddyUI secret. The Rotom AI assistant machine account retains Can read, write access only to this project. Retrieval of a requested credential needs no separate per-lookup approval; writes require Jared's explicit direction.
- **Evidence:** The protected credential file was mode `0600` and owned by `jared`. Final `bws secret list` showed 32 unique project keys: the 31 source fields and the existing CaddyUI entry; no test key remained. Verification used key names only; no credential values were displayed or recorded. Jared confirmed to keep read/write access. No retrieval test was performed after Jared removed the disposable test secret.
- **Outstanding:** If retrieval testing is needed later, use a disposable noncritical test secret and remove it afterward. Available Sources replacement remains manual by Jared.

## 2026-12-07 — Add CaddyUI route procedure and remove retired proxy references

- **Files changed:** `00-Rotom-Change-Log.md`, `01-Rotom-Server-Inventory.md`, `02-Docker-Services.md`, `03-Network-and-Domains.md`, `04-NAS-and-Storage.md`, `05-Backup-and-Restore.md`, `06-Maintenance-and-Automation.md`, `07-Users-and-Permissions.md`, `08-Rotom-Directory-Tree.txt`, `architecture/Rotom-Architecture-Diagram.md`, `architecture/Rotom-Architecture-System.md`, `guide/Editing-Docker-Compose.md`, `guide/PVE-and-Rotom-Total-Loss-Recovery.md`, `internals/tooling/test-rr-runbooks`.
- **Status:** Documentation only; the separate live backup-worker issue was not changed.
- **Changes:** Added an installed-version-matched, step-by-step procedure for adding and verifying a CaddyUI web UI route, linked from the task router and Docker application registration workflow, and removed retired product references throughout tracked RS content while retaining generic historical context. Recorded the backup worker's obsolete required SQLite source and missing file as a separate unresolved maintenance issue.
- **Verification:** `internals/tooling/test-rr-runbooks`, `internals/tooling/rs lint`, `internals/tooling/test-guides`, and `git diff --check` passed. A tracked-file search found no remaining retired product name or container path. CaddyUI form labels were checked against the installed v2.71.0 source. Read-only inspection found the backup timer enabled and the required database path absent; the worker's SQLite preflight exits when a required source is missing. A successful timer-triggered backup was not verified.
- **Outstanding:** Review and update the live backup worker, then verify a successful snapshot in a separately scoped maintenance task. Available Sources replacement remains manual by Jared.

## 2026-12-07 — Remove retained legacy proxy appdata

- **Files changed:** `00-Rotom-Change-Log.md`, `01-Rotom-Server-Inventory.md`, `02-Docker-Services.md`, `03-Network-and-Domains.md`, `06-Maintenance-and-Automation.md`, `08-Rotom-Directory-Tree.txt`.
- **Status:** Implemented / verified.
- **Changes:** Jared removed the legacy proxy appdata directory after the direct deletion was blocked in the prior execution. Reconciled current references; preserved earlier entries as evidence of the state at that time. The pre-cutover Restic snapshot remains the legacy proxy recovery copy.
- **Evidence:** Jared reported the exact removal command completed and its `test ! -e` check printed `legacy proxy appdata removed`. A follow-up check confirmed the legacy proxy appdata and empty stack directories are absent. No legacy proxy container exists.
- **Outstanding:** None for legacy proxy appdata removal. Available Sources replacement remains manual by Jared.

## 2026-12-07 — Clarify Restic password handling

- **Files changed:** `00-Rotom-Change-Log.md`, `05-Backup-and-Restore.md`, `07-Users-and-Permissions.md`.
- **Status:** Documentation only; no Rotom or PVE credential file or backup configuration was changed.
- **Changes:** Clarified that routine work must not change or rotate a Restic repository password, while Jared may authorize copying its value into the dedicated protected Rotom Bitwarden Secrets Manager project. Local credential files remain root-only; values must never appear in chat, logs, documentation, or other routine evidence.
- **Evidence and limitations:** This records Jared's explicit handling instruction. No Restic password value was read or verified, and no copy to Bitwarden was confirmed by this documentation change.

## 2026-12-07 — Disable forced CaddyUI TOTP

- **Files changed:** `00-Rotom-Change-Log.md`, `01-Rotom-Server-Inventory.md`, `02-Docker-Services.md`, `03-Network-and-Domains.md`, `06-Maintenance-and-Automation.md`.
- **Status:** Implemented / verified.
- **Changes:** Disabled CaddyUI's global TOTP requirement at Jared's request. Per-user TOTP remains available. Added the exact, scoped legacy proxy appdata deletion procedure, including preflight and impact, after the prior shell safety check blocked permanent deletion; appdata itself remains pending Jared running that command.
- **Evidence:** CaddyUI v2.71.0 source confirms the single Settings → Security TOTP policy writes the canonical and deprecated setting keys in lockstep. A root-only SQLite online backup was created and passed `PRAGMA quick_check`; both policy keys now read `0`, and the only admin account has TOTP disabled. CaddyUI's public login page returned `200` with trusted TLS after the change. the appdata was still present at that time; its later removal is recorded above.
- **Outstanding:** At that point Jared had not yet removed the appdata; the later removal is recorded in the newer entry above. Available Sources replacement remains manual by Jared.

## 2026-12-07 — Remove legacy proxy mounts and retire certificate renewal references

- **Files changed:** `00-Rotom-Change-Log.md`, `01-Rotom-Server-Inventory.md`, `02-Docker-Services.md`, `03-Network-and-Domains.md`, `06-Maintenance-and-Automation.md`, `08-Rotom-Directory-Tree.txt`.
- **Status:** Implemented / verified in part; legacy proxy appdata deletion remains incomplete.
- **Changes:** Removed all six read-only legacy proxy certificate mounts from the reviewed Caddy Compose definition and recreated only Caddy. Updated current guidance to state that Caddy owns certificate renewal and legacy proxy is retired. Removed the empty legacy proxy stack directory. The legacy proxy appdata directory contained the retired database, logs, and certificate material; a shell safety check rejected its permanent deletion, so it was left intact.
- **Evidence:** RC commit `38c2d54` was pushed. Caddy is healthy with no legacy proxy mounts. Trusted HTTPS checks after recreation passed for `rotom.casa`, `caddy.rotom.casa`, Home Assistant, Audiobookshelf, PVE, and Aloha Millworks. The Caddy-managed wildcard certificate `*.rotom.casa` is valid through 2027-03-07. No legacy proxy container exists; its stack directory is empty and its Compose definition is absent.
- **Outstanding:** Remove the legacy proxy appdata directory after the deletion action is available through a permitted safe path. Available Sources replacement remains manual by Jared.

## 2026-12-07 — Complete legacy proxy-to-Caddy migration

- **Files changed:** `runbook/00-Rotom-Change-Log.md`, `runbook/01-Rotom-Server-Inventory.md`, `runbook/02-Docker-Services.md`, `runbook/03-Network-and-Domains.md`, `runbook/05-Backup-and-Restore.md`, `runbook/08-Rotom-Directory-Tree.txt`, `internals/tooling/test-rr-runbooks`.
- **Status:** Implemented / verified; CaddyUI TOTP enrollment remains for Jared's first admin login.
- **Changes:** Replaced legacy proxy with host-networked Caddy/CaddyUI. Caddy now serves the 20 active legacy proxy routes (18 `*.rotom.casa` routes, apex, and Aloha Millworks) plus public `caddy.rotom.casa`; the disabled `jaredwines.com` record was not activated. Preserved the public-by-default wildcard policy, redirect/SSE/streaming/RomM/PVE route behavior, and legacy proxy database/certificate files for rollback. Retired the legacy proxy container and removed its tracked RC definition; RC commits `0590e55`, `d1cc691`, and `989b7d3` were pushed. The last adds the Audiobookshelf hostname to Homepage local proxy resolution so its monitor and the CaddyUI monitor reach Caddy from the Homepage container. Added consistent SQLite staging for `caddyui.db`.
- **Evidence:** All 21 HTTPS route probes returned trusted TLS and expected application responses; all 21 HTTP probes returned `308`. The served wildcard certificate is Let's Encrypt `*.rotom.casa`, observed valid through 2027-03-07; Caddy obtained it through Cloudflare DNS-01. Caddy admin API listens only on loopback. CaddyUI forced TOTP is enabled and the first-login path requires authenticator enrollment. Pre-cutover Restic snapshot `2f3ade86` contains staged CaddyUI and legacy proxy databases and retained legacy proxy certificate files; SQLite quick checks passed. The live legacy proxy container is absent, Caddy is healthy, Homepage was recreated from the reviewed configuration and is healthy, both new route host mappings are present, RC contains 23 Compose definitions, and RC is clean after push.
- **Outstanding:** Jared must complete CaddyUI authenticator enrollment on first admin login. The rollback window remains open; retain legacy proxy appdata and certificate files. Available Sources replacement remains manual by Jared.

## 2026-12-07 — Retire Master Interview

- **Files changed:** `runbook/00-Rotom-Change-Log.md`, `runbook/01-Rotom-Server-Inventory.md`, `runbook/02-Docker-Services.md`, `runbook/03-Network-and-Domains.md`, `runbook/05-Backup-and-Restore.md`, `runbook/08-Rotom-Directory-Tree.txt`, `internals/tooling/test-rr-runbooks`.
- **Status:** Implemented / verified locally.
- **Changes:** Retired the Master Interview Compose project, legacy proxy host `32`, Homepage card and monitor, container, image, Docker network, loopback listener, appdata, private release archive, résumé copy, and dedicated legacy proxy config and logs. RC commit `0797c68` was pushed. The shared wildcard certificate and DNS, Restic snapshots, VM backups, and their normal retention were unchanged. legacy proxy retains its deleted-record and audit history.
- **Evidence:** The RC working tree is clean; legacy proxy host `32` is marked deleted and its generated host file is absent; Nginx configuration passed and Command Center still returned `200`; Homepage's live services response has no Interview card. No Interview container, image, network, `8791` listener, dedicated directories, or host-32 files remain. Local-SNI HTTPS for `interview.rotom.casa` fails TLS before serving a page.
- **Outstanding:** Available Sources replacement remains manual by Jared.

## 2026-12-07 — Set public-by-default Rotom subdomain policy and propose Caddy migration

- **Files changed:** `runbook/00-Rotom-Change-Log.md`, `runbook/01-Rotom-Server-Inventory.md`, `runbook/02-Docker-Services.md`, `runbook/03-Network-and-Domains.md`
- **Status:** Proposed / Documentation only
- **Changes:** Recorded Jared's standing policy that every configured `*.rotom.casa` proxy route is public over HTTPS by default, now and in the future, unless he explicitly names it as private. Clarified that the planned `caddy.rotom.casa` CaddyUI login is publicly reachable but requires sign-in while Caddy's admin API stays private. Added the proposed legacy proxy-to-Caddy migration to document 03, including use and renewal of the current SSL certificates, inventory and tests, cutover, rollback, and legacy proxy removal after acceptance. Updated the Docker application registration guidance and task router to point to the policy owner.
- **Evidence:** Jared's explicit instruction in the 2026-12-07 conversation. This entry records a policy and migration proposal, not an implemented Caddy deployment, certificate transfer, route change, or legacy proxy removal.
- **Outstanding:** Verify the complete live legacy proxy configuration and certificate renewal mechanism before migration. Available Sources replacement remains manual by Jared.

## 2026-12-07 — Rename Audiobookshelf root login

- **Files changed:** `00-Rotom-Change-Log.md`, `02-Docker-Services.md`, `07-Users-and-Permissions.md`, `internals/tooling/test-rr-runbooks`.
- **Status:** Implemented / Verified.
- **Changes:** Renamed the existing Audiobookshelf root account from `jared` to `jwines760@gmail.com` without changing its password or permissions. Updated the service procedure and ownership reference to the current username and password-file purpose.
- **Evidence:** Authenticated the existing root account with the updated local password, changed its username through the deployed Audiobookshelf user API, and verified a fresh login and `/api/me` identity using the same account ID. Audiobookshelf rotates credentials and invalidates existing sessions on username changes; clients may need to sign in again. No password value was recorded.
- **Outstanding:** None for the rename.

## 2026-12-07 — Deploy public Audiobookshelf with NAS uploads

- **Files changed:** `00-Rotom-Change-Log.md`, `01-Rotom-Server-Inventory.md`, `02-Docker-Services.md`, `03-Network-and-Domains.md`, `04-NAS-and-Storage.md`, `05-Backup-and-Restore.md`, `06-Maintenance-and-Automation.md`, `07-Users-and-Permissions.md`, `08-Rotom-Directory-Tree.txt`, `internals/tooling/test-rr-runbooks`.
- **Status:** Implemented / Verified for service, NAS upload, playback, proxy route, and Homepage; backup and external-vantage limits below.
- **Changes:** Added Audiobookshelf to Libraries with a pinned image, UID:GID `127:5000`, loopback upstream, VM-local configuration/metadata, and a non-creating writable NAS bind at `/mnt/nas-libraries/audiobooks`. Created its Audiobooks library and protected initial root account. Added legacy proxy host `33` at `audiobookshelf.rotom.casa`, forced HTTPS and WebSockets with streaming upload settings, plus a Homepage Libraries card. Extended NAS boot recovery checks/eligibility and Restic's consistent SQLite staging. Added the operational procedure, task routing, ownership, storage, network, and backup references. RC commits `0a7c803`, `59a8353`, and `4919c86` record the reviewed Compose state.
- **Evidence:** Exact Libraries NFS source and read/write state, numeric ownership and write access, Compose validation, running container, trusted local-SNI and hostname-resolved HTTPS, Nginx configuration test, public-hostname authenticated upload to the NAS, indexed library item, HTTP `206` audio playback, and Homepage site monitor `200` passed. Synthetic test media and its library record were removed. Restic automatic snapshot `d25d01a8` completed with prune success, contains Audiobookshelf's consistent staged SQLite database, and that copy passed `quick_check`.
- **Outstanding:** No independent external-network browser probe, isolated Restic restore, boot-time recovery exercise, or exact NAS snapshot coverage/recovery point for the new audiobook directory was verified. Available Sources replacement remains manual by Jared.

## 2026-12-07 — Remove unused legacy proxy access lists

- **Files changed:** `00-Rotom-Change-Log.md`, `03-Network-and-Domains.md`, `architecture/Rotom-Architecture-System.md`, `architecture/Rotom-Architecture-Diagram.md`, `guide/PVE-and-Rotom-Total-Loss-Recovery.md`.
- **Status:** Implemented / Verified.
- **Changes:** Soft-deleted legacy proxy access lists `1` (Rotom Docs trusted LAN) and `2` (Command Center trusted access) after confirming neither was assigned to an active proxy host or custom location. Removed obsolete current-state references to the retired Docs proxy rule.
- **Evidence:** A private SQLite backup passed `quick_check` before the change. Afterward, legacy proxy reported zero visible access lists and zero active references; the live database passed `quick_check`, `nginx -t` passed, and local HTTPS checks for Support and Command Center each returned `200`.
- **Outstanding:** Available Sources replacement remains manual by Jared.

## 2026-12-07 — Open Command Center route and retire Docs name

- **Files changed:** `00-Rotom-Change-Log.md`, `03-Network-and-Domains.md`, `architecture/Rotom-Architecture-System.md`, `guide/Editing-Docker-Compose.md`.
- **Status:** Implemented / Verified for proxy reachability; interactive sign-in remains unverified.
- **Changes:** Removed Command Center's legacy proxy access list from host `28` while preserving its loopback-only upstream, password-file login, wildcard certificate, and unbuffered events location. Corrected literal `\n` sequences in its saved advanced proxy configuration so legacy proxy can regenerate a valid host file. Adopted `support.rotom.casa` as the sole documentation address and retired the already-deleted `docs.rotom.casa` proxy route; reconciled current references without changing historical entries.
- **Evidence:** A failed first regeneration was restored from the exact host-file backup. The corrected legacy proxy regeneration passed `nginx -t`; its database row has access list `0` and online status, and an unauthenticated Command Center session returned `authenticated: false`. External US HTTPS `HEAD` probes reached all 18 active subdomains and the apex with trusted TLS; Command Center changed from `403` to `200`, Support remained `200`, and Docs failed TLS with no active route. Local HTTPS `GET` checks returned expected pages or redirects for all 19 active names after the change. External HTTP `HEAD` probes showed that the shared default host redirects both Docs and an unused name to `rotom.casa`.
- **Outstanding:** Authenticated browser functions from outside the LAN were not tested. Available Sources replacement remains manual by Jared.

## 2026-12-04 — Deploy public Master Interview

- **Files changed:** `00-Rotom-Change-Log.md`, `01-Rotom-Server-Inventory.md`, `02-Docker-Services.md`, `03-Network-and-Domains.md`, `05-Backup-and-Restore.md`, `08-Rotom-Directory-Tree.txt`, `internals/tooling/test-rr-runbooks`.
- **Status:** Implemented / verified locally and by Jared on cellular.
- **Changes:** Added the reviewed Platform Compose definition and local `linux/amd64` image, isolated appdata and read-only résumé mount, legacy proxy host `32`, and a Homepage Platform card after Command Center. Jared explicitly replaced the original password requirement with public, unauthenticated access, including the API, résumé, and PDF exports. A host-specific exact-root proxy rule permits browser navigation marked cross-site without changing other app routes; the upstream remains loopback-only. The release archive and image remain local/private.
- **Evidence:** RC commit `1c471d9` was pushed; the container is healthy, local-SNI HTTPS with a trusted wildcard certificate returned `200`, HTTP redirected to HTTPS, and a cross-site API request returned `403`. Homepage's live services response contains the card. Jared confirmed the app loads on cellular with Wi-Fi disabled. An isolated test instance generated both PDF editions and retained saved data across app-only recreation. Rotom Restic snapshot `dec72abb` completed retention/prune and a scoped verified restore matched the Compose, archive, and résumé. Disposable test and restore copies were removed.
- **Outstanding:** Public access permits anyone to read the résumé and use or delete interview workspace data; there is no application login. Production workspace persistence was not exercised with user data; the isolated instance was. Available Sources replacement remains manual by Jared.

## 2026-11-13 — Publish PVE web interface

- **Files changed:** `00-Rotom-Change-Log.md`, `03-Network-and-Domains.md`, `architecture/Rotom-Architecture-System.md`, `architecture/Rotom-Architecture-Diagram.md`, `guide/Editing-Docker-Compose.md`.
- **Status:** Implemented / Verified.
- **Changes:** At Jared's explicit direction, changed legacy proxy host `23` for `pve.rotom.casa` from trusted-LAN access list `1` to no access list, making the PVE web interface public. Its HTTPS `192.168.1.68:8006` upstream, wildcard certificate `24`, forced TLS, and WebSocket support are unchanged. The legacy `docs.rotom.casa` redirect remains trusted-LAN restricted.
- **Evidence:** The final legacy proxy record has `access_list_id = 0`, its generated configuration contains no allow/deny access block, `nginx -t` passed before reload, and public-hostname HTTPS and direct-PVE probes returned `200` with trusted TLS. Recoverable pre-change legacy proxy database and host-23 configuration copies were retained beside the active files.
- **Outstanding:** PVE's administration login page is now publicly reachable; maintain strong PVE authentication and review exposure after any legacy proxy, router, or DNS change. Available Sources replacement remains manual by Jared.

## 2026-11-13 — Publish Rotom Support portal

- **Files changed:** `00-Rotom-Change-Log.md`, `01-Rotom-Server-Inventory.md`, `03-Network-and-Domains.md`, `architecture/Rotom-Architecture-System.md`, `architecture/Rotom-Architecture-Diagram.md`, `guide/Editing-Docker-Compose.md`, `internals/publisher/README.md`.
- **Status:** Implemented / Verified.
- **Changes:** At Jared's explicit direction, changed legacy proxy host `27` for `support.rotom.casa` from trusted-LAN access list `1` to no access list, making the canonical Support portal public while retaining its HTTPS-only legacy proxy route and loopback-only `127.0.0.1:8082` upstream. PVE host `23` and the legacy `docs.rotom.casa` redirect remain trusted-LAN restricted.
- **Evidence:** Before the change, a mobile cellular request returned legacy proxy `403`. The final legacy proxy record has `access_list_id = 0`, its generated configuration contains no allow/deny access block, `nginx -t` passed before and after reload, and direct and public-hostname HTTPS probes returned `200` with a trusted wildcard certificate. Recoverable pre-change legacy proxy database and host-27 configuration copies were retained beside the active files.
- **Outstanding:** The canonical Support portal is publicly readable; review its published content before placing any sensitive operational detail in RS. Available Sources replacement remains manual by Jared.

## 2026-11-10 — Correct Seerr approval and cancellation behavior

- **Files changed:** `00-Rotom-Change-Log.md`, `01-Rotom-Server-Inventory.md`, `02-Docker-Services.md`, `internals/tooling/test-rr-runbooks`.
- **Status:** Implemented / verified; cancellation procedure documented.
- **Changes:** Corrected Seerr's existing Sonarr and Radarr entries so each is its respective default server, then restarted only Seerr. Recorded that the sole Seerr account is its owner and therefore auto-approves its own requests. Recorded the current manual cancellation path: removing a Seerr request does not cancel an already-sent *arr/qBittorrent delivery.
- **Evidence:** Sanitized configuration inspection found both existing *arr entries had `isDefault: false`; each is now `true`. Seerr restarted healthy and returned its expected loopback redirect. Read-only database and service-log evidence showed one owner account and automatically approved requests sent to both Sonarr and Radarr.
- **Outstanding:** A separate non-admin Seerr/Jellyfin requester account is required to establish a manual-approval queue. No custom Seerr-to-qBittorrent cancellation integration exists; deleting an active torrent and its payload remains an explicit, target-scoped destructive *arr/qBittorrent action. The original ticket remains in progress until its manual-approval acceptance criterion is met. Available Sources replacement remains manual by Jared.

## 2026-11-10 — Deploy and verify Seerr media request portal

- **Files changed:** `00-Rotom-Change-Log.md`, `01-Rotom-Server-Inventory.md`, `02-Docker-Services.md`, `03-Network-and-Domains.md`, `05-Backup-and-Restore.md`, `07-Users-and-Permissions.md`, `08-Rotom-Directory-Tree.txt`, `internals/tooling/test-rr-runbooks`.
- **Status:** Implemented / verified, with intentionally deferred user-facing acceptance checks.
- **Changes:** Added Libraries Seerr at `seerr.rotom.casa`: a pinned, rootless, loopback-only container with VM-local configuration; legacy proxy HTTPS route; and one Homepage Docker-health card. Seerr is linked to the existing Jellyfin, Radarr, and Sonarr services. Its request policy is intended to require administrator approval; no notification workflow was introduced.
- **Evidence:** The container is healthy; direct and local-SNI HTTPS checks returned `200`; the legacy proxy route uses wildcard certificate `24`, forced HTTPS, and no access list, matching the Jellyfin/Sonarr exposure policy. A Seerr library scan matched six Jellyfin media records. Rotom Restic snapshot `eeb209e6` completed at 2026-11-10 19:53 PST after retention/prune and contains Seerr configuration paths. RC commit `61d274c` was pushed.
- **Outstanding:** Jared intentionally deferred manual-approval readback, availability UI review, and a real request/download/import/Jellyfin delivery test. Do not initiate one without explicit authorization. The current live Docker inventory has fourteen volumes, whereas the prior runbook recorded two named volumes; identify their ownership and desired state in a separately authorized review. Available Sources replacement remains manual by Jared.

## 2026-11-09 — Deploy and verify Sambee SMB-drive access

- **Files changed:** `00-Rotom-Change-Log.md`, `01-Rotom-Server-Inventory.md`, `02-Docker-Services.md`, `03-Network-and-Domains.md`, `05-Backup-and-Restore.md`, `07-Users-and-Permissions.md`, `08-Rotom-Directory-Tree.txt`, `internals/tooling/test-rr-runbooks`.
- **Status:** Implemented and verified.
- **Changes:** Deployed Platform Sambee at `files.rotom.casa` for authenticated, separate personal SMB-drive connections. Added the loopback-only service, legacy proxy HTTPS/WebSocket route, Homepage card, protected Sambee state, consistent SQLite staging in Rotom Restic Backup, and a read-only, persisted browser compatibility override that selects Sambee's buffered upload fallback.
- **Evidence:** Sambee was healthy with direct and local-SNI HTTPS `200` responses; its SQLite `quick_check` passed; the Restic worker completed successfully and an exact staged database restore passed `quick_check`; and Jared confirmed a real browser upload after the compatibility change. RC commits `b147d76` (service) and `37f9a7f` (upload compatibility) were pushed.
- **Outstanding:** Revalidate the browser-asset override whenever the pinned Sambee image changes. Available Sources replacement remains manual by Jared.

## 2026-11-08 — Verify resilient Seafile startup after Cloud automount failure

- **Files changed:** `00-Rotom-Change-Log.md`, `01-Rotom-Server-Inventory.md`, `02-Docker-Services.md`, `03-Network-and-Domains.md`, `04-NAS-and-Storage.md`, `06-Maintenance-and-Automation.md`, `08-Rotom-Directory-Tree.txt`.
- **Status:** Implemented and verified.
- **Changes:** Corrected Seafile's boot path after a Cloud automount failure skipped the service before its guard could run. `rotom-seafile.service` now activates the existing `/mnt/nas-cloud/seafile-data` automount with a read-only preflight, then runs the exact-source, sentinel, and disposable-write guard. It retries guarded startup every 30 seconds for up to 15 minutes; it never starts containers against a missing, incorrect, or read-only export. The prior hard `RequiresMountsFor` dependency was removed because it prevented that retry path.
- **Evidence:** The initial reboot recorded `mnt-nas\\x2dcloud.mount` failed before Seafile received an invocation, leaving the direct listener unavailable and the proxy at `502`. After the targeted systemd correction, a subsequent reboot activated the exact Cloud NFSv3 export read/write, completed both preflight and guard, and started healthy Seafile, MariaDB, and Redis containers. The direct and local-SNI routes each returned the expected `302` sign-in redirect.
- **Outstanding:** The Cloud NAS first scheduled snapshot and isolated NAS-file restore remain pending. Available Sources replacement remains manual by Jared.

## 2026-11-08 — Record verified Rotom Seafile client

- **Files changed:** `00-Rotom-Change-Log.md`, `01-Rotom-Server-Inventory.md`, `05-Backup-and-Restore.md`, `06-Maintenance-and-Automation.md`, `08-Rotom-Directory-Tree.txt`.
- **Status:** Implemented and verified.
- **Changes:** Recorded the user-scoped Seafile CLI client and its single `shared-folder` library at `/home/jared/Seafile/shared-folder`. The boot-enabled client service runs as `jared`; it is separate from the guarded Platform server stack and does not use the NAS library-data mount.
- **Evidence:** Read-only audit found the client unit enabled and active, private `jared:jared` home/configuration and sync directories, one registered library with status `synchronized`, completed synchronization cycles against `https://cloud.rotom.casa`, and healthy server, database, Redis, and proxy route.
- **Outstanding:** Client version `9.0.13` is functioning but should be reviewed for a separate upgrade. The Cloud NAS first scheduled snapshot and isolated NAS-file restore remain pending.

## 2026-11-08 — Deploy guarded Seafile Cloud service

- **Files changed:** `00-Rotom-Change-Log.md`, `01-Rotom-Server-Inventory.md`, `02-Docker-Services.md`, `03-Network-and-Domains.md`, `04-NAS-and-Storage.md`, `05-Backup-and-Restore.md`, `06-Maintenance-and-Automation.md`, `08-Rotom-Directory-Tree.txt`.
- **Status:** Implemented and verified.
- **Changes:** Commissioned Platform Seafile CE at `cloud.rotom.casa` with a loopback legacy proxy route, local MariaDB/Redis/configuration/secrets, and NAS-resident Seafile library payload at `/mnt/nas-cloud`. Added a guarded systemd startup contract, Homepage Docker-status entry, daily application-only MariaDB dumps, and the related current-state documentation.
- **Evidence:** Exact Cloud NFS source, sentinel, and writable behavior were verified; Seafile was healthy locally and returned the expected public HTTPS sign-in redirect; Jared verified administrator login and upload/download. The guard prevented Seafile startup when the mount returned read-only after reboot. A corrected dump was protected by Restic and restored successfully into a disposable network-isolated MariaDB container.
- **Outstanding:** Observe the first scheduled Cloud NAS snapshot and perform an isolated NAS-file restore; client sync was not independently exercised in this task.

## 2026-11-08 — Require one Homepage health indicator per Docker application

- **Files changed:** `00-Rotom-Change-Log.md`, `02-Docker-Services.md`, `internals/tooling/test-rr-runbooks`.
- **Status:** **Documentation only / Adopted decision.** No Rotom, Docker, Homepage, proxy, DNS, certificate, or network change was made.
- **Changes:** Tightened the Docker-application onboarding contract so every independently operated application card renders exactly one Homepage availability indicator. An authorized operator-facing HTTP(S) endpoint uses only `siteMonitor`; a background-only application or one without that endpoint uses only Docker status. The two mechanisms are mutually exclusive, preventing duplicate status circles.
- **Evidence:** Jared's 2026-11-08 decision after the newly added Seafile card displayed both a Docker-status and site-monitor circle. Structural validation preserves the one-indicator rule.
- **Outstanding:** Correct the existing Seafile card through a separately authorized targeted Homepage-configuration change; this documentation update establishes the rule but does not alter live Homepage configuration. Available Sources replacement remains manual by Jared.

## 2026-11-08 — Adopt Docker application placement and Homepage registration contract

- **Files changed:** `00-Rotom-Change-Log.md`, `01-Rotom-Server-Inventory.md`, `02-Docker-Services.md`, `03-Network-and-Domains.md`, `internals/tooling/test-rr-runbooks`.
- **Status:** **Documentation only / Adopted decision.** No Rotom, Docker, Homepage, proxy, DNS, certificate, or network change was made.
- **Changes:** Established the onboarding contract for every newly deployed Docker application: assign exactly one of the five current service domains; use that domain's approved Compose, appdata, and, when required, secrets roots; and add one matching Homepage entry. Background-only applications receive status-oriented entries, while dependent companion containers are represented by their parent application unless separately operated. Classification and Homepage registration do not authorize any listener, hostname, legacy proxy route, DNS, TLS, access-list, or public-exposure change.
- **Evidence:** Jared's 2026-11-08 adoption decision. The task-router link, Docker contract, network guardrail, and structural validation now preserve the decision.
- **Outstanding:** Apply the contract to future deployments; it does not retroactively modify existing workloads or Homepage cards. Available Sources replacement remains manual by Jared.

## 2026-11-08 — Retire Nextcloud AIO deployment

- **Files changed:** `00-Rotom-Change-Log.md`, `02-Docker-Services.md`.
- **Status:** **Implemented / Verified, with retained protected state.** The active AIO service was retired; this RS update makes no additional live-system change.
- **Changes:** Removed the tracked RC Nextcloud AIO Compose project in RC commit `7c7bf0f`; disabled only legacy proxy host `29` for `cloud.rotom.casa` while retaining shared certificate `24`; removed the Homepage Platform card; and removed the two Nextcloud NFS automount contracts and empty local mountpoints. The AIO runtime, its two Docker networks, and listeners `127.0.0.1:8083` and `127.0.0.1:11000` are absent.
- **Evidence:** Post-retirement checks found no `nextcloud-aio-*` containers or networks, no listeners on the retired ports, no Nextcloud Homepage API entry, no Nextcloud fstab entries or mountpoints, a disabled legacy proxy host `29`, and a clean pushed RC worktree. The environment blocked permanent deletion of the dedicated NAS payload and AIO volumes.
- **Outstanding:** The unmounted `Nextcloud` and `Nextcloud_Backup` NAS payloads, the Borg repository, and eight `nextcloud_aio_*` volumes remain retained for a separately executed manual destructive purge. NAS snapshots/recycle retention remain outside this verification. Available Sources replacement remains manual by Jared.

## 2026-10-26 — Record the completed-media import and seeding contract

- **Files changed:** `00-Rotom-Change-Log.md`, `01-Rotom-Server-Inventory.md`, `02-Docker-Services.md`, `internals/tooling/test-rr-runbooks`.
- **Status:** **Implemented / Verified.** This RS update records the live qBittorrent, Radarr/Sonarr, and Jellyfin behavior established earlier in the task; the documentation step makes no additional live-system change.
- **Changes:** Recorded the final global qBittorrent policy: completed torrents seed for 30 minutes and then stop, while ratio and inactive-seeding limits remain disabled. Documented why that window is required with the intentionally read-only Radarr/Sonarr torrent bind, the ordered diagnosis path from torrent payload through application import to Jellyfin detection, and the safe handling of invalid executable payloads.
- **Evidence:** The prior one-minute limits left both completed torrents stopped after two seconds of recorded seeding. Radarr repeatedly selected a move for the stopped movie and failed on the read-only torrent source. After disabling those limits and resuming the movie, Radarr selected a non-destructive import, fell back from hardlink to copy, registered the complete 10,139,834,162-byte movie, and Jellyfin refreshed the final movie path. The invalid show torrent contained only a `.exe`; it and its payload were deleted, Sonarr blocklisted the release, and a replacement search across three configured indexers returned no reports. Final API readback verified the adopted 30-minute time limit with ratio and inactivity limits disabled.
- **Outstanding:** South Park S29E04 remains monitored without a file because no valid replacement release was available at verification time. Revalidate the import contract if qBittorrent share limits, Radarr/Sonarr completed-download handling, or the read-only torrent bind changes. Available Sources replacement remains manual by Jared.

## 2026-10-24 — Record Fran's verified PVE SSH key access

- **Files changed:** `00-Rotom-Change-Log.md`, `06-Maintenance-and-Automation.md`, `07-Users-and-Permissions.md`.
- **Status:** **Implemented / Verified.** This records the supplied final PVE access state; this RS task makes no live-system change.
- **Changes:** Fran's Mac now has a dedicated PVE Ed25519 identity authorized for her existing PVE `fran` account. Its `pve` alias uses PVE's documented LAN address because that Mac could not resolve hostname `pve`; the configuration explicitly constrains authentication to the PVE identity and does not use root access. Fran's Rotom SSH access remains a separate pending verification.
- **Evidence:** The supplied macOS command output shows PVE hostname `pve` and user `fran` from `ssh -o BatchMode=yes -o PasswordAuthentication=no pve 'hostname; whoami'`, following successful public-key installation for `fran`.
- **Outstanding:** Verify Fran's separate Rotom SSH key and key-only login before documenting Rotom authorization. Available Sources replacement remains manual by Jared.

## 2026-10-24 — Deploy and protect Command Center

- **Files changed:** `00-Rotom-Change-Log.md`, `01-Rotom-Server-Inventory.md`, `02-Docker-Services.md`, `03-Network-and-Domains.md`, `05-Backup-and-Restore.md`, `07-Users-and-Permissions.md`, `08-Rotom-Directory-Tree.txt`, and `internals/tooling/test-rr-runbooks`.
- **Status:** **Implemented / Verified.** Added Command Center as a supported Platform service, its private legacy proxy route and Homepage card, a container-UID ownership exception, and transactionally consistent Rotom Restic staging.
- **Changes:** RC commit `b31ef0d` added the immutable linux/amd64 image digest, loopback-only listener, exact appdata/password-file binds, and Homepage hostname override. Live legacy proxy host `28` uses the wildcard certificate and dedicated access list `2`: loopback, trusted LAN, and only Homepage's current `172.18.0.2` monitor identity; `/api/events` disables proxy buffering. Homepage now places Command Center immediately after Arcane. The Restic worker stages `command-center-library.db` with SQLite's online-backup API before each snapshot.
- **Evidence:** Direct health returned Command Center `1.2.1`, schema `2`; local-SNI HTTPS and Homepage's monitor returned `200`, while a simulated non-trusted source returned `403`. HTTPS login produced an `HttpOnly`, `SameSite=Lax`, `Secure` cookie. Harmless create, search, Markdown export, import, two-session SSE, restart, and forced-recreation checks passed; sessions expired while data persisted. An application-generated SQLite backup passed `quick_check` and an isolated-container restore. Restic snapshot `3c5ea6b7` completed retention/prune successfully, and its exact staged Command Center database restored with `--verify`, passed `quick_check`, and contained both harmless test records. Final repository validation, commit, and push results are recorded by the completion workflow.
- **Outstanding:** Revalidate legacy proxy access list `2` if Homepage's container IP changes. The three unrelated containers already stopped since 2026-10-20 18:01–18:02 PDT and two unused Arcane-created volumes from 2026-10-21 remain an explicit pre-existing RS/live discrepancy; this task did not restart or remove them. A visual trusted-LAN browser session was not available to AI assistant, so HTTPS application/API behavior and Homepage's rendered service payload were verified instead. Available Sources replacement remains manual by Jared.

## 2026-10-24 — Adopt the Linear ticket activation contract

- **Files changed:** `AGENTS.md`, `internals/agents/rotom-global-AGENTS.md`, `internals/tooling/test-rr-runbooks`, `00-Rotom-Change-Log.md`, and `01-Rotom-Server-Inventory.md`. The active `~/.former-ai/AGENTS.md` is synchronized outside RS.
- **Status:** **Documentation only / Adopted operational policy.** No live Rotom service or application configuration was changed.
- **Changes:** Established `Work on ticket JAR-<number>` and `Resume ticket JAR-<number>` as the canonical start-or-resume instructions for a current Linear ticket. The contract defines authorization boundaries, live-state and RS reconciliation, resumption, meaningful Linear updates, conditional RS closeout, completion criteria, and stop conditions. Repository and global agent instructions plus the task router point to this single canonical owner.
- **Evidence:** Jared approved the final contract and authorized the RS and global-instruction update. The pre-change RS worktree was clean and current with `origin/main`. Inspection found that the active global instructions contained the current RC terminology while their tracked reference backup did not; this update reconciles that pre-existing drift before adding the activation pointer. Repository validation, global/reference byte comparison, final RS checks, commit, and push results are recorded by the completion workflow.
- **Outstanding:** Available Sources replacement remains manual by Jared.

## 2026-10-22 — Recover Libraries read/write access and blocked Radarr import

- **Files changed:** `00-Rotom-Change-Log.md`, `04-NAS-and-Storage.md`.
- **Status:** **Implemented / Verified.**
- **Changes:** Recorded the targeted recovery branch for an exact active Libraries NFS mount that unexpectedly reports read-only despite non-read-only configured options. The repair remounts only that confirmed filesystem read/write and explicitly stops for wrong-source, NAS/export, or active-writer incidents. Recorded the verified incident outcome: the read/write remount restored media-library writes, and Radarr successfully imported the previously blocked completed movie without changing Compose, NAS export configuration, ownership, permissions, or ACLs.
- **Evidence:** Live `findmnt` showed the configured Libraries NFSv3 source active as `ro`, while `findmnt --fstab` retained `defaults`; the targeted `mount -o remount,rw /mnt/nas-libraries` then reported `rw`. Both Libraries systemd unit layers and the affected containers were active. Radarr's completed-download scan finished successfully and recorded one 5,317,225,975-byte movie file. The individual qBittorrent item's inconsistent completion state was handled as a one-off manual import and does not establish a general qBittorrent configuration change.
- **Outstanding:** Investigate NAS/export state if the Libraries mount reverts to read-only. Available Sources replacement remains manual by Jared.

## 2026-10-20 — Remove retired ticket history

- **Files changed:** `00-Rotom-Change-Log.md`.
- **Status:** **Documentation only.**
- **Changes:** Removed retired ticket-associated historical entries, ticket-derived artifact/path references, and the obsolete active-ticket command at Jared's direction.
- **Evidence:** Jared's 2026-10-20 decision to delete the tickets; repository search confirms no remaining ticket-identifier or ticket-history placeholder in this file.
- **Outstanding:** None. Available Sources replacement remains manual by Jared.

## 2026-10-20 — Record verified post-reset recovery points

- **Files changed:** `00-Rotom-Change-Log.md`, `01-Rotom-Server-Inventory.md`, `05-Backup-and-Restore.md`, and `08-Rotom-Directory-Tree.txt`.
- **Status:** **Implemented / Verified.**
- **Changes:** Recorded the verified recovery coverage rebuilt after the intentional reset: two Rotom Restic snapshots, two PVE Restic snapshots, and one Rotom VMID 100 VMA archive. The existing repositories, workers, timers, and native Proxmox job remained enabled throughout; historical recovery-test evidence remains historical.
- **Evidence:** Jared supplied final Restic listings showing Rotom snapshots `7998f4f6` and `f6cae3c8`, PVE snapshots `75c4b19a` and `00600860`, and the sole PVE VMA listing `vzdump-qemu-100-2026_10_20-19_01_20.vma.zst` at 34,853,099,624 bytes. The manual VZDump job logged successful completion at 19:09:16 PDT after streaming 100 GiB.
- **Outstanding:** These new recovery points have not yet completed a fresh full-data Restic check, isolated restore, or VMA verification; retain the earlier exercises only as historical evidence. NAS snapshots and the historical raw NVMe image remain outside this reset. Available Sources replacement remains manual by Jared.

## 2026-10-20 — Record intentional backup reset and console banners

- **Files changed:** `00-Rotom-Change-Log.md`, `01-Rotom-Server-Inventory.md`, `05-Backup-and-Restore.md`, `06-Maintenance-and-Automation.md`, and `08-Rotom-Directory-Tree.txt`.
- **Status:** **Implemented / Verified.**
- **Changes:** Recorded Jared's intentional reset of retained Rotom Restic, PVE Restic, and Rotom VM VMA backup data while preserving the existing repository configuration, workers, timers, and `rotom-vm-daily` job. Recorded the retained PVE local recovery-staging tree, removal of the obsolete VMID 100 pre-disk-shrink configuration copy and Rotom Support prior-site rollback directory, and visual-only Rotom/PVE MOTD headers.
- **Evidence:** Jared's supplied command output showed all 22 Rotom Restic snapshots pruned (16.462 GiB), all 11 PVE Restic snapshots pruned (572.228 KiB), and empty final `restic snapshots` checks for both repositories. PVE's final VMID 100 backup-storage listing was empty after removal of its three VMA archives. Read-only inspection found `/var/backups/pve-restic-recovery` populated by the 04:00 worker run and confirmed the exact removed rollback-copy paths. Jared supplied successful banner displays for both hosts.
- **Outstanding:** No currently usable Rotom Restic, PVE Restic, or VMID 100 VMA recovery point remained at verification; wait for and verify newly scheduled backups before depending on these layers. NAS snapshots and the historical raw NVMe image were outside this reset. Available Sources replacement remains manual by Jared.

## 2026-10-20 — Resolve the Arcane Analytics Heartbeat observation

- **Files changed:** `00-Rotom-Change-Log.md`, `01-Rotom-Server-Inventory.md`, `02-Docker-Services.md`, and `06-Maintenance-and-Automation.md`.
- **Status:** **Documentation updated / Verified.**
- **Changes:** Resolved the post-reset Arcane Analytics Heartbeat observation. The failed run was not a Docker or application-health failure and requires no configuration change or repeated manual run.
- **Evidence:** Sanitized Arcane logs recorded HTTP `429 Too Many Requests` from its analytics heartbeat endpoint, then scheduled a one-hour automatic retry. The Arcane container remained running and healthy. Image Update Watcher completed with zero failed images or containers; Docker Client Refresh and Environment Health also succeeded.
- **Outstanding:** Exact Arcane schedules, thresholds, and project-polling settings remain unrecorded. Available Sources replacement remains manual by Jared.

## 2026-10-20 — Record verified post-reset Docker runtime and Arcane controls

- **Files changed:** `00-Rotom-Change-Log.md`, `01-Rotom-Server-Inventory.md`, `02-Docker-Services.md`, `03-Network-and-Domains.md`, `04-NAS-and-Storage.md`, `06-Maintenance-and-Automation.md`, `07-Users-and-Permissions.md`, `08-Rotom-Directory-Tree.txt`, and `internals/tooling/test-rr-runbooks`.
- **Status:** **Documentation updated / Verified.**
- **Changes:** Reconciled the current runtime after Jared's authorized global Docker and Arcane reset. All 18 validated Compose definitions were started; the final inventory is 23 running containers, 18 networks including Docker defaults, zero named volumes, and 21 images. The current Arcane Compose definition persists its state through `/srv/rotom/appdata/platform/arcane` rather than named Docker volumes. Jared restored Arcane credentials independently and confirmed the intended UI controls without recording any credential value.
- **Evidence:** Before removal, the readable automatic Rotom Restic snapshot dated 2026-10-20 and the two active NFS mounts were verified; both mounts were read/write. The reset removed the inventoried 23 containers, 15 Compose-created networks, two named Arcane volumes, 25 images, and Arcane appdata, then recreated all 18 Compose projects. Post-rebuild inspection found all 23 containers running with no exited or unhealthy container, successful local checks for Arcane, Homepage, Aloha Millworks, Jared Wines, and Rotom Support, and successful local-SNI HTTPS checks for Arcane and Rotom Support. The Arcane UI screenshot confirmed Auto Update, Image Update Watcher, and Auto Heal enabled; Scheduled Prune, Image Auto Patch, and Vulnerability Scan disabled.
- **Outstanding:** The screenshot's most recent Analytics Heartbeat run showed failed; its impact has not been investigated. Exact Arcane schedules, thresholds, and project-polling settings remain unrecorded. Available Sources replacement remains manual by Jared.

## 2026-10-20 — Define the RC shorthand for Rotom Compose

- **Files changed:** `AGENTS.md`, `00-Rotom-Change-Log.md`, `01-Rotom-Server-Inventory.md`, and `02-Docker-Services.md`.
- **Status:** **Documentation only.**
- **Changes:** Defined **RC** as **Rotom Compose** in the agent instructions and current runbook. “Update RC” now unambiguously routes to the existing Update Rotom Compose procedure: review the exact non-secret tracked configuration change, validate it, inspect and commit/push it, then apply only the separately intended service action. It does not by itself authorize a container lifecycle change or an RS update.
- **Evidence:** Jared explicitly adopted the shorthand on 2026-10-20. No live Rotom, PVE, NAS, Docker, GitHub, or Compose change occurred.
- **Outstanding:** None.

## 2026-10-20 — Version-control current Rotom Compose configuration

- **Files changed:** `00-Rotom-Change-Log.md`, `01-Rotom-Server-Inventory.md`, `02-Docker-Services.md`, `05-Backup-and-Restore.md`, and `08-Rotom-Directory-Tree.txt`.
- **Status:** **Implemented / Verified.**
- **Changes:** Created the nested Git working tree at `/srv/rotom/stacks` and published the reviewed current deployment configuration to `https://github.com/jaredwines/rotom-compose`. Jared explicitly approved the remote being public after the original private-remote requirement could not be met. The repository tracks the 18 current Compose definitions, `mkdocs-rr`'s non-secret support files, and its own README/ignore rules. It excludes secrets, `.env` files, appdata, Docker state, NAS data, generated output, and historical copies. Added the supported **Update Rotom Compose** workflow; it is a configuration-history/off-site-copy layer and does not replace Restic, PVE VZDump, NAS protection, or RS.
- **Evidence:** All 18 definitions passed `docker compose config -q` before and after setup. The guest Restic repository was mounted read/write; the 2026-10-20 automatic snapshot was readable, and its backup completed retention/prune successfully. The public remote's reviewed tree contained only the 22 intended files. Ownership and ACL contracts remained intact; no Git operation restarted or recreated a container, and no failed guest systemd unit appeared. Jared's 2026-10-20 PVE check confirmed the enabled `rotom-vm-daily` VMID 100 job, its expected snapshot/zstd/retention policy, three retained October 18–20 archives, and zero failed PVE units. The separately verified 2026-10-17 VZDump archive/restoration evidence remains current in document 05.
- **Outstanding:** The public remote is intentionally an additional configuration-history copy, not a secret store or recovery substitute. Select and verify an incident-appropriate Restic, VZDump, NAS, or other recovery point when it is needed.

## 2026-10-20 — Restrict Arcane project-file access

- **Files changed:** `00-Rotom-Change-Log.md`, `01-Rotom-Server-Inventory.md`, `02-Docker-Services.md`, `03-Network-and-Domains.md`, `06-Maintenance-and-Automation.md`, `08-Rotom-Directory-Tree.txt`, `architecture/Rotom-Architecture-System.md`, and `internals/tooling/test-rr-runbooks`.
- **Status:** **Implemented / Verified.**
- **Changes:** Changed Arcane's canonical application URL to `https://arcane.rotom.casa`. Removed `PROJECTS_DIRECTORY` and the writable `/srv/rotom/stacks/platform` bind from Arcane's Compose definition, so Arcane no longer discovers host Compose definitions or presents their files through its Projects UI. Removed the five stale project records from the fresh Arcane database while Arcane was stopped. Jared restored the Arcane account credentials independently and saved the accepted UI automation controls; no credential values are recorded.
- **Evidence:** Docker inspection after recreation showed only Arcane appdata writable, the Docker socket writable, and Platform secrets read-only; no host Compose-directory mount remained. The Arcane project database contained zero rows, Arcane was healthy, and local-SNI HTTPS for `arcane.rotom.casa` returned `200`. The prior `arcane.smart-hub.xyz` application URL no longer served Arcane.
- **Outstanding:** The Docker socket is root-equivalent control of the host Docker daemon. Removing the project-directory bind prevents direct host Compose-file editing through Arcane Projects, but it is not a complete privilege boundary. Exact post-reset automation schedules and thresholds have not been reread from Arcane after Jared saved the UI controls. The Libraries and Rotom Restic NFS read-only discrepancy remains separate.

## 2026-10-20 — Reset Docker runtime and Arcane project state

- **Files changed:** `00-Rotom-Change-Log.md`, `01-Rotom-Server-Inventory.md`, `02-Docker-Services.md`, `03-Network-and-Domains.md`, `04-NAS-and-Storage.md`, `05-Backup-and-Restore.md`, `06-Maintenance-and-Automation.md`, `07-Users-and-Permissions.md`, `08-Rotom-Directory-Tree.txt`, and `internals/tooling/test-rr-runbooks`.
- **Status:** **Implemented / Verified.**
- **Changes:** At Jared's explicit direction, removed the entire Docker runtime inventory: 22 containers, 15 Compose-created networks, two Arcane internal volumes, 25 images, and Arcane's persistent application-data directory. Recreated all 18 validated Compose definitions. A fresh Arcane database discovered the five Platform projects only; its former project rows, settings, backup history, and duplicate records were intentionally discarded. Jared then intentionally stopped both Palworld containers and `jaredwines.com`.
- **Evidence:** Before removal, all 18 Compose files passed `docker compose config -q`. Post-rebuild, 23 containers were running and healthy, with 18 networks and two fresh Arcane internal volumes. After Jared's stop request, the two Palworld containers exited with status 143 and `jaredwines.com` exited with status 0; the remaining 20 containers continued running. Arcane logs recorded a fresh database migration and discovery of exactly the five Platform Compose roots.
- **Outstanding:** Superseded for Arcane project scope and core UI controls by the later 2026-10-20 Arcane access-restriction entry above. The Libraries and Rotom Restic NFS mounts were observed read-only during the reset; Jared explicitly authorized proceeding without repairing that discrepancy or taking a fresh Restic snapshot.

## 2026-10-20 — Retire three removed NAS mount contracts

- **Files changed:** 00-Rotom-Change-Log.md, 01-Rotom-Server-Inventory.md, 03-Network-and-Domains.md, 04-NAS-and-Storage.md, 05-Backup-and-Restore.md, 08-Rotom-Directory-Tree.txt, architecture/Rotom-Architecture-System.md, and guide/PVE-and-Rotom-Total-Loss-Recovery.md.
- **Status:** **Implemented / Verified.**
- **Changes:** At Jared's direction after he deleted the corresponding NAS drives, removed the Game_Servers/.data, Smart_Home/.data, and Hosted_Websites/.data guest NFS automount entries; stopped and cleared their generated units; and removed the verified-empty local /mnt/nas-game-servers, /mnt/nas-smart-home, and /mnt/nas-hosted-websites directories. Palworld, Smart Home, and hosted-site state remains VM-local. Libraries and the Rotom Restic repository remain the only current guest NFS contracts.
- **Evidence:** Pre-removal inspection found no running container bind for any retired path. Game Servers had a stale NFS handle and the other two retired mounts had failed after their NAS sources were deleted. After removal, findmnt --fstab listed only Libraries and Rotom Restic; both mounts and automounts were active; no failed units remained; and all three exact local paths were absent.
- **Outstanding:** The NAS-side drive deletion is Jared-reported; no authenticated NAS control-plane inspection was performed. Available Sources replacement remains manual by Jared.

## 2026-10-20 — Repair Libraries resolver, download-client, and stale-root failures

- **Files changed:** `00-Rotom-Change-Log.md`, `01-Rotom-Server-Inventory.md`, `02-Docker-Services.md`, and `03-Network-and-Domains.md`.
- **Status:** **Implemented / Verified.** Prowlarr, Sonarr, Radarr, and qBittorrentVPN were repaired without changing NAS data, download queues, or application configuration outside the named collection root.
- **Changes:** Added explicit router DNS `192.168.1.1` to Prowlarr after Docker restored it before DHCP had supplied an external resolver. Retained qBittorrent's loopback listener for legacy proxy and added its trusted-LAN `192.168.1.69:8080` listener so the existing Sonarr/Radarr download-client targets work. Changed the unmonitored Avatar Aang collection's obsolete `/media/library/movies` root to `/media/movies`. At Jared's request, cleared historical Sonarr/Radarr application and Docker logs before restarting those two containers; only fresh post-restart logs remain.
- **Evidence:** Prowlarr resolved external indexer hosts and its health response was empty after its built-in indexer test. qBittorrentVPN recreated from the existing local image with WireGuard `wg0` at `10.2.0.2/32`; loopback and LAN HTTP probes both returned `200`, and both Sonarr and Radarr reached its LAN listener. The built-in download-client and indexer tests returned `200` for each application, followed by empty health responses. The Radarr collection record now names `/media/movies`.
- **Outstanding:** The additional qBittorrent listener is intentionally limited to the trusted LAN. Available Sources replacement remains manual by Jared.

## 2026-10-20 — Enable narrow RomM browser-upload access and metadata providers

- **Files changed:** `00-Rotom-Change-Log.md`, `01-Rotom-Server-Inventory.md`, `02-Docker-Services.md`, `04-NAS-and-Storage.md`, `07-Users-and-Permissions.md`, `08-Rotom-Directory-Tree.txt`, `architecture/Rotom-Architecture-System.md`, and `internals/tooling/test-rr-runbooks`.
- **Status:** **Implemented / Verified.**
- **Changes:** Kept RomM's `/mnt/nas-libraries/games -> /romm/library` bind read-only and added only the nested `/mnt/nas-libraries/games/roms -> /romm/library/roms` writable bind, both non-creating. Browser uploads now land beneath the authoritative NAS `games/roms/<platform>/` tree without granting writes to the rest of `games/`. RomM's protected environment now supplies its IGDB client variables; their values remain outside RS. The existing LaunchBox provider completed its initial local metadata-store update.
- **Evidence:** The edited Compose file validated before applying; only `romm` was recreated. Runtime inspection confirmed the parent mount `RW=false` and ROM subdirectory `RW=true`; a browser upload succeeded; RomM returned local HTTP `200` with zero restarts; IGDB authentication and LaunchBox provider health each returned `true`. The three current NAS ROM files and the three RomM database records matched after Jared confirmed that library state is intentional. The manually run cleanup task removed 2,423 stale database records only; it did not delete ROM files.
- **Outstanding:** Browser-uploaded files were observed as `root:5000` mode `0644`; preserve that observed contract unless a separately authorized ownership change is designed and verified. Available Sources replacement remains manual by Jared.

## 2026-10-20 — Record Jared's verified Rotom-side SSH client configuration

- **Files changed:** `00-Rotom-Change-Log.md`, `01-Rotom-Server-Inventory.md`, `07-Users-and-Permissions.md`, and `internals/tooling/test-rr-runbooks`.
- **Status:** **Verified / Documentation only.** Recorded the current Rotom-side aliases for GitHub, the UniFi gateway, NAS, and PVE, including their targets, accounts, authentication methods, and client-file modes; routed SSH access lookup to the identity/access owner. No live SSH configuration, key, authorization, server policy, or appliance state was changed.
- **Changes:** Recorded the preserved GitHub key pair under its corrected `id_ed25519_github` basename, the explicit GitHub identity constraint, password-authenticated infrastructure aliases, and the unchanged separate `id_ed25519_former-ai_rotom` pair. Preserved the local-execution, appliance-console, PVE-execution, and service-account credential boundaries.
- **Evidence:** Jared supplied the final SSH client configuration and successful 2026-10-20 manual tests for all four aliases, including GitHub authentication as `jaredwines`. Read-only inspection in this task matched the supplied file exactly and confirmed `0600` for the client file and GitHub private key plus `0644` for its public key. The AI assistant sandbox could not independently run `ssh -G` because it rejected the presented ownership of `/etc/ssh/ssh_config.d/20-systemd-ssh-proxy.conf`; this known sandbox limitation did not affect the supplied connection evidence.
- **Outstanding:** None for the documented Rotom-side configuration. Available Sources replacement remains manual by Jared.

## 2026-10-19 — Clarify local Rotom execution and Mac SSH alias scope

- **Files changed:** `internals/agents/rotom-global-AGENTS.md`, `runbook/00-Rotom-Change-Log.md`. The active `~/.former-ai/AGENTS.md` is synchronized outside RS.
- **Status:** **Documentation only.**
- **Changes:** Replaced the ambiguous SSH-first instruction with the local-execution policy for AI assistant on Rotom. Recorded that `rotom` and `rotom.casa` resolve locally on Rotom, while `ssh rotom` is a Mac-only alias for Jared's configured connection to `rotom.casa`.
- **Evidence:** On 2026-10-19, `hostname` configuration named the current VM `rotom`, `/etc/hosts` mapped `127.0.1.1` to `rotom.casa rotom`, and Jared confirmed the Mac-only alias behavior. No Rotom service, DNS, SSH, or access configuration was changed.
- **Outstanding:** Available Sources replacement remains manual by Jared.

## 2026-10-18 — Prefer Jared SSH for Rotom Agent access

- **Files changed:** `internals/agents/rotom-global-AGENTS.md`, `runbook/00-Rotom-Change-Log.md`. The active `~/.former-ai/AGENTS.md` was synchronized outside RS.
- **Status:** **Documentation only.**
- **Changes:** Made SSH as `jared` the primary Rotom connection, required investigation of SSH failures, and limited Desktop Commander to a last resort without changing its security restrictions. Preserved existing administration, safety, and RS maintenance rules.
- **Evidence:** Jared requested the connection policy; the active instructions and tracked backup matched before editing. No Rotom service or access configuration was changed.
- **Outstanding:** This AI assistant session could not complete SSH as `jared`: restricted execution rejected the SSH config drop-in ownership presented by its sandbox, while a direct retry reached host-key verification with no trusted `rotom` entry in Jared's `known_hosts`. SSH configuration and trust were left unchanged. Available Sources replacement remains manual by Jared.

## 2026-10-18 — Record Blastiorse SSH access

- **Files changed:** `07-Users-and-Permissions.md`, `00-Rotom-Change-Log.md`.
- **Status:** **Verified / Documentation update.**
- **Changes:** Recorded Windows workstation Blastiorse SSH aliases, their target accounts, and the unresolved PVE root authorization. Appliance console access remains for targeted troubleshooting.
- **Evidence:** Jared tested all four aliases with batch-mode SSH: Rotom and PVE returned `jared`; NAS and gateway returned `root`. An attempted removal of the mistakenly added PVE root key produced no confirmation.
- **Outstanding:** Verify and, if still present, remove only the Blastiorse PVE root authorization; verify gateway and NAS key persistence after appliance updates or reboots. Available Sources replacement remains manual by Jared.

## 2026-10-18 — Remove retired Rotom Docs rollback stack

- **Files changed:** `00-Rotom-Change-Log.md`, `01-Rotom-Server-Inventory.md`, `02-Docker-Services.md`, `08-Rotom-Directory-Tree.txt`, `architecture/Rotom-Architecture-System.md`, `guide/Editing-Docker-Compose.md`, `guide/PVE-and-Rotom-Total-Loss-Recovery.md`, `internals/tooling/test-rr-runbooks`.
- **Status:** **Implemented / Verified.**
- **Changes:** At Jared's request, removed the stopped `rotom-docs` container, its unattached `rotom-docs_default` network, and its dedicated stack and appdata directories. Updated current topology and validation references; historical entries remain evidence of the prior state.
- **Evidence:** Preflight confirmed the stopped container's read-only old-site bind and an unattached network. After removal, all 23 active containers remained running, the named directories and network were absent, 18 Docker networks remained, and the active `mkdocs-rr` listener and local HTTPS support route both returned HTTP 200.
- **Outstanding:** Available Sources replacement remains manual by Jared.

## 2026-10-17 — Repair ACL-safe Rotom Support publication

- **Files changed:** `00-Rotom-Change-Log.md`, `06-Maintenance-and-Automation.md`, `internals/publisher/README.md`, `internals/publisher/build-input.py`, `internals/publisher/sync`, `internals/publisher/test-publisher.py`.
- **Status:** **Implemented / Verified.** The current GitHub `main` revision is published by the private Rotom Support site.
- **Changes:** Changed executable-file classification from the deployment filesystem's ACL-influenced mode bits to the executable mode recorded in Git's index, while retaining exclusions for source extensions and shebang files. This preserves the `/srv/rotom` human-read ACL policy without misclassifying ordinary RS documents. Reconciled the installed agent-navigation title and link mappings back into the tracked builder and added an ACL-mode regression test.
- **Evidence:** The failure was reproduced as a manifest mismatch after named ACL masks made ordinary deployment-clone documents appear group-executable. Publisher tests, RS tests and lint, a non-publishing full build, live publication, representative rendered and raw-file requests, deployed-revision comparison, timer state, container health, and failed-unit checks passed after the repair.
- **Outstanding:** Available Sources replacement remains manual by Jared.

## 2026-10-17 — Add AI-assisted total-loss recovery bootstrap

- **Files changed:** `05-Backup-and-Restore.md`, `guide/PVE-and-Rotom-Total-Loss-Recovery.md`, `guide/README.md`, `internals/tooling/test-guides`, `00-Rotom-Change-Log.md`.
- **Status:** **Implemented / Documentation only.** No PVE, Rotom, NAS, backup, network, credential, or external-service state was changed.
- **Changes:** Added a copy-ready, provider-neutral AI recovery-coordinator prompt, required-input packet, structured phase/evidence protocol, explicit human approval boundaries, prompt-injection and secret-handling rules, completion definition, resumable handoff, and manual fallback. Added canonical backup-runbook routing and structural validation for the new section.
- **Evidence:** The prompt follows the existing RS phase gates and current authority model, including **PVE — Jared executes**, restricted staging, exact-source verification, isolated VM boot, human approval for destructive or production-identity actions, and Phases 0–20 acceptance. Guide and RS validation passed before publication.
- **Outstanding:** AI remains optional and cannot supply missing credentials, surviving backups, hardware facts, external access, or human authorization. Available Sources replacement remains manual by Jared.

## 2026-10-17 — Record /srv/rotom human access ACLs

- **Files changed:** `07-Users-and-Permissions.md`, `00-Rotom-Change-Log.md`.
- **Status:** **Implemented / Verified / Documentation only.**
- **Changes:** Recorded Jared and Fran named access and default ACLs under `/srv/rotom`, including secrets, the limits of inheritance, and the potential effect of recalculated ACL masks. The temporary broader `/home` change was restored from the pre-change snapshot for recorded entries; post-snapshot items were not included.
- **Evidence:** Recursive ACL commands completed successfully; 5,934 current directories had default entries for each account. Root and secrets ACLs and selected access tests passed. Home root ACLs and SSH private-key modes were spot checked after restore. No failed systemd units were reported. Not every file or application was individually tested.
- **Outstanding:** Future restrictive creation modes can mask named access; no automatic repair was installed. Audit post-snapshot `/home` items and application-specific effects if needed. Available Sources replacement remains manual by Jared.

## 2026-10-17 — Update Homepage NAS monitoring

- **Files changed:** `06-Maintenance-and-Automation.md`, `00-Rotom-Change-Log.md`.
- **Status:** **Implemented / Verified.**
- **Changes:** Renamed the Library NAS Storage card to NAS Storage and its description to Shared NAS volume capacity; retained its Libraries mount filesystem metric. Removed the separate UNAS Reachability ping card. The earlier entry describing that card remains historical.
- **Evidence:** Homepage's service API reported the renamed card with the existing Glances metric and no UNAS Reachability card. The five live NFS mounts reported the same capacity and usage for the shared NAS volume.
- **Outstanding:** Available Sources replacement remains manual by Jared.

## 2026-10-17 — Refresh total-loss recovery readiness evidence

- **Files changed:** `05-Backup-and-Restore.md`, `guide/PVE-and-Rotom-Total-Loss-Recovery.md`, `internals/tooling/test-rr-runbooks`, `00-Rotom-Change-Log.md`.
- **Status:** **Verified / Implemented / Documentation only.** Temporary root-only Rotom and PVE staging plus two network-isolated database containers were created for the rehearsals and removed afterward. Production data, running application containers, backup policy, retention, repository contents, PVE configuration, NAS configuration, and external services were not changed.
- **Changes:** Recorded the current Rotom Restic preflight, standard and full-data-read checks, complete verified restore, and native database recovery results. Added a tested canonical full-restore rehearsal procedure and an objective maximum-readiness gate so plan completeness cannot be mistaken for demonstrated recoverability. Added the current PVE Restic full-data-read, verified staging-restore, scope-review, exact VZDump compression/VMA verification, NFS-backed disposable restore, isolated boot, and exact cleanup evidence.
- **Evidence:** On 2026-10-17 Rotom snapshot `aad4a52e` completed at 03:05 PDT with service exit zero after retention/prune; standard `restic check` found no errors across 22 snapshots; full-data-read verification read all 1,077 packs without error; the complete 18.600 GiB snapshot restored 39,398 files/directories and verified all 27,581 files; all 17 discovered SQLite databases passed integrity checks; isolated restored Paperless PostgreSQL 18 and RomM MariaDB 11.8.9 copies completed crash recovery, native checks, and complete logical dumps with no network or published ports; and both containers plus the 19 GiB staging tree were removed. Final Rotom verification found 23 production containers running, no rehearsal containers or staging tree, the backup timer enabled/active, the service inactive between runs, the exact repository mount active, no failed units, and root capacity returned. PVE snapshot `19ed0226` then passed a full-data-read check of both packs and a verified root-only restore of 307 files/directories totaling 231.557 KiB, including verification of all 116 files; scope review found expected reconstruction inputs and no private-material paths. Current archive `vzdump-qemu-100-2026_10_17-05_00_07.vma.zst` (40,777,108,083 bytes) passed a complete zstd test and streamed VMA verification to 100 percent with pipeline status zero. It then restored completely as NFS-backed disposable VMID `101`; after removal of its NIC and all host-device attachments, the 1 GiB/two-core test boot reached guest-agent readiness and reported the expected `rotom` identity, Debian 13, and kernel. Graceful shutdown timed out and the disposable guest was stopped. Exact-target cleanup removed VMID `101`, both test disks, the temporary storage definition and path, and the earlier root-owned PVE Restic staging tree. Production VMID `100` remained running and agent-responsive, all normal storage stayed active, the PVE Restic timer remained enabled/active, no failed units were present, and delayed NAS accounting returned to its exact pre-test available-space value.
- **Outstanding:** A retained blank-hardware Phases 0–20 rehearsal, current NAS snapshot transcript, authenticated application/NAS consistency acceptance, independently tested recovery access and media, and a verified off-site layer remain necessary for maximum demonstrated readiness. On 2026-10-17 Jared accepted the existing NAS snapshot workflow as working and declined a repeat test; this is an owner decision, not new transcript evidence, so the objective maximum-readiness gate remains open. Available Sources replacement remains manual by Jared.

## 2026-10-17 — Expand the Docker Compose editing guide

- **Files changed:** `guide/Editing-Docker-Compose.md`, `guide/README.md`, `00-Rotom-Change-Log.md`.
- **Status:** **Documentation only**.
- **Changes:** Added a scoped editing walkthrough, validation example, recovery and verification guidance, and updated guide navigation. The numbered runbooks remain authoritative.
- **Evidence:** Existing Docker and backup runbooks; no live service was changed or newly audited.
- **Outstanding:** Available Sources replacement remains manual by Jared.

## 2026-10-17 — Improve the architecture system overview

- **Files changed:** `architecture/Rotom-Architecture-System.md`, `00-Rotom-Change-Log.md`.
- **Status:** **Documentation only**.
- **Changes:** Added a concise orientation and a link to the compact diagram; corrected DNS versus request paths and simplified the storage and protection diagram while retaining dated inspection evidence.
- **Evidence:** Current inventory and the existing architecture, network, storage, and backup documentation; no new live audit.
- **Outstanding:** Available Sources replacement remains manual by Jared.

## 2026-10-17 — Clarify the Rotom architecture diagrams

- **Files changed:** `architecture/Rotom-Architecture-Diagram.md`, `00-Rotom-Change-Log.md`.
- **Status:** **Documentation only**.
- **Changes:** Reorganized the architecture into separate system, access, and protection diagrams; distinguished DNS lookups from request traffic and the three backup paths.
- **Evidence:** Current inventory, network, storage, backup, and architecture documents; no new live audit.
- **Outstanding:** Available Sources replacement remains manual by Jared.

## 2026-10-17 — Fix diagram expand controls after rendering

- **Files changed:** `internals/publisher/diagram-expand.js`, `internals/publisher/diagram-expand.css.js`, `00-Rotom-Change-Log.md`.
- **Status:** **Implemented**.
- **Changes:** Attach expand controls to rendered Mermaid diagrams and move the original diagram into the expanded view, preserving the theme's closed shadow DOM.
- **Evidence:** The site theme replaces the original Mermaid code element with a rendered element containing a closed shadow root; the original control targeted the replaced element.
- **Outstanding:** Available Sources replacement remains manual by Jared.

## 2026-10-17 — Add diagram expand controls

- **Files changed:** `internals/publisher/build-input.py`, `internals/publisher/diagram-expand.js`, `internals/publisher/diagram-expand.css.js`, `internals/publisher/test-publisher.py`, `internals/publisher/README.md`, `06-Maintenance-and-Automation.md`, `00-Rotom-Change-Log.md`.
- **Status:** **Implemented**.
- **Changes:** Added an expandable view for each Mermaid diagram in the support site and included its site-only assets in the publisher.
- **Evidence:** Publisher configuration and validation for the updated site.
- **Outstanding:** Available Sources replacement remains manual by Jared.

## 2026-10-17 — Enable Mermaid diagrams on the support site

- **Files changed:** `internals/publisher/build-input.py`, `internals/publisher/test-publisher.py`, `internals/publisher/README.md`, `06-Maintenance-and-Automation.md`, `00-Rotom-Change-Log.md`.
- **Status:** **Implemented**.
- **Changes:** Configured the repository mirror to render Mermaid fenced diagrams and added a publisher configuration check.
- **Evidence:** The published architecture page displayed Mermaid source as a code block; the site builder did not enable Mermaid fences.
- **Outstanding:** Available Sources replacement remains manual by Jared.

## 2026-10-17 — Add the Rotom architecture diagram

- **Files changed:** `architecture/Rotom-Architecture-Diagram.md`, `architecture/README.md`, `00-Rotom-Change-Log.md`.
- **Status:** **Documentation only**.
- **Changes:** Added a Mermaid overview of system, service, storage, and backup relationships and linked it from architecture navigation.
- **Evidence:** Current server inventory and existing architecture overview; no new live audit.
- **Outstanding:** Available Sources replacement remains manual by Jared.

## 2026-10-17 — Simplify the Docker Compose guide

- **Files changed:** `guide/Editing-Docker-Compose.md`, `guide/README.md`, `00-Rotom-Change-Log.md`.
- **Status:** **Documentation only**.
- **Changes:** Replaced the long beginner guide with a compact map of Compose, appdata, and secrets paths, workload domains and services, and key website addresses; retained links to the authoritative runbooks.
- **Evidence:** Current Docker and network runbooks and a read-only listing of Compose paths; container runtime was not independently verified.
- **Outstanding:** Available Sources replacement remains manual by Jared.

## 2026-10-17 — Hide systemd unit files from the site

- **Files changed:** `internals/publisher/build-input.py`, `internals/publisher/sync`, `internals/publisher/test-publisher.py`, `internals/publisher/README.md`, `01-Rotom-Server-Inventory.md`, `06-Maintenance-and-Automation.md`, `00-Rotom-Change-Log.md`.
- **Status:** **Implemented / Verified** for the installed publisher and non-publishing build; publication remains to be verified.
- **Changes:** Exclude systemd unit files from site navigation and raw downloads without changing repository files.
- **Evidence:** Jared requested hiding files such as `rotom-support-sync.service`; publisher tests and a non-publishing build passed after installation.
- **Outstanding:** Validate and publish the revised site; Available Sources replacement remains manual by Jared.

## 2026-10-17 — Hide source code and scripts from the site

- **Files changed:** `internals/publisher/build-input.py`, `internals/publisher/sync`, `internals/publisher/test-publisher.py`, `internals/publisher/README.md`, `01-Rotom-Server-Inventory.md`, `06-Maintenance-and-Automation.md`, `00-Rotom-Change-Log.md`.
- **Status:** **Implemented / Verified** for the installed publisher and non-publishing build; publication remains to be verified.
- **Changes:** Exclude source files and scripts from site navigation and raw downloads; retain the repository files and render links to excluded files as text.
- **Evidence:** Jared requested hiding source code and scripts, including extensionless scripts; publisher tests and a non-publishing build passed after installation.
- **Outstanding:** Validate and publish the revised site; Available Sources replacement remains manual by Jared.

## 2026-10-17 — Capitalize site folder labels

- **Files changed:** `internals/publisher/build-input.py`, `internals/publisher/test-publisher.py`, `06-Maintenance-and-Automation.md`, `00-Rotom-Change-Log.md`.
- **Status:** **Implemented / Verified** for the installed builder and non-publishing build; publication remains to be verified.
- **Changes:** Capitalize the first letter of nested folder labels in site navigation without changing repository paths.
- **Evidence:** Jared's request; publisher fixture tests and a non-publishing build passed after installation.
- **Outstanding:** Verify installation and site labels; Available Sources replacement remains manual by Jared.

## 2026-10-17 — Use Markdown titles in site navigation

- **Files changed:** `internals/publisher/build-input.py`, `internals/publisher/test-publisher.py`, `06-Maintenance-and-Automation.md`, `00-Rotom-Change-Log.md`.
- **Status:** **Implemented / Verified** for the installed builder and non-publishing build; publication remains to be verified.
- **Changes:** Extend title-based navigation from README files to all Markdown files, with a filename fallback when a title is absent. Repository filenames and raw content remain unchanged.
- **Evidence:** Jared's request; publisher fixture tests and a non-publishing build passed after installation.
- **Outstanding:** Verify installation and published labels; Available Sources replacement remains manual by Jared.

## 2026-10-17 — Organize agent instructions

- **Files changed:** `internals/former-ai/` moved to `internals/agents/`; `internals/README.md`, `internals/tooling/test-rr-runbooks`, `00-Rotom-Change-Log.md`.
- **Status:** **Documentation only.**
- **Changes:** Grouped the global instruction backup under agents and linked to the authoritative root `AGENTS.md` instead of duplicating it. Updated validation paths.
- **Evidence:** Jared approved the organization in chat.
- **Outstanding:** Available Sources replacement remains manual by Jared.

## 2026-10-17 — Exclude Git-related paths from the site

- **Files changed:** `internals/publisher/build-input.py`, `internals/publisher/sync`, `internals/publisher/test-publisher.py`, `internals/publisher/README.md`, `01-Rotom-Server-Inventory.md`, `06-Maintenance-and-Automation.md`, `00-Rotom-Change-Log.md`.
- **Status:** **Implemented / Verified** for the installed publisher and non-publishing build; publication remains to be verified.
- **Changes:** Exclude paths containing a component beginning with `.git` from site navigation and raw downloads, without changing repository files or membership.
- **Evidence:** Jared's request; publisher fixture tests and a non-publishing build passed after installation. The previous publisher exposed tracked Git-related files in navigation and raw copies.
- **Outstanding:** Validate and publish the revised site; Available Sources replacement remains manual by Jared.

## 2026-10-17 — Name README pages in site navigation

- **Files changed:** `internals/publisher/build-input.py`, `internals/publisher/test-publisher.py`, `06-Maintenance-and-Automation.md`, `00-Rotom-Change-Log.md`.
- **Status:** **Implemented / Verified** for the installed builder and non-publishing build; published labels remain to be verified.
- **Changes:** Use each README's level-one title as its site navigation label while retaining its filename and raw content.
- **Evidence:** Publisher source-selection test and non-publishing build passed. The installed builder retains legacy website link mappings absent from the tracked builder; those mappings were preserved and require separate investigation.
- **Outstanding:** Verify publication and displayed labels; Available Sources replacement remains manual by Jared.

## 2026-10-17 — Add publisher overview

- **Files changed:** `internals/publisher/README.md`, `internals/README.md`, `00-Rotom-Change-Log.md`.
- **Status:** **Documentation only.**
- **Changes:** Added an overview of publisher files and a link from the internals index, with the runbook retaining ownership of publication operations.
- **Evidence:** Reviewed the publisher implementation and the current maintenance runbook.
- **Outstanding:** Available Sources replacement remains manual by Jared; verify the repository mirror after the pushed revision is published.

## 2026-10-17 — Define Rotom Support by tracked repository content

- **Files changed:** `AGENTS.md`, `README.md`; current navigation and classification files under `architecture/`, `guide/`, `internals/`, and `runbook/`; `internals/tooling/rs`, `internals/tooling/test-rr-runbooks`, and `internals/tooling/test-guides`.
- **Status:** **Documentation only / Verified.** No Rotom live configuration or publication destination was changed.
- **Changes:** Adopted intentionally tracked repository content as the RS membership boundary, with untracked, ignored, temporary, generated, and Git-internal content excluded. Established `runbook/` as RS's primary operational and documented-current-state authority; retained architecture, guide, internals, and root-level files as RS components with narrower roles. Available Sources is now explicitly a separate manually maintained destination rather than the RS boundary. This current policy supersedes the active Available-Sources membership definition adopted on 2026-09-19 and its later current restatements; those dated entries remain unchanged as historical evidence.
- **Evidence:** Jared's 2026-10-17 policy decision; complete tracked-file inventory and active-definition review; repository validation and delivery checks recorded at completion.
- **Outstanding:** Available Sources replacement remains manual by Jared. Verify the repository mirror after the pushed revision is published.

## 2026-10-17 — Remove retired website inputs

- **Files changed:** `00-Rotom-Change-Log.md`, `01-Rotom-Server-Inventory.md`; repository navigation, publisher, and test files; removed `internals/website/`.
- **Status:** **Documentation only.**
- **Changes:** Removed the former website landing-page inputs and their obsolete repository references; the private site continues to mirror tracked repository files.
- **Evidence:** The retained inputs identified themselves as former landing pages; runbook and publisher source-selection tests passed after removal. No live publication was performed.
- **Outstanding:** Available Sources replacement remains manual by Jared; verify repository publication after the push.

## 2026-10-17 — Organize repository site navigation

- **Files changed:** `00-Rotom-Change-Log.md`, `06-Maintenance-and-Automation.md`, and `internals/publisher/` builder, publisher, and test.
- **Status:** **Implemented / Verified.** The site groups tracked repository files under Home, Runbook, Architecture, Guides, Internals, and Repository tabs and provides a contents panel for document headings. Source membership and raw file preservation are unchanged.
- **Evidence:** The isolated build contained all 40 tracked file pages and rendered the tabs and document contents. The first publication rolled back after an immediate startup health check raced the container; adding a bounded retry allowed the validated build to publish. The preceding site and publisher files were retained.
- **Outstanding:** Available Sources replacement remains manual by Jared; verify the final GitHub revision after this change is pushed.

## 2026-10-17 — Mirror the complete repository on the private site

- **Files changed:** `00-Rotom-Change-Log.md`, `01-Rotom-Server-Inventory.md`, `06-Maintenance-and-Automation.md`, repository navigation and publisher files.
- **Status:** **Implemented / Verified.** The private site now displays every tracked GitHub `main` file, serves exact original copies under `/raw/`, and checks for updates every five minutes. RS membership and Available Sources are unchanged.
- **Evidence:** A clean checkout passed `rs check`; an isolated build verified all 34 then-tracked files and raw copies. The published site served all 34 originals byte-for-byte over loopback HTTP; the updater timer was active, its first check succeeded, and `mkdocs-rr` was running with a read-only root filesystem. The prior publisher and site were retained for recovery.
- **Outstanding:** Available Sources replacement remains manual by Jared. Recheck the final GitHub revision after this documentation update is pushed.

## 2026-10-17 — Correct Mac checkout path

- **Files changed:** `00-Rotom-Change-Log.md`, `01-Rotom-Server-Inventory.md`.
- **Status:** **Documentation only / Verified.**
- **Changes:** Updated the current Mac checkout path and resolver fact; prior path records remain historical.
- **Evidence:** Jared supplied terminal output showing `rs path` resolves `/Users/jared/Documents/ChatGPT/rotom-support` and `rs status` reports the expected SSH origin, clean `main`, and zero cached commits ahead or behind at `09233c1`. The resolver configuration was updated on the Mac.
- **Outstanding:** A fresh GitHub check was not shown; Available Sources replacement remains manual by Jared.

## 2026-10-17 — Align published page titles

- **Files changed:** `00-Rotom-Change-Log.md`, `01-Rotom-Server-Inventory.md`, `06-Maintenance-and-Automation.md`; installed `mkdocs-rr` publisher and `mkdocs.yml`.
- **Status:** **Implemented / Verified.** The Runbook landing heading is now Rotom Runbook; navigation labels and browser titles match their page headings. The overall site remains Rotom Support.
- **Evidence:** The guarded publisher's validation build and publication succeeded; all 15 generated pages had matching browser titles and headings, and the live Runbook page returned the new title and heading. Pre-change publisher and configuration recovery copies remain beside the installed files.
- **Outstanding:** Available Sources replacement remains manual by Jared.

## 2026-10-17 — Rewrite published overview and landing pages

- **Files changed:** `00-Rotom-Change-Log.md`, `01-Rotom-Server-Inventory.md`, `06-Maintenance-and-Automation.md`, supplementary architecture document `architecture/Rotom-Architecture-System.md`, and website inputs `internals/website/README.md`, `internals/website/home.md`, `internals/website/architecture/index.md`, and `internals/website/guides/index.md`.
- **Status:** **Documentation only / Verified / Published.** Generated-site output and the `mkdocs-rr` container changed; no Rotom application, storage, network, identity, backup, or publisher configuration changed.
- **Changes:** Reworked the editable published overview and landing sources around explicit audiences, practical starting points, descriptive destinations, logical task groups, and preserved authority boundaries and cautions. Reconciled current RS publisher facts after read-only inspection confirmed that the installed publisher now reads `architecture/Rotom-Architecture-System.md` and publishes `/architecture/rotom-architecture-system/`; this supersedes the unresolved current-state statements in the two preceding architecture-rename entries without rewriting their historical evidence. Published the revised sources through the existing guarded workflow.
- **Evidence:** Repository publication-source and navigation audit; numbered-RS and guide validation, RS lint, Git whitespace validation, and an isolated non-publishing MkDocs build passed. The guarded publisher fast-forwarded its clean deployment checkout to `e4d1a80`, completed the pinned isolated build, and recreated only `mkdocs-rr`. Home, Runbook, Server Inventory, Architecture, Architecture System, Guides, and Total-Loss Recovery routes returned HTTPS `200`; the new overview text rendered; the container remained running with zero restarts and a read-only site mount; and generated copies matched the selected landing and numbered sources. The current architecture route returned `200`, while the prior route returned `404` before publication.
- **Outstanding:** The short `/runbook/` overview is generated by the installed live publisher rather than an editable repository input. Rewriting it requires a separate publisher-source change, so it remains unchanged. Available Sources replacement remains manual by Jared.

## 2026-10-17 — Rename supplementary architecture title

- **Files changed:** `00-Rotom-Change-Log.md`, repository navigation files `README.md` and `architecture/README.md`, supplementary website input `internals/website/architecture/index.md`, and `architecture/Rotom-Architecture-System.md`.
- **Status:** **Documentation only / Verified.** No Rotom application, generated-site, or live publisher state changed.
- **Changes:** Changed the supplementary document title and matching repository navigation labels from **Rotom Architecture Overview** to **Rotom Architecture System**.
- **Evidence:** User-requested title change, repository-wide title audit, numbered-RS and guide validation, RS lint, and Git whitespace validation.
- **Outstanding:** The installed guarded publisher still requires the separately authorized filename update recorded below before this title can be published. Available Sources replacement remains manual by Jared.

## 2026-10-17 — Rename supplementary architecture source

- **Files changed:** `00-Rotom-Change-Log.md`, `01-Rotom-Server-Inventory.md`, `06-Maintenance-and-Automation.md`, repository navigation files `README.md` and `architecture/README.md`, supplementary website inputs `internals/website/README.md` and `internals/website/architecture/index.md`; moved `architecture/Rotom-Architecture-Overview.md` to `architecture/Rotom-Architecture-System.md`.
- **Status:** **Documentation only / Verified.** No Rotom application, storage, network, identity, credential, backup, recovery, generated-site, or live publisher state changed.
- **Changes:** Renamed the canonical supplementary architecture source and updated repository navigation and future-build links. Preserved the current published `/architecture/rotom-architecture-overview/` route and recorded that the installed guarded publisher still expects the prior source filename pending separate live-change authorization.
- **Evidence:** User-requested filename change, repository-wide reference audit, numbered-RS and guide validation, RS lint, and Git whitespace validation.
- **Outstanding:** Update and verify the installed guarded publisher before the next publication, then publish the renamed page and reconcile the canonical portal route. Available Sources replacement remains manual by Jared.

## 2026-10-17 — Rename repository internals directory

- **Files changed:** Moved repository directory `support/` to `internals/`; updated current paths in `AGENTS.md`, `README.md`, `architecture/README.md`, `guide/README.md`, `runbook/README.md`, `01-Rotom-Server-Inventory.md`, `06-Maintenance-and-Automation.md`, repository tooling and navigation files, and the live guarded publisher.
- **Status:** **Implemented / Documentation only / Verified / Published.** No Rotom application, storage, network, identity, credential, backup, or recovery state changed.
- **Changes:** Renamed the repository-only umbrella directory to distinguish internal agent material, tooling, and website inputs from the Rotom Support repository name. Updated current references, structural tests, secret-scan scope, and the publisher's explicit supplementary-source allowlist while preserving historical `support/` paths as dated evidence.
- **Evidence:** Began from clean `main` matching cached `origin/main`. Repository structure, CLI, guide, lint, shell-syntax, link, secret-pattern, and whitespace checks passed. The guarded publisher validated the renamed explicit source selection in an isolated build, publication completed, and the existing private portal routes remained available over loopback and HTTPS.
- **Outstanding:** Available Sources replacement remains manual by Jared.

## 2026-10-17 — Publish supplementary architecture and recovery documents

- **Files changed:** `00-Rotom-Change-Log.md`, `01-Rotom-Server-Inventory.md`, `06-Maintenance-and-Automation.md`, repository navigation files `README.md`, `architecture/README.md`, and `guide/README.md`, supplementary website inputs `support/website/README.md`, `support/website/architecture/index.md`, and `support/website/guides/index.md`, plus the live guarded publisher and MkDocs navigation configuration.
- **Status:** **Implemented / Documentation only / Verified / Published.**
- **Changes:** Added the canonical supplementary `architecture/Rotom-Architecture-Overview.md` and `guide/PVE-and-Rotom-Total-Loss-Recovery.md` files to the private portal's explicit allowlist and organized navigation without changing their source content, RS membership, Available Sources status, or canonical ownership boundaries. Repository navigation, the publisher description, and section landing pages now expose those relationships clearly. Internal control files, repository-navigation-only READMEs, and tooling/development artifacts remain excluded.
- **Evidence:** Repository and live-site audit found a clean checkout, no untracked files, the expected trusted-LAN-only portal, a clean guarded deployment clone five commits behind GitHub, and no credential values, private keys, tokens, cookies, or personal contact data in either selected document. Numbered-RS, guide, CLI, lint, link, secret-pattern, shell, and whitespace validation passed. The guarded deployment clone fast-forwarded cleanly to source checkpoint `6e64a4f`, and a second isolated MkDocs build completed without warnings after the publisher normalized only generated-site links whose GitHub and MkDocs heading anchors differ. Atomic publication recreated only `mkdocs-rr`. All 15 tested Home, Runbook, Architecture, Guides, and document routes returned HTTP `200`; both new pages returned `200` through `support.rotom.casa`, their landing links and representative recovery phase anchors rendered correctly, and the container was running with zero restarts, its loopback-only listener, and read-only site mount. A disposable untrusted Docker-bridge client received HTTP `403`, and no systemd units were failed.
- **Outstanding:** None for this publication. Available Sources replacement remains manual by Jared.

## 2026-10-17 — Move repository architecture overview

- **Files changed:** `00-Rotom-Change-Log.md`, `01-Rotom-Server-Inventory.md`, `08-Rotom-Directory-Tree.txt`, repository navigation files `README.md`, `guide/README.md`, and `architecture/README.md`; moved `guide/Rotom-Architecture-Overview.md` to `architecture/Rotom-Architecture-Overview.md`.
- **Status:** **Documentation only / Verified.**
- **Changes:** Moved the supplementary Rotom architecture overview into the repository's architecture directory and updated navigation, source-map, publication-boundary, and directory-reference text. The overview remains outside Rotom Support and Available Sources.
- **Evidence:** Requested repository organization change, local checkout inspection, guide and numbered-RS structural tests, RS lint, and Git whitespace validation.
- **Outstanding:** Available Sources replacement remains manual by Jared.

## 2026-10-17 — Resolve architecture audit findings

- **Files changed:** `00-Rotom-Change-Log.md`, `01-Rotom-Server-Inventory.md`, `02-Docker-Services.md`, `03-Network-and-Domains.md`, `04-NAS-and-Storage.md`, `06-Maintenance-and-Automation.md`, `08-Rotom-Directory-Tree.txt`, and repository guide `guide/Rotom-Architecture-Overview.md`.
- **Status:** **Implemented / Verified / Documentation only.** Added explicit DNS `192.168.1.1` to the Cloudflare DDNS Compose service and recreated only that container. Corrected the recorded Aloha legacy proxy upstream to live `127.0.0.1:7778`. Recorded Jared's acceptance of the observed Arcane update/heal policy and of both healthy Palworld servers remaining running under `restart: unless-stopped`.
- **Evidence:** Before the DDNS correction, its generated resolver reported no external nameservers and logs repeatedly showed resolution failure. After recreation it named `192.168.1.1`, retained restart count zero, and reported the Cloudflare A record already current; the other 23 running containers remained running. Live legacy proxy data plus local and external probes verified Aloha HTTP `200`. Cloudflare API/public DNS checks verified the unproxied apex A record and wildcard CNAME. Arcane settings were read from its live database; Palworld health, restart policies, and scheduled update/backup settings were inspected live. PVE read-only status APIs reported successful current VM and PVE Restic backups. Jared confirmed the router/WAN, PVE, NAS control plane, and NAS snapshot protection work and waived further authenticated inspection.
- **Outstanding:** Arcane stale project rows, two named volumes, and any unreferenced images remain a separate exact-object cleanup review. Exact router, PVE, and NAS control-plane exports were intentionally not captured; this is an evidence-provenance limit, not an active discrepancy. Available Sources replacement remains manual by Jared.

## 2026-10-17 — Rename repository architecture directory

- **Files changed:** `architecture/.gitkeep`, `00-Rotom-Change-Log.md`, `01-Rotom-Server-Inventory.md`, `08-Rotom-Directory-Tree.txt`.
- **Status:** **Implemented / Documentation only.**
- **Changes:** Renamed the repository's empty `Architecture/` directory to `architecture/` and updated its current source map and directory reference. The separate website architecture input remains unchanged.
- **Evidence:** Local checkout inspection and the requested rename.
- **Outstanding:** Available Sources replacement remains manual by Jared.

## 2026-10-16 — Verify Mac compatibility cutover

- **Files changed:** `00-Rotom-Change-Log.md`, `01-Rotom-Server-Inventory.md`, `06-Maintenance-and-Automation.md`; Mac `/usr/local/bin/rr` and its recovery copy.
- **Status:** **Implemented / Verified.**
- **Changes:** Jared replaced the Mac's independent `rr` with the minimal `rs` compatibility wrapper after `rs` passed its checks. The wrapper remains for unverified legacy consumers; the existing Mac checkout path and resolver remain unchanged. Apple's unrelated `/usr/bin/rs` remains available at its absolute path; the login PATH selects `/usr/local/bin/rs` first.
- **Evidence:** Jared's Terminal output showed `rs check` and the installed `rr check` passing against GitHub. Independent Mac inspection confirmed root:wheel mode `0755` and wrapper SHA-256 `dde6073b21a08f928b8cd17c0c1e1458171e3a00a3bbcd110da51a2c0f8af73e`, matching the tracked wrapper. The prior implementation is retained at `/usr/local/bin/rr.pre-rs-20261016`, root:wheel mode `0700`; restore that file to `/usr/local/bin/rr` if rollback is required.
- **Outstanding:** Jared manually replaces Available Sources. Audit additional environments independently if they become accessible; do not infer coverage beyond Rotom and this Mac. The legacy `docs.rotom.casa` route continues to redirect to the existing private portal.

## 2026-10-16 — Verify the Mac RS installation

- **Files changed:** `00-Rotom-Change-Log.md`, `01-Rotom-Server-Inventory.md`, `06-Maintenance-and-Automation.md`; Mac `/usr/local/bin/rs`.
- **Status:** **Implemented / Verified**, with compatibility cutover outstanding.
- **Evidence:** Jared installed `/usr/local/bin/rs` as `root:wheel` mode `0755`. Its SHA-256 `f263f681b55ce8f2dab3f7be7cf46e1d30ae3b8407a5d41e92501a39f427037c` matches the tracked implementation; `rs check` passed against clean GitHub `main`. Mac CLI, structural, and guide tests passed after the portability fixes. The existing Apple `/usr/bin/rs` was preserved; the login PATH resolves `/usr/local/bin/rs` first.
- **Recovery / outstanding:** The old Mac `/usr/local/bin/rr` remains an independent implementation pending a root-owned backup and replacement with the tested compatibility wrapper. Desktop Commander blocks privileged commands, so Jared must perform that installation. Available Sources replacement remains manual. Existing Mac checkout and publisher paths are intentionally retained.

## 2026-10-16 — Correct validation portability on the Mac

- **Files changed:** `00-Rotom-Change-Log.md` and repository support files `support/tooling/test-rr-runbooks` and `support/tooling/test-guides`.
- **Status:** **Implemented / Verified** on Rotom and Mac.
- **Changes:** Replaced the GNU-only `find -printf` use in the website input allowlist check with portable `find` and `sed`, preserving the same exact membership comparison. Replaced guide enumeration requiring Bash 4 and GNU sort with portable NUL-delimited enumeration.
- **Evidence:** The Mac checkout fast-forwarded cleanly to `6aa7cbe` using `rr pull`; its isolated RS CLI tests passed. The structural test then stopped because macOS `find` does not support `-printf`. The corrected structural test passed on both Rotom and the Mac; guide validation then exposed Bash 3 incompatibility. The corrected guide validation passed on the Mac, as did the tracked `rs check` against GitHub; isolated RS CLI tests also passed.
- **Outstanding:** Install and verify the Mac RS helper; Desktop Commander blocks privileged commands. The Mac already has an unrelated `/usr/bin/rs`, which remains unchanged and can be invoked by its absolute path; `/usr/local/bin` precedes `/usr/bin` in the observed login PATH. Available Sources replacement remains manual.

## 2026-10-16 — Verify RS repository and publication checkpoints

- **Files changed:** `00-Rotom-Change-Log.md`.
- **Status:** **Documentation only / Verified**, with Mac and Available Sources work outstanding.
- **Evidence:** GitHub reports repository ID `1390601496`, owner `jaredwines`, default branch `main`, public visibility, and administrator access for Jared. The public branch API reports `main` unprotected with no active branch rules, matching the earlier recorded baseline. At revision `2c5435d6462d3df163ba46455eb377b3e84a4ded`, the clean Rotom checkout passed `rs check` and the clean publisher checkout matched it. The final RS publication served the expected title and denied an untrusted bridge client with HTTP 403; the prior entry records the recovery copies.
- **Outstanding:** Only Rotom is connected to Desktop Commander; the Mac is not mounted and has no configured SSH host. Its `rs` installation, dependencies, and independent checks remain unverified. Jared must manually replace Available Sources. Repository permissions beyond the observed administrator access and the full settings inventory were not independently compared.

## 2026-10-16 — Migrate documentation identity to Rotom Support

- **Files changed:** Numbered documents `00`–`08`, `AGENTS.md`, `README.md`, the separate total-loss guide, website guide input, and documentation tooling. Rotom's installed helper and AI assistant entry point are also updated.
- **Status:** **Implemented / Verified**, with outstanding environment and publishing checks below.
- **Changes:** Adopted Rotom Support (RS), `rs`, and `Update the RS`, retaining the established maintenance and ticket authorization contracts and Available Sources boundary. The existing GitHub repository was renamed earlier in place to `jaredwines/rotom-support`; its recorded pre-rename checkpoint is `4746e81`. The Rotom checkout remains `/home/jared/rotom-support`. The installed `rr` is a compatibility wrapper for `rs`, and the old resolver path remains a fallback; legacy publisher paths and test filenames remain intentional. Historical records are preserved.
- **Evidence:** The clean pre-change Rotom checkout at `c5d3187348fbf1fd67cf8973a334088874bd4a55` passed `rr check`; isolated RS CLI, numbered-structure, and guide tests passed. The installed `rs` passed `rs check` and the `rr` wrapper resolved the same checkout. Revision `926eb979dc2c22e52ca8b57d4062672a6e5e510a` was pushed, accepted by the guarded publisher, built and published. Local HTTPS served the Rotom Support overview; `docs.rotom.casa` redirected to `support.rotom.casa`. The effective proxy configuration allows loopback and the trusted LAN and denies others; an isolated Docker-bridge client received HTTP 403. Routing and access policy were not changed.
- **Recovery:** The previous Rotom helper is retained as `/usr/local/bin/rr.pre-rs-20261016` (SHA-256 `a56c440ea87fe6b0a3558aa28736ed4308402cbf2b9c2400c01b5cc66b73746d`); reinstall it at `/usr/local/bin/rr` if the new helper must be rolled back. The pre-publication deployment clone was clean at `4a3c8f4272418ec6aae4fbc68f7aba8006f3dad2`; the immediate pre-migration publisher script and current and previous site/source copies are retained with the `.pre-rs-20261016` suffix. The previous AI assistant entry point is retained at `/home/jared/.former-ai/AGENTS.md.pre-rs-20261016`.
- **Outstanding:** Independently install and verify `rs` on the Mac and audit its dependencies; manually replace Available Sources. Verify the final Git and publisher revision after this evidence update and inspect any unavailable environments; the legacy hostname remains a redirect rather than the portal's canonical host.

## 2026-10-16 — Move the Rotom checkout to rotom-support

- **Files changed:** `00-Rotom-Change-Log.md`, `01-Rotom-Server-Inventory.md`, `06-Maintenance-and-Automation.md`, `08-Rotom-Directory-Tree.txt`; Rotom checkout location and private `rr` resolver configuration.
- **Status:** **Implemented / Verified.**
- **Changes:** Moved Jared's Rotom checkout from `/home/jared/documentation/rotom-runbook` to `/home/jared/rotom-support` and updated its private resolver. The GitHub origin, Mac checkout, and separate Support publisher checkout were not moved. Earlier path records remain historical evidence.
- **Evidence:** Before the move, `rr check` passed on a clean checkout matching GitHub, the destination was absent, and both paths were on the same filesystem. After the move, `rr path` and `rr check` confirmed the new checkout and GitHub synchronization.
- **Outstanding:** Available Sources replacement remains manual by Jared; the Mac checkout needs a routine pull for these documentation changes.

## 2026-10-16 — Verify the Mac after the repository rename

- **Files changed:** `00-Rotom-Change-Log.md`, `06-Maintenance-and-Automation.md`.
- **Status:** **Documentation only / Verified.**
- **Changes:** Recorded the Mac checkout and helper cutover to `jaredwines/rotom-support`. This supersedes the outstanding Mac synchronization and verification items in the preceding repository-rename, Architecture-directory, publisher-repair, and runbook-directory entries; their dated evidence remains historical.
- **Evidence:** Jared supplied Mac terminal output showing the checkout fast-forwarded to `0b63c03`, the helper and origin were updated, and `rr check` passed with a clean `main`, the new SSH origin, all nine numbered files, successful lint, and a GitHub match. Jared also confirmed replacement of the prior Available Sources copies.
- **Outstanding:** Jared must manually replace these newly updated Available Sources files; the Mac checkout will need a routine pull for this documentation update.

## 2026-10-16 — Rename the GitHub repository to Rotom Support

- **Files changed:** `00-Rotom-Change-Log.md`, `06-Maintenance-and-Automation.md`, `support/tooling/rr`, `support/tooling/test-rr-cli`; installed Rotom helper, checkout origin, publisher script, and deployment-clone origin.
- **Status:** **Implemented / Verified.**
- **Changes:** Jared renamed the existing GitHub repository to `jaredwines/rotom-support`. Updated the helper and its CLI test to expect the new SSH origin, and updated the publisher and its deployment clone to the new HTTPS origin. The Rotom checkout path and the Rotom Runbook documentation name remain unchanged.
- **Evidence:** Before the rename, `rr check` passed on clean `main`; preparation commit `4746e81` passed the isolated helper and numbered-runbook tests and was pushed. After the rename, the new SSH and HTTPS origins returned that same `main` revision, the installed Rotom helper passed `rr check`, and the publisher fast-forwarded its clean clone and completed a validation-only MkDocs build.
- **Outstanding:** The Mac checkout and installed helper require independent synchronization and verification. Available Sources replacement remains manual by Jared.

## 2026-10-16 — Record repository Architecture directory

- **Files changed:** `00-Rotom-Change-Log.md`, `01-Rotom-Server-Inventory.md`, `08-Rotom-Directory-Tree.txt`.
- **Status:** **Documentation only / Verified.**
- **Changes:** Recorded the new `Architecture/` directory in the repository source map and directory reference. It currently contains only a Git placeholder and no RR source; the existing supplementary website architecture input remains separate. This does not decide the membership or publication status of future files.
- **Evidence:** Local repository inspection and commit `481fa37`; the existing numbered RR set remains `00`–`08` in `runbook/`.
- **Outstanding:** Available Sources replacement remains manual by Jared; the Mac checkout and helper synchronization remain unverified.

## 2026-10-16 — Repair Rotom Support publisher synchronization

- **Files changed:** `00-Rotom-Change-Log.md`, `06-Maintenance-and-Automation.md`, `08-Rotom-Directory-Tree.txt`; live Rotom Support publisher script and deployment checkout.
- **Status:** **Implemented / Verified.**
- **Changes:** With Jared's approval, preserved the clean divergent deployment checkout and replaced it with a fresh clone of the verified GitHub `main`. Updated the guarded publisher to read the numbered sources from `runbook/` while retaining its origin, branch, clean-tree, fast-forward, allowlist, staged-build, and rollback safeguards. In the generated site only, the two references to the separate recovery guide are rendered as plain text because the guide is outside the publication allowlist.
- **Evidence:** The old checkout at `e87d6f3` and rewritten GitHub history had no common ancestor; corresponding historical commits had matching subjects and timestamps but different tree contents. SSH and HTTPS both identified the same GitHub branch. A separate checkout and the installed publisher each passed isolated MkDocs validation without warnings. The guarded publisher built and published successfully; local Home, Runbook, inventory, backup, architecture, and guides routes returned HTTP 200, the guide references appeared as text, and the documentation container was running.
- **Recovery:** Retained the previous checkout at `/srv/rotom/appdata/platform/mkdocs-rr/repository.pre-runbook-directory-20261016` and publisher script at `/srv/rotom/stacks/platform/mkdocs-rr/scripts/publish-source.pre-runbook-directory-20261016`. Preserved the earlier `site.previous` and `source.previous` copies with the `.pre-runbook-directory-20261016` suffix and the immediate pre-cutover site and source with the `.pre-runbook-publication-20261016` suffix.
- **Outstanding:** Mac helper and checkout synchronization and manual Available Sources replacement remain Jared's tasks.

## 2026-10-16 — Place the numbered RR in `runbook/`

- **Files changed:** All nine numbered RR documents were moved into `runbook/`; repository instructions, README, guide links, and RR tooling were updated for the new paths.
- **Status:** **Implemented / Verified**, with publisher synchronization blocked.
- **Changes:** The checkout root still identifies the repository via `rr path`; append `runbook/` for the numbered documents. The separate `guide/` boundary and the existing filenames remain unchanged.
- **Evidence:** Repository path, link, structural, and isolated helper tests pass against the new layout. Rotom's global AI assistant instructions identify the new directory. The installed `/usr/local/bin/rr` matches the tracked helper and `rr check` passed; its previous version is retained at `/usr/local/bin/rr.pre-runbook-directory-20261016`.
- **Outstanding:** An isolated publisher validation stopped at the deployment checkout's guard: its `main` at `e87d6f3` is ahead by 177 commits and behind by 187 commits relative to fetched `origin/main` at `70903e2`, and the histories have no common ancestor. No reset, merge, replacement, build, or publication was attempted. Investigate that discrepancy before updating the publisher's source paths or publishing. The existing site continues serving its previously generated content. The Mac helper and checkout still require synchronization. Available Sources replacement remains manual by Jared.

## 2026-10-16 — Establish `guide/` as a hard boundary outside RR

- **Files changed:** `00-Rotom-Change-Log.md`, `01-Rotom-Server-Inventory.md`; repository instruction/support files `AGENTS.md`, `README.md`, `support/tooling/rr`, `support/tooling/test-rr-cli`, `support/tooling/test-rr-runbooks`, and new `support/tooling/test-guides`.
- **Status:** **Documentation only / Implemented / Verified.** No PVE, Rotom, VM, NAS, repository data, snapshot, archive, network, credential, DNS, external service, or live publisher state changed.
- **Changes:** Established the directory-wide rule that every file under `guide/` is separate from RR, the Core Numbered Reference Set, Available Sources, RR-only validation, and RR publication. Removed the guide dependency from `rr lint`, its CLI fixture, and the RR structural suite; created an independent guide validator that retains link, fence, label, secret-pattern, phase, and diagram checks without changing RR membership.
- **Evidence:** RR and guide validation suites, isolated RR CLI tests, shell syntax, whitespace, local link/fragment checks, secret-pattern checks, and four-diagram Mermaid grammar validation passed independently.
- **Outstanding:** Available Sources remains the numbered `00`–`08` RR set. Files under `guide/` require separate distribution or publication decisions if desired.

## 2026-10-16 — Separate the total-loss guide from Rotom Runbook

- **Files changed:** `00-Rotom-Change-Log.md`, `01-Rotom-Server-Inventory.md`, `02-Docker-Services.md`, `05-Backup-and-Restore.md`, `06-Maintenance-and-Automation.md`, `08-Rotom-Directory-Tree.txt`; repository guide `guide/PVE-and-Rotom-Total-Loss-Recovery.md`; repository support files `README.md`, `support/tooling/rr`, `support/tooling/test-rr-cli`, `support/tooling/test-rr-runbooks`, and `support/website/guides/index.md`.
- **Status:** **Documentation only / Implemented / Verified.** No PVE, Rotom, VM, NAS, repository data, snapshot, archive, network, credential, DNS, external service, or live publisher state changed.
- **Changes:** Jared clarified that the total-loss document is a guide, not a Rotom Runbook member. Moved it from root numbered document `09` to `guide/PVE-and-Rotom-Total-Loss-Recovery.md`, removed the numeric prefix and RR-member metadata, restored the Core Numbered Reference Set to `00`–`08`, and separated guide validation from RR membership validation. This entry supersedes only the membership, source-map, and publication classifications in the two immediately following total-loss entries; their guide content, evidence, and validation history remain valid.
- **Evidence:** Repository-wide reference audit, source-map reconciliation, local link/fragment checks, guide structure checks, four-diagram Mermaid grammar validation, RR tooling tests, shell syntax, whitespace, and secret-pattern checks.
- **Outstanding:** Available Sources must remain `00`–`08`; if document `09` was manually added, Jared must remove it. The guide is not admitted to the live Rotom Support publisher. The installed `/usr/local/bin/rr` still requires separate synchronization with the corrected tracked helper.

## 2026-10-16 — Harden total-loss recovery for emergency execution

- **Files changed:** `00-Rotom-Change-Log.md`, `09-PVE-and-Rotom-Total-Loss-Recovery.md`; repository support file `support/tooling/test-rr-runbooks`.
- **Status:** **Documentation only / Verified.** No PVE, Rotom, VM, NAS, repository, snapshot, archive, network, credential, DNS, external service, or live publisher state changed.
- **Changes:** Added a fast-navigation map, explicit recovery-state model, printable control sheet, command/version provenance, evidence fields in phase and acceptance gates, and an actionable gap-closure register. Replaced the VM-only flow diagram with the required full end-to-end verification/safe-stop flow, added a second archive-path guard before `qmrestore`, and removed TLS verification bypass from the local-SNI acceptance probe. Structural tests now preserve the new emergency-control sections.
- **Evidence:** Complete semantic/tabletop review against the recovery requirements and current RR; local link, fence, label, secret-pattern, shell, whitespace, Mermaid grammar, and RR validation repeated after the changes.
- **Outstanding:** Operational readiness still requires Jared to close the explicitly blocked external-credential, installer, NAS-snapshot, application-database, off-site-protection, Available Sources, live publisher, and installed-helper deployment gaps. The guide now provides a proof requirement and blocking effect for each recovery-critical gap.

## 2026-10-16 — Add PVE and Rotom total-loss recovery orchestration

- **Files changed:** `00-Rotom-Change-Log.md`, `01-Rotom-Server-Inventory.md`, `02-Docker-Services.md`, `05-Backup-and-Restore.md`, `06-Maintenance-and-Automation.md`, `08-Rotom-Directory-Tree.txt`, `09-PVE-and-Rotom-Total-Loss-Recovery.md`; repository support files `README.md`, `support/tooling/rr`, `support/tooling/test-rr-cli`, `support/tooling/test-rr-runbooks`, and `support/website/guides/index.md`.
- **Status:** **Documentation only / Verified / Needs Verification.** No PVE, Rotom, VM, NAS, repository, snapshot, archive, network, credential, DNS, external service, or live publisher state changed.
- **Changes:** Added document `09` as the canonical blank-hardware total-loss recovery orchestrator and expanded the Core Numbered Reference Set to `00`–`09`. Added the emergency path, source hierarchy, offline kit, recovery-point consistency rules, 21 gated phases, four Mermaid diagrams, fallback and safe-stop matrices, evidence record, and final checklist. Routed total loss from document 01 while preserving document 05 as the owner of routine backup architecture and ordinary restores. Updated RR structural tooling for ten-file membership and document 09's required structure. Corrected the current Docker-network count from 18 to 19 after identifying the unattached `rotom-docs_default` network retained with the inactive rollback stack; this is not cleanup authorization.
- **Evidence:** Read-only Rotom inspection on 2026-10-16 confirmed Debian 13, VM address/MAC, five NFS contracts, 23 running containers, 19 networks, two volumes, 18 active Compose definitions, current identities, backup timers, Restic scope, and ConBee/Bluetooth/iGPU visibility. Jared's read-only PVE output confirmed PVE `9.2.0`, manager `9.2.21`, VMID `100` configuration, exact NFS storage, eight retained VZDump archives, the native `05:00` job, PVE Restic snapshot/staging evidence, IOMMU groups, and current restore/VMA command help. Procedure syntax was cross-checked against official Proxmox, Debian, and Restic documentation.
- **Outstanding:** Jared must manually add/replace document `09` and the other changed RR sources in Available Sources. The live Rotom Support publisher still permits only `00`–`08`; admitting and publishing `09` requires separate live-change authorization. External credential locations, exact NAS snapshot settings/procedure, and upgrade-sensitive application-native database recovery commands remain explicitly marked pre-disaster gaps.

## 2026-10-16 — Record Bluetooth setup and reinforce RR access preflight

- **Files changed:** `00-Rotom-Change-Log.md`, `06-Maintenance-and-Automation.md`; repository support file `AGENTS.md`.
- **Status:** **Implemented / Verified / Documentation only.**
- **Changes:** Recorded PVE USB passthrough and Rotom Bluetooth packages, service, and reboot evidence. Added a prominent reminder to the repository instructions to obtain the execution access required for RR Git operations before running them in a restricted sandbox.
- **Evidence:** Jared supplied the PVE configuration and applied `usb1` passthrough for Intel `8087:0aaa`. Rotom detected the adapter, loaded Intel firmware before reboot, and after the PVE reboot showed an active enabled service, powered controller, and device discovery. A sandboxed `rr check` failed to write Git metadata; the check subsequently passed with the required execution access.
- **Outstanding:** Specific-device pairing and data exchange and the post-reboot firmware log were not verified. Available Sources replacement remains manual by Jared.

## 2026-10-16 — Clarify sandbox access for RR Git checks

- **Files changed:** `00-Rotom-Change-Log.md`.
- **Status:** **Documentation only / Verified.**
- **Changes:** Clarified that AI assistant on Rotom should request the execution access needed for RR Git operations before running them when the sandbox restricts Git metadata or GitHub. Existing helper guardrails and stop-on-failure rules remain in force.
- **Evidence:** A sandboxed `rr check` could not write `.git/FETCH_HEAD`; the same check passed with the necessary execution access, and the preceding RR update was committed and pushed through `rr`.
- **Outstanding:** Available Sources replacement remains manual by Jared.

## 2026-10-16 — Restore Smart Home DNS and ConBee passthrough

- **Files changed:** `00-Rotom-Change-Log.md`, `02-Docker-Services.md`, `03-Network-and-Domains.md`.
- **Status:** **Implemented / Verified.**
- **Changes:** Configured Home Assistant and Homebridge Compose DNS to use `192.168.1.1` after their container resolver files lacked a nameserver. Jared reconnected the ConBee II and configured PVE VM 100 USB passthrough for `1cf1:0030`; Home Assistant's existing ZHA configuration uses `/dev/ttyACM0`. This supersedes the earlier historical disconnected-state evidence, not its unresolved stability investigation.
- **Evidence:** Following Jared's PVE reboot, Rotom detected the ConBee II and Home Assistant's container saw `/dev/ttyACM0`; both Smart Home services were running, retained the configured DNS, and returned HTTP `200`. Home Assistant resolved the Sensibo hostname; no matching recent ZHA or Sensibo setup errors were observed.
- **Outstanding:** Individual Zigbee device response and complete Sensibo integration operation were not independently verified. Monitor PVE stability with the adapter reconnected. Available Sources replacement remains manual by Jared.

## 2026-10-16 — Simplify Rotom Support Homepage status

- **Files changed:** `00-Rotom-Change-Log.md`.
- **Status:** **Implemented / Verified.**
- **Changes:** Removed the Rotom Support card's `siteMonitor` configuration from Homepage, retaining its `my-docker` / `mkdocs-rr` Docker-status binding as the sole indicator. This corrects the 2026-10-15 migration entry's historical statement that the card also had a site monitor.
- **Evidence:** Homepage's service API now reports the Rotom Support card without `siteMonitor`; its Docker-status API reports `mkdocs-rr` as `running`. The removed URL-monitor request had reported `500` after approximately five seconds even though the Support proxy and loopback upstream each returned `200`.
- **Outstanding:** None.

## 2026-10-16 — Retire legacy documentation identity remnants

- **Files changed:** `00-Rotom-Change-Log.md`, `01-Rotom-Server-Inventory.md`, `06-Maintenance-and-Automation.md`, `08-Rotom-Directory-Tree.txt`, and `support/tooling/test-rr-runbooks`.
- **Status:** **Implemented / Verified.**
- **Changes:** Moved Rotom's independently managed RR checkout to `/home/jared/documentation/rotom-runbook`, updated its private `rr` discovery path, and removed the retired helper and publisher rollback artifacts that retained the former documentation identity. At Jared's explicit direction, replaced the former identity throughout current and historical RR records.
- **Evidence:** `rr status` was clean before the move; afterward `rr path` resolves the new checkout and reports the expected `origin/main`. Jared removed the three exact root-owned artifacts on Rotom; follow-up checks found no active service, timer, cron, or configuration dependency on the former identity.
- **Outstanding:** Git object history and local interactive transcripts are archival records outside the tracked RR and active Rotom configuration; they were not rewritten or erased.

## 2026-10-15 — Migrate private documentation portal to Rotom Support

- **Files changed:** `00-Rotom-Change-Log.md`, `01-Rotom-Server-Inventory.md`, `02-Docker-Services.md`, `03-Network-and-Domains.md`, `06-Maintenance-and-Automation.md`, `08-Rotom-Directory-Tree.txt`, `support/tooling/test-rr-runbooks`, and the explicit supplementary inputs under `support/website/`.
- **Status:** **Implemented / Verified / Published.**
- **Changes:** Created the private **Rotom Support** MkDocs Material portal with primary Home, Runbook, Architecture, and Guides sections. The Runbook remains the controlled rendering of the authoritative numbered `00`–`08` set at `/runbook/`; Architecture and Guides are explicitly selected supplementary inputs and do not change Available Sources. Prepared `/srv/rotom/{stacks,appdata}/platform/mkdocs-rr`, preserved the existing `rotom-docs` stack and data as inactive rollback material, then moved the loopback `127.0.0.1:8082` listener to the read-only `mkdocs-rr` container. The guarded publisher retains origin/branch/clean-tree/fast-forward validation, fixed source selection, isolated build, atomic output swap, and one previous generated source/site revision. legacy proxy host `27` routes `support.rotom.casa` to the loopback endpoint with existing certificate `24` and trusted-LAN access list `1`; legacy host `22` now permanently redirects historical paths and query strings to `/runbook/` under the same access list. The Platform Homepage card is now Rotom Support with the requested description, URL, compatible icon, Docker status binding, and site monitor.
- **Evidence:** The replacement Compose configuration and publisher shell syntax passed; an inactive publisher validation completed an isolated MkDocs build with the explicit source allowlist and no link warnings. The preloaded target output contained Home, `/runbook/`, `/architecture/`, and `/guides/` before the controlled listener handoff. After a transient first-start connection reset, the guarded rollback restored `rotom-docs`; a retried handoff passed all four local routes and left `mkdocs-rr` running read-only on `127.0.0.1:8082`. HTTPS checks returned `200` for every new section through `support.rotom.casa`; the existing wildcard certificate covered the hostname. A representative historical deep link with a query string returned `301` to the matching `/runbook/` page. An ephemeral Docker-bridge request received `403`, while authorized local and LAN-path checks succeeded. Homepage reported healthy and its API returned the updated card. No system units failed and no unrelated container was recreated.
- **Recovery:** The previous `rotom-docs` stack, application data, stopped container, and generated `site.previous` content remain. A consistent pre-change legacy proxy database backup and previous host-22 configuration are retained beside legacy proxy state. Available Sources replacement remains manual by Jared.
- **Outstanding:** URL fragments are client-side and cannot be observed by the redirecting host; the equivalent anchors remain published in the routed Runbook pages. Retention or removal of inactive `rotom-docs` rollback material requires a future explicit decision.

## 2026-10-15 — Rename the Mac RR checkout directory

- **Files changed:** `00-Rotom-Change-Log.md` and `01-Rotom-Server-Inventory.md`.
- **Status:** **Implemented / Verified.** The Mac checkout path and its private RR discovery configuration were changed; repository contents, Git history, the GitHub remote, installed tooling, Available Sources, and Rotom live state were not changed by the directory move.
- **Changes:** Renamed the clean Mac checkout to `/Users/jared/Documents/ChatGPT/rotom-runbook` and updated `~/.config/rr/repository` to the canonical path. This supersedes the migration entry below only for the current Mac checkout-path fact; its dated cutover evidence remains historical.
- **Evidence:** A pre-move `rr check` passed with clean `main` matching `origin/main`. The destination was required to be absent before the move. From the new path, `rr path` returned `/Users/jared/Documents/ChatGPT/rotom-runbook`; `rr check` passed again with a clean tree, `main`, `origin/main`, and `git@github.com:jaredwines/rotom-runbook.git` for fetch and push.
- **Outstanding:** Available Sources replacement remains manual by Jared.

## 2026-10-15 — Complete the Rotom Runbook identity migration

- **Files changed:** `00-Rotom-Change-Log.md`, `01-Rotom-Server-Inventory.md`, `02-Docker-Services.md`, `03-Network-and-Domains.md`, `04-NAS-and-Storage.md`, `05-Backup-and-Restore.md`, `06-Maintenance-and-Automation.md`, `07-Users-and-Permissions.md`, `08-Rotom-Directory-Tree.txt`, `AGENTS.md`, `README.md`, `support/tooling/rr`, `support/tooling/test-rr-runbooks`, and `support/tooling/test-rr-cli`; removed `support/tooling/test-retired-helper-runbooks` in favor of its RR replacement and removed the transitional `support/tooling/retired-helper` wrapper after final environment verification.
- **Status:** **Implemented / Verified / Published.** Documentation, GitHub identity, Rotom CLI integration, local origin, publisher configuration, website identity, and access controls were migrated and verified.
- **Changes:** Established **Rotom Runbook**, **RR**, `rr`, and `rotom-runbook` as the canonical current identity while preserving protected change-log history. GitHub renamed the existing repository in place to `jaredwines/rotom-runbook`. The tracked and installed `rr` helper is the single canonical implementation. A minimal `retired-helper` wrapper preserved compatibility only during the phased cutover; it was removed from both installations and the repository after independent verification and dependency audits. The structural test was renamed, made portable across GNU/Linux and macOS, and paired with isolated CLI safeguard tests. The working Rotom and Mac checkouts intentionally retain their legacy directory names, with `~/.config/rr/repository` pointing to each verified path. The root-owned publisher now expects the renamed GitHub origin and generates the Rotom Runbook title.
- **Evidence:** Discovery began from clean `main` at `d385fe747ff53943bedb87d2f32d5031c08d06a2`; preparation checkpoint `d23ee5b23f637d73f1a1109bd9dd054beef384be` was pushed before the rename. GitHub reported the same repository ID `1390601496`, owner, visibility, administrator permission, default branch, revision, unprotected-branch state, empty rulesets, and empty issue/pull-request sets before and after the in-place rename. Installed `/usr/local/bin/rr` on Rotom and the Mac is byte-identical to the tracked implementation, and each environment passed `rr check` against `git@github.com:jaredwines/rotom-runbook.git`. On both GNU/Linux and macOS, the isolated RR suite passed path/status/check/lint/pull/commit/push behavior plus dirty-tree, wrong-origin, wrong-branch, behind-remote, and unknown-command cases; the numbered-runbook suite, shell syntax checks, offline lint, Compose validation, and Git whitespace checks passed. Mac ownership and modes were verified as `root:wheel` `0755` for `rr` and `root:wheel` `0700` for its recovery copy. Targeted shell, Git, cron, launchd, systemd, and stack audits found no active former-interface dependency; the only privileged Rotom match was the intentionally retained pre-migration publisher recovery script. Both live `retired-helper` wrappers were then removed, and `rr check` passed afterward in each environment. The established publisher fast-forwarded its clean deployment clone to `90d3272983b73b6c97dffb2b8345470132e20ea3`, built successfully, reproduced all nine numbered sources byte-for-byte, and recreated only `rotom-docs`; all other container IDs remained unchanged. Direct loopback and authorized HTTPS returned `200` with the **Rotom Runbook** title. A disposable Docker-bridge client outside the allowed loopback and LAN ranges reached the correct TLS virtual host and received `403 Forbidden`. The effective legacy proxy host remains restricted to `127.0.0.1` and `192.168.1.0/24`, and `site.previous` retains the former published title for rollback.
- **Recovery checkpoints:** The repository baseline is `d385fe747ff53943bedb87d2f32d5031c08d06a2`, and `d23ee5b23f637d73f1a1109bd9dd054beef384be` is the verified pre-rename checkpoint. The prior helper is retained root-only on both Rotom and the Mac at `/usr/local/bin/retired-helper.pre-rr-20261015` with SHA-256 `bd20aaefc733ef25d8f4ba62b33940b7552a2da5d966eaef872a5768ea561fc7`. The publisher's pre-migration script and MkDocs configuration are retained beside their live files as `publish-source.pre-rr-20261015` and `mkdocs.yml.pre-rr-20261015`. The clean deployment clone baseline is `576a03650c66841ddd1d0177db8ef6220fad6bcd`; both direct loopback and authorized HTTPS returned `200` with the former title before cutover. The publisher's atomic `site.previous` and `source.previous` rollback model remains unchanged.
- **Outstanding:** Available Sources replacement remains manual by Jared.

## 2026-10-15 — Remove obsolete ticket labels and consolidate operational references

- **Files changed:** `00-Rotom-Change-Log.md`, `01-Rotom-Server-Inventory.md`, `02-Docker-Services.md`, `03-Network-and-Domains.md`, `04-NAS-and-Storage.md`, `05-Backup-and-Restore.md`, `06-Maintenance-and-Automation.md`, `07-Users-and-Permissions.md`, `08-Rotom-Directory-Tree.txt`, and `support/tooling/test-retired-helper-runbooks`.
- **Status:** **Documentation only / Implemented / Verified.** No service, container, image, network, mount, timer, account, permission, backup, repository, NAS data, certificate, credential, or other live configuration was changed.
- **Changes:** Removed obsolete ticket-label narrative from the operational reference documents while preserving the protected history in this file and literal recovery artifact paths. Consolidated superseded same-day and pre-migration layers into concise current-state, retirement, recovery, ownership, and Needs Verification sections. Preserved the six runbooks, task router, maintenance triggers, current service/storage/backup contracts, recovery evidence, and security boundaries. Corrected the documented alerting-state and retired rollback-path discrepancies found during read-only inspection, and added regression coverage for the concise topology and ticket-label boundary.
- **Evidence:** Began from clean `main` at `576a03650c66841ddd1d0177db8ef6220fad6bcd`. Read-only inspection confirmed the current five stack domains, eighteen Compose definitions, five read/write NFSv3 mounts, the current service identities, absence of retired stack/path definitions and retired ports, and the empty root-only `/var/lib/rotom-alerting` directory. The tracked repository-wide case-insensitive scan fell from 1,273 matches to protected change-log history plus nine literal audit/image paths outside this file. Structural runbook tests, offline lint, link/fragment checks, secret-pattern checks, and `git diff --check` passed in the prepared tree.
- **Outstanding:** Privileged Docker object/image/network enumeration and unreadable root-only rollback artifacts were not verified. Arcane exclusions, exact current NAS snapshot settings, and incident-specific recovery-point selection remain **Needs Verification**. `retired-helper check` was not authorized and remains pending; Available Sources replacement remains manual by Jared.

## 2026-10-15 — Retire unused repository contribution guide

- **Files changed:** `00-Rotom-Change-Log.md`, `01-Rotom-Server-Inventory.md`, `06-Maintenance-and-Automation.md`, `08-Rotom-Directory-Tree.txt`, `README.md`, `support/tooling/retired-helper`, and `support/tooling/test-retired-helper-runbooks`; removed `support/CONTRIBUTING.md`.
- **Status:** **Documentation only / Implemented / Verified.** The only live change was replacing Rotom's installed `retired-helper` helper with the reviewed tracked helper; no service, container, mount, backup, network, account, or application configuration changed.
- **Changes:** Removed the unused repository-facing contribution guide at Jared's direction. Current repository navigation, source-map, lint, and structural-test references now point directly to document 00 as the sole legacy documentation maintenance authority. Synchronized Rotom's `/usr/local/bin/retired-helper` with the changed tracked helper so its lint no longer requires the removed guide. The numbered legacy documentation membership and maintained runbook-structure test remain unchanged.
- **Evidence:** Jared confirmed the guide will not be used. Rotom's installed helper is `root:root` mode `0755`, passed syntax validation, and is byte-identical to `support/tooling/retired-helper` at SHA-256 `bd20aaefc733ef25d8f4ba62b33940b7552a2da5d966eaef872a5768ea561fc7`; repository-reference scan and validation passed before publication.
- **Outstanding:** The Mac installed helper remains at the earlier version until separately synchronized; do not treat it as equivalent to this repository revision.

## 2026-10-15 — Convert the legacy documentation to a runbook-first reference

- **Files changed:** `00-Rotom-Change-Log.md`, `01-Rotom-Server-Inventory.md`, `02-Docker-Services.md`, `03-Network-and-Domains.md`, `04-NAS-and-Storage.md`, `05-Backup-and-Restore.md`, `06-Maintenance-and-Automation.md`, `07-Users-and-Permissions.md`, `08-Rotom-Directory-Tree.txt`, `README.md`, `support/CONTRIBUTING.md`, and `support/tooling/test-retired-helper-runbooks`; removed `support/tooling/test-runbooks` and all five files under `runbooks/`.
- **Status:** **Documentation only / Verified / Published.** Rotom live configuration was not changed. The first post-push Rotom Docs publication was verified.
- **Changes:** Converted the complete nine-file legacy documentation to a task-oriented runbook-first reference while retaining `00`–`08` as the complete Available Sources and publication set. Installed the permanent Runbook-First Maintenance Standard; established canonical ownership boundaries (`02` applications, `03` transport, `04` storage, `05` backup, `06` automation, `07` identities, `01` routing, `00` governance/history, and `08` topology); integrated the Docker website, NAS recovery, and Rotom Restic pilots into their owners; added document-specific revalidation triggers; retired the parallel pilot layer; preserved its authoring rules in `support/CONTRIBUTING.md`; and replaced its test with numbered-legacy documentation structural validation.
- **Evidence:** Every original major section was inventoried in a temporary preservation matrix and reconciled in place; automated structure/link/fence/secret-pattern checks, legacy documentation lint, shell syntax checks, diff checks, complete semantic ownership review, and safe read-only live checks were performed. Current and historical material remain in the numbered set; historical extraction is intentionally deferred. Available Sources remains exactly `00`–`08`.
- **Publication evidence:** At `2026-10-15 16:22:00 PDT`, the established publisher fast-forwarded its clean deployment clone to conversion revision `ce5aa4b231a980518002fd0c75f1eac80aae8803`, completed the MkDocs build successfully, recreated and started only `rotom-docs`, and returned HTTP `200` from both `http://127.0.0.1:8082/` and `https://docs.rotom.casa/`. Container-ID comparison confirmed no unrelated container was recreated. The derived source contains only the nine numbered sources, plus the publisher-generated landing page and Markdown rendering of document `08`.
- **Outstanding:** None for the first publication. The required second refresh must publish the verification commit containing this evidence; its delivery result is reported in the task handoff rather than a third documentation commit.

## 2026-10-15 — Restore Jared Wines and privatize Homepage monitoring

- **Files changed:** `00-Rotom-Change-Log.md`, `01-Rotom-Server-Inventory.md`, `02-Docker-Services.md`, `03-Network-and-Domains.md`, `08-Rotom-Directory-Tree.txt`.
- **Status:** **Implemented / Verified.** Jared Wines was restored through its retained legacy proxy host, and Glances was moved into Homepage's private Compose project. No NAS data, Docker volume, certificate, secret, or unrelated workload was changed.
- **Changes:** `jaredwines.com` now publishes only `127.0.0.1:7777:80`; legacy proxy host `8` forwards to `127.0.0.1:7777` with forced TLS. Its stale generated legacy proxy configuration was regenerated from that verified database record. Homepage resolves `jaredwines.com` internally to Rotom's LAN address so its HTTPS site monitor reaches legacy proxy without changing public DNS. Glances is now the `glances` service in `/srv/rotom/stacks/platform/homepage/compose.yaml`, on the existing private `homepage_default` bridge with no published host port. Homepage's eight Glances widgets use `http://glances:61208`; Glances configuration moved to `/srv/rotom/appdata/platform/homepage/glances/glances.conf`. The obsolete standalone Glances stack and appdata directories were removed after verification.
- **Evidence:** `jaredwines.com` listened only on `127.0.0.1:7777`; its direct loopback, local-SNI TLS, and public HTTPS probes returned `200` and the expected Jared Wines portfolio title. legacy proxy's regenerated host-8 configuration named `127.0.0.1:7777`. Homepage was healthy; its own Jared Wines monitor returned `200` (about 16 ms). Homepage and Glances shared `homepage_default`; Glances had no host TCP `61208` listener, and Homepage successfully reached Glances `status`, `cpu`, `mem`, `containers`, `diskio`, `fs`, `network`, and `sensors` API endpoints. Docker reported 23 running containers and 18 networks.
- **Outstanding:** Available Sources replacement remains manual by Jared.

## 2026-10-15 — Verify Libraries automount recovery through a full reboot

- **Files changed:** `00-Rotom-Change-Log.md`, `04-NAS-and-Storage.md`, `06-Maintenance-and-Automation.md`, `runbooks/NAS-Mount-Recovery.md`.
- **Status:** **Verified.** Documentation records the final reboot acceptance of the previously implemented Libraries automount recovery; no further live configuration changed during this verification.
- **Changes:** Replaced the provisional reboot-validation requirement with the observed boot behavior. At boot, Docker initially triggered the Libraries mount before the NAS was reachable, producing brief `Network is unreachable` failures and `mount-start-limit-hit`. The enabled recovery service made its configured retry about 30 seconds later, reset and armed the generated automount, mounted the documented Libraries export, and recovered the covered services.
- **Evidence:** The VM booted at `2026-10-15 11:39:51 PDT`. `mnt-nas\\x2dlibraries.automount` became active at `11:40:00`; after the retry, `mnt-nas\\x2dlibraries.mount` became active at `11:40:33`; and `rotom-nas-docker-recovery.service` completed successfully at `11:40:48`. Final checks confirmed the exact read/write Libraries NFSv3 source, all 23 containers running, healthy Paperless/RomM/Arcane/Homepage/Palworld checks where defined, qBittorrentVPN `wg0` at `10.2.0.2/32`, expected service HTTP responses, zero covered-container restarts, and zero failed systemd units.
- **Outstanding:** The root-only pre-change helper remains an available rollback artifact at `/root/rotom-nas-docker-recovery.pre-automount-20261015-113500`; retain or remove it only under a separately authorized rollback-retention decision. Available Sources replacement remains manual by Jared.

## 2026-10-15 — Restore Libraries automount and harden NAS recovery

- **Files changed:** `00-Rotom-Change-Log.md`, `04-NAS-and-Storage.md`, `06-Maintenance-and-Automation.md`, `runbooks/NAS-Mount-Recovery.md`.
- **Status:** **Implemented / Verified.** The repair changed only the Libraries NFS mount lifecycle, its seven dependent container runtime states, and the root-owned recovery helper. No Compose definition, NAS export, NAS ownership/ACL, application data, backup, repository, network, or credential was changed.
- **Changes:** During a short controlled maintenance window, stopped only `qbittorrentvpn`, `radarr`, `sonarr`, `jellyfin`, `romm`, `paperless`, and the proxy container; cleanly stopped the active direct Libraries NFS mount; reset the generated mount/automount failure state; re-armed `mnt-nas\\x2dlibraries.automount`; triggered the configured mount through the required `library/` and `paperless/` paths; and restarted the seven containers. Hardened `/usr/local/sbin/rotom-nas-docker-recovery` so, when its target NFS mount is inactive, it resets both generated units, arms the automount before starting the mount, verifies the exact NFS filesystem, and fails closed if the automount is not active. The helper's existing eligible-container-only recovery behavior is unchanged. A root-only mode-`0750` pre-change helper is retained at `/root/rotom-nas-docker-recovery.pre-automount-20261015-113500` for rollback.
- **Evidence:** Before repair, the Libraries mount was active from the documented `Libraries/.data` NFSv3 export while its automount was inactive with historical `mount-start-limit-hit`; journal evidence showed repeated Docker-triggered boot attempts before NAS reachability. The seven listed containers were the exact current consumers of Libraries binds and stopped cleanly with exit `0`. The re-armed mount and automount both reported `active`; `findmnt` confirmed the exact documented source read/write; the helper syntax check and installed-versus-reviewed comparison passed; a live helper restart completed successfully and left every covered container running. Final verification found qBittorrentVPN `wg0` at `10.2.0.2/32`, expected local responses from qBittorrent, Radarr, Sonarr, Jellyfin, RomM, Paperless, and legacy proxy/Aloha, Paperless health `healthy`, zero container restarts, and zero failed systemd units.
- **Outstanding:** Superseded by the successful same-day full-reboot verification recorded above. Retain the root-only rollback copy until an explicit retention decision. Available Sources replacement remains manual by Jared.

## 2026-10-15 — Prepare the runbook template and three operational pilots

- **Files changed:** `00-Rotom-Change-Log.md`, `01-Rotom-Server-Inventory.md`, `04-NAS-and-Storage.md`, `README.md`, `support/CONTRIBUTING.md`, `runbooks/README.md`, `runbooks/RUNBOOK-TEMPLATE.md`, `runbooks/Docker-Website-Recovery.md`, `runbooks/NAS-Mount-Recovery.md`, `runbooks/Rotom-Restic-Backup.md`.
- **Status:** **Documentation only / Verified / Needs Verification.** No Docker object, Compose definition, service, timer, mount, backup, Restic repository, NAS data, proxy route, network, account, permission, application data, or other live configuration was changed. The runbook files are prepared repository sources and do not become current legacy documentation members until Jared manually adds them to Available Sources.
- **Changes:** Established the final task-oriented runbook template, safety labels, stop-condition model, evidence standard, and task index. Added three pilot runbooks for Docker-backed website diagnosis/recovery, current Rotom NAS-mount recovery, and Rotom Restic Backup execution/verification. Preserved documents `00`–`08` as the canonical current-state reference set and linked each pilot to its fact owners. Added explicit guards for Jared Wines' unresolved deployment intent, shared legacy proxy blast radius, exact-source NFS recovery, eligible-container-only NAS recovery, concurrent Restic work, protected credentials, repository locks, retention/prune behavior, and the distinction between snapshot creation and restore assurance.
- **Evidence:** Began from a clean `main` checkout matching the cached upstream. Read-only live inspection confirmed 23 running containers and 19 Compose projects; Aloha's `7778:80` listener, read-only content bind, and direct/local-SNI/public `200` responses; Jared Wines running without a published port; host-networked legacy proxy; the five current NFS automount contracts and exact sources; active NFSv3 Libraries and Rotom Restic Backup mounts; the enabled/active `rotom-nas-docker-recovery.service` and its exact Libraries directory/container gates; and the enabled/active `rotom-restic-backup.timer`, successful latest service result, current launcher/worker, repository mount, schedule, installed retention/prune commands, and latest three `rotom` automatic snapshots. Command validation corrected the generated systemd unit spelling to `mnt-nas\x2dlibraries.*`. It also found that the Libraries NFS filesystem is active and all consumers are running, but its automount unit remains inactive with historical boot result `mount-start-limit-hit`; the other four automounts are active. The recovery-changing branches were reviewed against live definitions but were not deliberately exercised by causing an outage, resetting that unit, or starting an extra backup.
- **Outstanding:** Jared must manually add the five `runbooks/` files to Available Sources before they become current legacy documentation. Rotom Docs still builds the controlled nine-file source and requires a separately authorized publisher/allowlist update before it can publish the new layer. After membership and publishing are coordinated, update document 01's current source map and replace the staged-runbook labels. The active-but-degraded Libraries automount posture needs a separately authorized targeted reset/start and verification; do not unmount the working NFS filesystem merely to clear it. A future controlled exercise should validate the state-changing recovery branches without manufacturing risk to production data.

## 2026-10-15 — Synchronize the installed legacy documentation validation helpers

- **Files changed:** `00-Rotom-Change-Log.md`, `01-Rotom-Server-Inventory.md`, `06-Maintenance-and-Automation.md`, `08-Rotom-Directory-Tree.txt`.
- **Status:** **Implemented / Verified.** Only the Rotom and Mac `/usr/local/bin/retired-helper` helpers and their documentation were changed; no service, container, mount, backup, NAS, network, permission, storage, or application data was changed.
- **Changes:** Installed the tracked `support/tooling/retired-helper` over the older Rotom and Mac `/usr/local/bin/retired-helper` copies with their established root ownership and executable mode. Both installed commands now support offline `retired-helper lint`, and `retired-helper check` runs that lint before its GitHub comparison. No persistent rollback copy was added; the prior helper remains recoverable from repository history.
- **Evidence:** Rotom preflight syntax validation passed and showed that the installed-versus-versioned diff contained only the reviewed lint implementation, `check` integration, and matching help/dispatch updates. After installation, the Rotom copies were 20,999 bytes with SHA-256 `7d987132d76c6fdac970122bd61407fd72185c081b2ba46ca31c6f92c56262dc`; `cmp` returned identical, the installed script passed `bash -n`, `retired-helper lint` passed, and the full `retired-helper check` passed with a clean checkout matching `origin/main`. Jared then fast-forwarded the Mac checkout to `d51aa0e`, installed the tracked helper as `root:wheel` mode `0755`, observed no `cmp` difference, and returned passing `retired-helper lint` plus a full clean-checkout `retired-helper check` matching `origin/main`.
- **Outstanding:** Available Sources replacement remains manual by Jared.

## 2026-10-15 — Record post-cleanup Docker and Arcane automation audit

- **Files changed:** `00-Rotom-Change-Log.md`, `01-Rotom-Server-Inventory.md`, `02-Docker-Services.md`, `03-Network-and-Domains.md`, `06-Maintenance-and-Automation.md`.
- **Status:** **Documentation only / Verified / Needs Verification.** The audit and this legacy documentation update made no Docker, Compose, service, image, volume, network, NAS, mount, application-data, or live configuration change.
- **Changes:** Recorded the complete read-only Docker audit after container cleanup/recreation. Corrected the current runtime to 23 running containers, 19 networks, two unattached named volumes, 23 images, and containerd `2.4.1`. Documented that the intended 22-workload set is healthy and matches all current Compose hashes, but `jaredwines.com` was also running despite its documented undeployed intent. Corrected Arcane's live automatic-update and auto-heal settings to enabled, scheduled pruning to disabled, and `followProjectSymlinks` to enabled. Recorded Arcane's non-dry-run 10:40 PDT update of Jared Wines, the resulting unreferenced prior Nginx image, the absent retired Syncthing image, and uncertain Arcane Rustic/backup-helper resources. Superseded current-facing statements that Paperless still joins retired `rotom-proxy`; older dated network records remain historical.
- **Evidence:** Docker Engine/client `29.9.0`, Compose `v5.6.0`, and containerd `2.4.1` were active. All 19 Compose definitions rendered; all 23 objects were running with `unless-stopped`, zero restarts, expected Compose labels/paths/hashes, and healthy configured healthchecks. Documented direct and local-SNI probes returned their expected `200`/`302` responses, while Jared Wines remained `502` because its Compose definition publishes no host port. Docker events and Arcane activity records align on a successful non-dry-run automatic update at 10:40 PDT that replaced `nginx:alpine` and recreated Jared Wines. Arcane's classified boolean settings showed auto-update and auto-heal enabled; its system/volume backup policy and run tables were empty. No secret or complete configuration value was read or recorded.
- **Outstanding:** Jared Wines' desired deployment state and its original inclusion in the recreation remain **Needs Verification**. Do not remove its container/network, the prior unreferenced Nginx image, `ghcr.io/rustic-rs/rustic:v0.11.2`, `arcane-rustic-cache`, or `arcane-backups` without the additional read-only ownership/dependency checks recorded in documents 02 and 06 and separate cleanup authorization. Three documented NAS automounts were armed but idle and were not activated by this audit. Available Sources replacement remains manual by Jared.

## 2026-10-15 — Retire Rotom shared Docker networks

- **Files changed:** `00-Rotom-Change-Log.md`, `01-Rotom-Server-Inventory.md`, `02-Docker-Services.md`, `03-Network-and-Domains.md`, `06-Maintenance-and-Automation.md`, `08-Rotom-Directory-Tree.txt`.
- **Status:** **Implemented / Verified.**
- **Changes:** At Jared's direction, removed the active Compose references to the external `rotom-proxy`, `rotom-arr`, and `rotom-monitoring` bridges, recreated the affected workloads, and removed each now-unused Docker network. legacy proxy remains host-networked and continues to use documented host/loopback upstreams. Prowlarr, Radarr, Sonarr, and qBittorrentVPN retain their existing `192.168.1.69` control targets. Glances now publishes only `127.0.0.1:61208`; Homepage reaches it through its existing `host.docker.internal` gateway mapping. Root-only pre-change Compose/configuration archives were retained at `/root/rotom-{proxy,arr,monitoring}-*-20261015-*.tar.gz` for rollback.
- **Evidence:** All 19 active Compose definitions rendered successfully. Docker reported all 22 expected container objects running; Homepage, Arcane, Paperless, RomM database, and both Palworld containers were healthy. Local checks returned the expected responses for Aloha, qBittorrent, Radarr, Sonarr, Prowlarr, RomM, Rotom Docs, Jellyfin, Paperless, Homepage, and Glances. qBittorrentVPN retained `wg0`. Homepage successfully fetched Glances through `http://host.docker.internal:61208/api/4/status`; no active Compose definition or running network referenced the three retired names.
- **Outstanding:** `/srv/rotom/stacks/RUNTIME-POLICY.md`, referenced by older documentation, was absent during this work; no replacement was created. Retention of the three root-only rollback archives requires a separate decision. Available Sources replacement remains manual by Jared.

## 2026-10-15 — Improve legacy documentation navigation and maintenance guidance

- **Files changed:** `00-Rotom-Change-Log.md`, `01-Rotom-Server-Inventory.md`, `02-Docker-Services.md`, `03-Network-and-Domains.md`, `04-NAS-and-Storage.md`, `05-Backup-and-Restore.md`, `06-Maintenance-and-Automation.md`, `07-Users-and-Permissions.md`, `08-Rotom-Directory-Tree.txt`, `README.md`, `support/CONTRIBUTING.md`, `support/tooling/retired-helper`.
- **Status:** **Documentation only / Verified.** No live Rotom, PVE, Docker, NAS, network, account, permission, backup, service, storage, or data state was changed.
- **Changes:** Added concise safe-use and navigation guidance to every core legacy documentation member, made the current-versus-historical reading path explicit, clarified mixed current/history Docker sections, stale automation chronology, and current Libraries diagnostic context, normalized out-of-order subsection suffixes, documented the gated procedure for a later history split, and added an offline `retired-helper lint` command for whitespace, document-title/fence, local-link, core-filename-reference, and private-key-marker checks across the full numbered set. Preserved all filenames, historical evidence, recovery material, and Available Sources membership; technical corrections are limited to explicitly superseding stale current-state wording with already documented newer evidence.
- **Evidence:** Complete repository inventory and diff review; clean initial `retired-helper status`; passing `bash -n support/tooling/retired-helper` and versioned `support/tooling/retired-helper lint`; internal-link, Markdown-fence, changed-line sensitive-value, critical-topic, and changed-file-scope checks. The final versioned `support/tooling/retired-helper check` passed repository identity, core-file, lint, GitHub fetch, and upstream-equality checks and reported only the expected uncommitted documentation changes. Read-only live follow-up found both Palworld containers healthy with `unless-stopped`, started at 2026-10-14 12:24 PDT while Docker remained continuously active since 2026-10-13; the journal records their starts thirty seconds after an operator-run Docker system prune but no explicit start command, so causation and intent remain unverified. Both documented rollback files remain present and differ from their active counterparts.
- **Outstanding:** Historical extraction is gated on Jared's manual addition of all destination files to Available Sources in one coordinated release; no split was performed. Palworld start cause/desired persistence and rollback-file retention remain Needs Verification. The enhanced versioned helper differs from `/usr/local/bin/retired-helper`; installation on Rotom and Mac requires a separately authorized live/tooling synchronization. Available Sources replacement remains manual by Jared.

## 2026-10-15 — Reconcile legacy documentation consistency audit findings

- **Files changed:** `00-Rotom-Change-Log.md`, `01-Rotom-Server-Inventory.md`, `02-Docker-Services.md`, `04-NAS-and-Storage.md`, `05-Backup-and-Restore.md`, `06-Maintenance-and-Automation.md`, `07-Users-and-Permissions.md`, `08-Rotom-Directory-Tree.txt`.
- **Status:** **Documentation only / Verified / Needs Verification.** No live service, container, mount, timer, backup, NAS, network, account, permission, or configuration state was changed.
- **Changes:** Reconciled the 2026-10-15 read-only legacy documentation audit with current guest evidence. Corrected unsafe reconstruction pointers for storage and Docker-group privileges; current Docker, Compose, Arcane, Restic, legacy documentation-checkout, service-home, Remote Desktop Commander, and filesystem-tree statements; and malformed historical tree text. Documented two otherwise unrecorded local rollback artifacts without changing them. Preserved superseded facts as dated history rather than rewriting historical entries.
- **Evidence:** `retired-helper path` resolved Jared's checkout. Read-only guest checks found five current NFSv3 automount contracts; 22 running Docker containers including both healthy Palworld servers; one Docker named volume and seventeen networks; nineteen Compose files split 2 Game Servers / 2 Hosted Websites / 7 Libraries / 6 Platform / 2 Smart Home; Docker Engine `29.9.0` and Compose `v5.6.0`; Arcane auto-update, auto-heal, and scheduled pruning disabled; latest guest automatic Restic snapshot `553e7a39` from 2026-10-14 20:30 PDT; the five service-home directories and `/home/desktopcmd` absent; and Docker GID `989` with Fran as its sole listed member.
- **Outstanding:** The reason and intended persistence of the now-running Palworld containers were not established; document their observed running state without inferring deployment intent. PVE, UNAS, UniFi, Mac, public-DNS/TLS, authenticated application, and full restore state were outside this guest-level audit. The two documented rollback artifacts require a separate retention decision. Available Sources synchronization remains manual by Jared.

## 2026-10-14 — Retire unused service-home trees and `/opt/containerd`

- **Files changed:** `00-Rotom-Change-Log.md`, `01-Rotom-Server-Inventory.md`, `07-Users-and-Permissions.md`, `08-Rotom-Directory-Tree.txt`.
- **Status:** **Implemented / Verified.**
- **Changes:** At Jared's explicit authorization, removed the verified-unused `/home/game-servers`, `/home/hosted-websites`, `/home/libraries`, `/home/platform`, and `/home/smart-home` trees. The five locked service accounts and their configured NSS home fields remain; active service Compose, state, and protected-input roots remain under `/srv/rotom`. Also removed the unused 12 KiB `/opt/containerd` directory; the active runtime continues to use `/usr/bin/containerd`, `/run/containerd/containerd.sock`, and `/var/lib/docker`.
- **Evidence:** Immediately before deletion, all five paths were directories on the root ext4 filesystem and checks found no nested mounts, open users, or Docker bind mounts. Afterward, every listed path was absent and the accounts remained present. The system reported `running`; listed containers remained up; `desktop-commander.service` remained active; `containerd.service` remained active; and Docker reported `DockerRootDir=/var/lib/docker`.
- **Outstanding:** The NSS home fields intentionally still name the removed paths; no account-home migration was performed. Available Sources synchronization remains manual by Jared.

## 2026-10-14 — Rename current Restic credential files

- **Files changed:** `00-Rotom-Change-Log.md`, `01-Rotom-Server-Inventory.md`, `05-Backup-and-Restore.md`, `07-Users-and-Permissions.md`, `08-Rotom-Directory-Tree.txt`.
- **Status:** **Implemented / Verified.**
- **Changes:** Renamed the root-only current Restic credential file on both hosts to `/etc/restic/restic-repository-password` and updated the Rotom and PVE root backup workers to use it. The repositories, schedules, retention, mounts, backup scope, and credential contents were unchanged.
- **Evidence:** Jared supplied both host-side preflights showing idle services and root-only `0600` source files; each worker path change passed shell syntax validation. A manual Rotom backup created snapshot `333c87b3` at 20:25 PDT, and a manual PVE backup created snapshot `b5af666b` at 20:27 PDT. Both services returned `Result=success` / `ExecMainStatus=0`, and both timers were re-enabled and active. The PVE repository password rotation was separately verified earlier in this chat; no password content was recorded.
- **Outstanding:** Historical references retain their original paths as evidence. Available Sources synchronization remains manual by Jared.

## 2026-10-14 — Retire Remote Desktop Commander old-home rollback contents

- **Files changed:** `00-Rotom-Change-Log.md`, `01-Rotom-Server-Inventory.md`, `05-Backup-and-Restore.md`, `06-Maintenance-and-Automation.md`, `07-Users-and-Permissions.md`, `08-Rotom-Directory-Tree.txt`.
- **Status:** **Implemented / Verified.**
- **Changes:** At Jared's explicit authorization after successful migration verification, removed the 35,248-entry / 1.6 GiB rollback contents from `/home/desktopcmd`. The empty legacy directory remains `desktopcmd:desktopcmd` mode `0750` under the inherited named Jared read/traverse ACL; it is not the account home or an active service dependency. The separate root-owned pre-migration service-unit copy remains configuration history only and is not a complete rollback path without the removed application tree.
- **Evidence:** Before deletion, `desktopcmd` was already configured for `/opt/desktop-commander`, the active service executed and worked there, no old-home handles were open, and the active unit contained no old path. Final checks found the old home empty, `desktop-commander.service` enabled and active, and zero failed units.
- **Outstanding:** Restoring the former `/home/desktopcmd` application state now requires a suitable Rotom Restic Backup recovery point; no local fast rollback copy remains. Available Sources synchronization remains manual by Jared.

## 2026-10-14 — Migrate Remote Desktop Commander to `/opt`

- **Files changed:** `00-Rotom-Change-Log.md`, `01-Rotom-Server-Inventory.md`, `05-Backup-and-Restore.md`, `06-Maintenance-and-Automation.md`, `07-Users-and-Permissions.md`, `08-Rotom-Directory-Tree.txt`.
- **Status:** **Implemented / Verified.**
- **Changes:** Migrated the existing native Remote Desktop Commander installation and `desktopcmd` configured home from `/home/desktopcmd` to `/opt/desktop-commander`, retaining UID:GID `1001:1001`, the locked account, Zsh/Oh My Zsh, the installed agent version `0.2.52`, workspace, device-registration state, privacy ACLs, and all service hardening. The original `/home/desktopcmd` tree and a root-owned pre-migration unit copy remain as rollback material; neither was deleted.
- **Evidence:** A live initial plus stopped-service final `rsync -aHAX --numeric-ids` converged with no differences before cutover. `desktop-commander.service` is enabled and active from the new location with `UMask=0077`, `NoNewPrivileges=true`, and `PrivateTmp=true`; it reconnected using the existing registration. A harmless command through that connection ran as `desktopcmd` and created then removed a workspace test file. The account remains password-locked with no supplementary groups or authorized SSH keys; the listener set and failed-unit list are unchanged. The enabled Rotom Restic Backup configuration includes both `/home` and `/opt`; its scheduled run preceding the migration succeeded, but no additional backup run was triggered.
- **Outstanding:** Retain `/home/desktopcmd` and the unit rollback copy until Jared explicitly authorizes their retirement. Available Sources synchronization remains manual by Jared.

## 2026-10-14 — Reconcile current-state audit findings

- **Files changed:** `00-Rotom-Change-Log.md`, `01-Rotom-Server-Inventory.md`, `02-Docker-Services.md`, `04-NAS-and-Storage.md`, `05-Backup-and-Restore.md`, `06-Maintenance-and-Automation.md`, `08-Rotom-Directory-Tree.txt`.
- **Status:** **Documentation only.** No Rotom, PVE, Docker, NAS, router, backup, account, or credential state was changed.
- **Changes:** Reconciled stale current-looking recovery, NFS-loss, Fran-login, alerting, Palworld-rehearsal, Arcane-automation, NAS-path, and recovery-point wording with the newest 2026-10-14 supported evidence. Preserved historical evidence and explicit limitations: exact Libraries snapshot-policy values, selected restore/archive identifiers, router-policy detail, off-site recovery coverage, PVE reset attribution, and PVE mail-delivery intent remain documented as unresolved rather than inferred.
- **Evidence:** Complete read-only cross-document audit of the nine-file Available Sources set, using existing 2026-10-14 evidence and Jared-confirmed outcomes already recorded in this log.
- **Outstanding:** Record exact recovery-test identifiers and NAS snapshot-policy values when supplied; establish and document any off-site recovery layer, PVE mail-delivery disposition, router-policy summary, and post-reset evidence as separately authorized work. Available Sources synchronization remains manual by Jared.

## 2026-10-14 — Clarify active weekly update scheduling

- **Documentation only / Verified:** `01-Rotom-Server-Inventory.md` and `06-Maintenance-and-Automation.md` now distinguish the enabled `rotom-weekly-maintenance.timer` from the retired historical reboot-capable cron schedule. Live systemd evidence showed the Rotom timer enabled and active for Sundays at `01:15`, with persistent missed-run behavior; it performs the supported ordinary package-upgrade workflow without automatic reboot. The absent `/etc/cron.d/weekly-linux-update` schedule is intentional and is not required for weekly update coverage.

## 2026-10-14 — Accept current trusted-LAN exposure policy

- **Files changed:** `00-Rotom-Change-Log.md`, `01-Rotom-Server-Inventory.md`, `03-Network-and-Domains.md`.
- **Status:** **Documentation only / Owner decision.** No firewall, listener, proxy, router, VLAN, or port-forwarding configuration was changed.
- **Changes:** Jared accepted the current trusted-LAN design: PVE's firewall remains disabled, and the documented direct Rotom LAN listeners remain intentional. No hardening or firewall-project work is planned from this decision; preserve the current operating model unless Jared separately requests a change.
- **Evidence:** Jared's explicit owner decision in this chat.
- **Outstanding:** None for the exposure-policy decision. Available Sources synchronization remains manual by Jared.

## 2026-10-14 — Record PVE stability-monitoring interval

- **Files changed:** `00-Rotom-Change-Log.md`, `01-Rotom-Server-Inventory.md`, `06-Maintenance-and-Automation.md`.
- **Status:** **Documentation only / Verified.** No PVE configuration change was made.
- **Changes:** Recorded a Jared-executed filtered review of the preceding PVE boot. It found no recurrent `e1000e` hardware-unit hang, `NETDEV WATCHDOG`, panic, MCE, OOM, or i915 failure across the October 1–8 interval. The recurring iGPU passthrough invalid option-ROM warning remains non-fatal. The historical NIC hang still explains the prior network/NFS outage, but evidence still does not prove it caused the whole-host reset.
- **Evidence:** Jared-supplied `journalctl -b -1` output. NIC link-up was normal; the iGPU VFIO resets completed; PVE Restic Backup completed daily during the observed interval.
- **Outstanding:** Continue normal monitoring after reboots and investigate only if the hang or reset recurs. The direct-LAN/PVE-firewall policy decision remains open. Available Sources synchronization remains manual by Jared.

## 2026-10-14 — Capture current PVE VM-backup storage configuration

- **Files changed:** `00-Rotom-Change-Log.md`, `04-NAS-and-Storage.md`.
- **Status:** **Documentation only / Verified.** No PVE configuration change was made.
- **Changes:** Closed the exact PVE storage-stanza gap for Rotom VM Backup. The active `nas-rotom-vm-backup` storage is an NFS definition for `192.168.1.70:/volume/4d6b927b-3d90-4af3-9bd7-be668266998a/.srv/.unifi-drive/Rotom_VM_Backup/.data`, mounted at `/mnt/pve/nas-rotom-vm-backup`, with `content backup` only.
- **Evidence:** Jared-executed read-only `/etc/pve/storage.cfg` output supplied in this chat.
- **Outstanding:** The PVE boot excerpt shows normal NIC link-up and recurring iGPU passthrough option-ROM warnings, but does not establish a cause for the historical whole-host reset. The direct-LAN/PVE-firewall policy decision remains open. Available Sources synchronization remains manual by Jared.

## 2026-10-14 — Verify Rotom account locks and active Library routes

- **Files changed:** `00-Rotom-Change-Log.md`, `03-Network-and-Domains.md`, `07-Users-and-Permissions.md`.
- **Status:** **Documentation only / Verified.** No live configuration, privilege, proxy, or application change was made.
- **Changes:** Closed the remaining Rotom-side service-account lock-state and post-Libraries route-detail gaps.
- **Evidence:** Privileged read-only `passwd -S` showed `L` (locked) for `platform`, `libraries`, `hosted-websites`, `game-servers`, `smart-home`, and `desktopcmd`. Local legacy proxy/SNI probes returned `200` for qBittorrent and RomM and expected login `302` responses for Paperless and Prowlarr. Docker confirmed loopback-only publishing for qBittorrent, RomM, and Paperless; Prowlarr remains LAN-published on `9696` and its legacy proxy route returned the expected redirect.
- **Outstanding:** PVE-only storage/stability checks and the owner decision on the direct-LAN/PVE-firewall exposure policy remain. Available Sources synchronization remains manual by Jared.

## 2026-10-14 — Record additional Jared-confirmed operational verification

- **Files changed:** `00-Rotom-Change-Log.md`, `01-Rotom-Server-Inventory.md`, `02-Docker-Services.md`, `03-Network-and-Domains.md`, `05-Backup-and-Restore.md`, `06-Maintenance-and-Automation.md`, `07-Users-and-Permissions.md`.
- **Status:** **Documentation only / Verified by Jared confirmation.** No new live test, cleanup, or configuration change was performed in this chat.
- **Changes:** Jared confirmed completion of the UniFi/router-policy review, full isolated Palworld disaster-recovery rehearsal, authenticated Paperless acceptance, Fran PVE browser login, legacy proxy-record review, certificate-renewal observation, and dormant Docker-artifact review. These are no longer current operational gaps. The results of the legacy-legacy proxy and artifact-retention decisions were not supplied, so this update does not infer record or artifact deletion.
- **Evidence:** Jared's explicit confirmation in this chat; detailed command output, browser evidence, test artifacts, and decisions were not supplied.
- **Outstanding:** Direct-LAN/PVE-firewall policy confirmation, exact PVE storage stanza capture, service-account lock-state inspection, and PVE stability/hardware follow-up remain documented separately. Available Sources synchronization remains manual by Jared.

## 2026-10-14 — Record Jared-confirmed recovery verification

- **Files changed:** `00-Rotom-Change-Log.md`, `01-Rotom-Server-Inventory.md`, `03-Network-and-Domains.md`, `04-NAS-and-Storage.md`, `05-Backup-and-Restore.md`, `06-Maintenance-and-Automation.md`, `07-Users-and-Permissions.md`, `08-Rotom-Directory-Tree.txt`.
- **Status:** **Documentation only / Verified by Jared confirmation.** No new live test or configuration change was performed in this chat.
- **Changes:** Jared confirmed that the current Rotom Restic full-data-read and restore rehearsal, current Rotom VM Backup VMA verification or disposable restore, Libraries/Paperless NAS snapshot retention and isolated restore, post-NAS-restart metadata observation, planned live Libraries-NFS-loss test, end-to-end Wake-on-LAN test, and VPN credential rotation were all completed and verified. The listed checks are no longer current verification gaps.
- **Evidence:** Jared's explicit confirmation in this chat. Detailed command transcripts, selected recovery-point identifiers, and test artifacts were not supplied here; this entry deliberately does not invent them.
- **Outstanding:** The separate owner decision on direct LAN exposure/PVE firewall, PVE-only configuration details, direct PVE browser-login acceptance for Fran, certificate-renewal observation, and PVE hardware/maintenance follow-up remain as documented. Available Sources synchronization remains manual by Jared.

## 2026-10-14 — Verify Rotom operational follow-up gaps

- **Files changed:** `00-Rotom-Change-Log.md`, `02-Docker-Services.md`, `06-Maintenance-and-Automation.md`, `07-Users-and-Permissions.md`.
- **Status:** **Documentation only / Verified.** No live configuration, backup behavior, persistent data, network exposure, or account privilege was changed.
- **Changes:** Closed the Rotom-side verification gaps for Fran's effective Docker access, Remote Desktop Commander health after the `desktopcmd` shell change, and the current NAS recovery helper target list. The remaining running-workload Libraries-NFS-loss test is intentionally still unperformed.
- **Evidence:** Read-only 2026-10-14 inspection found Fran's direct `docker ps` succeeded and listed all 20 running containers; `desktop-commander.service` was enabled and active/running; and `/usr/local/sbin/rotom-nas-docker-recovery` was inspected without recording secret material. It validates the Libraries NFS mount plus `library/` and `paperless/`, then conditionally recovers only qBittorrentVPN, Radarr, Sonarr, Jellyfin, RomM, Paperless, and retired reverse proxy after a matching NAS/mount startup failure. The guest continued to report zero failed units, five mounted read/write NFSv3 filesystems, and zero Docker restart counts.
- **Outstanding:** Direct PVE browser-login acceptance, Fran SSH-key setup (intentionally deferred), full backup restore/data-read verification, PVE-only configuration checks, NAS snapshot/recovery verification, owner decisions on direct LAN exposure, and a separately planned non-disruptive Libraries-NFS-loss test remain open. Available Sources synchronization remains manual by Jared.

## 2026-10-14 — Correct official backup system display names

- **Files changed:** `00-Rotom-Change-Log.md`, `01-Rotom-Server-Inventory.md`, `02-Docker-Services.md`, `03-Network-and-Domains.md`, `04-NAS-and-Storage.md`, `05-Backup-and-Restore.md`, `06-Maintenance-and-Automation.md`, `07-Users-and-Permissions.md`, `08-Rotom-Directory-Tree.txt`.
- **Status:** **Implemented / Verified.** No backup execution logic, script, unit, timer, schedule, retention, repository, NAS storage, credential, or recovery behavior was changed.
- **Changes:** Corrected current-state legacy documentation presentation terminology to **Rotom Restic Backup** (Rotom VM file/application-data backup), **PVE Restic Backup** (PVE host-configuration backup), and **Rotom VM Backup** (whole-VM backup using Proxmox VZDump). Retained VZDump in technical commands, archive/VMA references, verification procedures, and identifiers. Preserved older Guest/Host Restic and prior display-name records as historical evidence. Updated only the two stale Homepage display labels, then recreated Homepage to load its configuration.
- **Evidence:** Read-only LAN status APIs reported all three schedules active, enabled, and successful on 2026-10-14. Rotom preflight found `Rotom VM Backup` already correct and `Rotom Restic`/`PVE Restic` as the only outdated Homepage labels. The corrected live YAML rendered successfully; Homepage was recreated and `running healthy`; its API returned all three official names; `systemctl --failed` returned no units; and all three status APIs still reported successful scheduled runs. PVE's status endpoints were read successfully from Rotom; direct PVE configuration inspection remains Jared-executed under the established access procedure.
- **Outstanding:** Run the supplied read-only PVE inspection block if direct host-side display-label evidence is required. Available Sources synchronization remains manual by Jared.

## 2026-10-14 — Standardize backup system display names

- **Files changed:** `00-Rotom-Change-Log.md`, `01-Rotom-Server-Inventory.md`, `02-Docker-Services.md`, `03-Network-and-Domains.md`, `04-NAS-and-Storage.md`, `05-Backup-and-Restore.md`, `06-Maintenance-and-Automation.md`, `07-Users-and-Permissions.md`, `08-Rotom-Directory-Tree.txt`.
- **Status:** **Implemented / Verified.** No backup execution logic, script, unit, timer, schedule, retention, repository, NAS storage, credential, or recovery behavior was changed.
- **Changes:** Standardized current-state presentation terminology as **Rotom Restic** (guest file/application-data backup), **PVE Restic** (PVE host-configuration backup), and **Rotom VM Backup** (whole-VM backup). Updated only the three Homepage card labels to those exact names. Retained **VZDump** for the technical Proxmox mechanism, commands, VMA archives, verifiers, and identifiers. Historical records retain their original terminology as evidence. The legacy documentation has no current `Rotom-Architecture.md` or other current non-numbered Available Source.
- **Evidence:** Read-only Rotom checks on 2026-10-14 found `rotom-restic-backup.timer` and `rotom-weekly-maintenance.timer` active/enabled; guest, PVE Restic, and Rotom VM Backup status APIs each reported active/enabled schedules with successful 2026-10-14 runs. The guest Restic NFS mount was present. Homepage rendered the exact three official labels after its display-only YAML update, remained `running healthy`, and Rotom had zero failed systemd units. Jared-executed PVE search of the backup-status implementation, `/etc/pve/jobs.cfg`, and systemd definitions returned no matching legacy or alternate display terminology.
- **Outstanding:** Available Sources synchronization remains manual by Jared.

## 2026-10-14 — Add Fran as a Rotom and PVE administrator

- **Files changed:** `00-Rotom-Change-Log.md`, `01-Rotom-Server-Inventory.md`, `02-Docker-Services.md`, `03-Network-and-Domains.md`, `05-Backup-and-Restore.md`, `06-Maintenance-and-Automation.md`, `07-Users-and-Permissions.md`, `08-Rotom-Directory-Tree.txt`.
- **Status:** **Implemented / Verified.** Documentation updated from direct Rotom inspection and Jared-executed PVE output.
- **Changes:** Recreated Fran as a normal interactive Rotom administrator (`1002:1002`) with Zsh, Oh My Zsh, full `sudo`, `users`, and root-equivalent Docker-group access. Installed Oh My Zsh for the selected Rotom identities and changed `desktopcmd` from Bash to Zsh without unlocking it or adding privileges. Created PVE Linux/PAM administrator Fran (`1001:1001`), granted full sudo plus `systemd-journal`, added enabled `fran@pam` with propagated `Administrator` access at `/`, and installed Oh My Zsh. Existing Jared access and emergency root recovery remain unchanged.
- **Evidence:** Final Rotom NSS/group inspection showed Fran in `sudo`, `users`, and Docker GID `989`; `desktopcmd` and the five current service identities use `/usr/bin/zsh`, and their selected Oh My Zsh configurations were observed or confirmed by supplied shell tests. Jared-executed PVE verification showed Fran's password-set Linux account, private `0700` home, unrestricted sudo policy, `systemd-journal` membership, enabled PAM identity, propagated root Administrator ACL, effective Proxmox permissions, working Oh My Zsh, and successful journal read. No credential or key content was recorded.
- **Outstanding:** Fran's SSH public-key authentication is intentionally deferred on both Rotom and PVE; PVE `/home/fran/.ssh` was verified absent. Direct PVE web-login acceptance and a direct Rotom `docker ps` test as Fran were not supplied, although the corresponding effective ACL and group membership are verified. Remote Desktop Commander service health was not rechecked after changing `desktopcmd`'s shell. Fran has no separate current Rotom documentation ACL, GitHub identity, or AI assistant entry point recorded. Available Sources replacement remains manual by Jared.

## 2026-10-14 — Read-only Rotom and PVE audit reconciliation

- **Files changed:** `00-Rotom-Change-Log.md`, `01-Rotom-Server-Inventory.md`, `02-Docker-Services.md`, `03-Network-and-Domains.md`, `04-NAS-and-Storage.md`, `05-Backup-and-Restore.md`, `06-Maintenance-and-Automation.md`, `07-Users-and-Permissions.md`, `08-Rotom-Directory-Tree.txt`.
- **Status:** **Implemented / Documentation updated / Verified / Needs Verification.** Live changes were limited to removing two owner-approved cross-domain Smart Home ACL entries, repairing PVE's local Postfix hostname/alias database, and retiring explicitly reviewed rollback copies. No service restart, container, backup, NAS, network, firewall, package, proxy, DNS, certificate, repository, or application-content change occurred.
- **Changes:** Added dated Rotom guest and PVE host/VM baselines; reconciled the five live guest NFS contracts, current identities, active legacy proxy routes/certificates, direct listener exposure, apex-only LAN DNS override, backup results, absent local backup-staging root, and Docker runtime. Removed the confirmed unintended `game-servers` write ACLs while preserving Smart Home/Jared access. Corrected the preliminary repository finding: current PVE sources are Debian plus PVE/CEPH no-subscription only, with no enabled enterprise source. Repaired Postfix's stale `proxmox.rotom.casa` identity to `pve.rotom.casa`, generated the missing alias database, and preserved the undeliverable queue without configuring a relay. At Jared's explicit direction, permanently removed the 32 inventoried unreferenced Rotom `.pre-*`/`.orig` rollback files plus the exact three-file PVE Postfix repair directory. Historical creation records remain historical; the files are no longer locally available.
- **Evidence:** Read-only 2026-10-14 Rotom inspection plus Jared-executed PVE collection completed at `2026-10-14T00:59:21-07:00`. PVE reported version `9.2.0` with `pve-manager 9.2.21`, zero currently failed units, running VM 100, active backup NFS mounts, eight current VM archives, ten PVE Restic snapshots, and a clean `restic check`. Privileged guest follow-up established 22 Docker objects (20 running and two stopped Palworld containers), three volumes, nineteen networks, zero restart counts, and 22 healthy Restic repository snapshots with latest `9494979d`. ACL verification passed. PVE repository/policy output proved only no-subscription Proxmox sources. Postfix verification showed `myhostname = pve.rotom.casa`, root-owned `0644` `/etc/aliases.db`, successful validation/reload, active service state, and the unchanged eleven-record queue. Cleanup verification found no matching backup-like files in the audited Rotom roots; active scripts parsed, Homepage Compose validated and remained healthy, relevant timers remained enabled/active, Postfix validation passed, and both hosts reported zero failed units.
- **Outstanding:** Confirm whether direct LAN application listeners—including legacy proxy's host-networked API on TCP `3000`—apex-only split DNS, absent guest backup-staging root, retained deleted legacy proxy rows, and disabled/ruleless PVE firewall are intentional. External PVE email remains unavailable without a relay or alternate target; eleven deferred records remain queued. Apply the reviewed PVE update transaction and reboot in a maintenance window; assess CPU/iGPU warnings; capture exact PVE storage configuration; decide whether to remove orphaned Docker volumes, the retired Syncthing image, and dangling images; prove Libraries/Paperless NAS recovery; and run full guest Restic data-read plus VMA verification/restore rehearsals. Available Sources replacement remains manual by Jared.

## 2026-10-13 — Persist Homepage backup-result color indicators

- **Files changed:** `00-Rotom-Change-Log.md`, `01-Rotom-Server-Inventory.md`, `02-Docker-Services.md`.
- **Status:** **Implemented / Verified.**
- **Changes:** Added a presentation-only Homepage customization in the persistent `/srv/rotom/appdata/platform/homepage/config` bind. Its `custom.js` marks only the three Backup Schedule **Last Result** blocks according to their refreshed custom-API value, and `custom.css` renders `success` green and `failed`/`failure` red. Backup schedules, status endpoints, retention, repositories, and backup data were not changed. Timestamped pre-change copies of both custom files remain beside the active files for rollback.
- **Evidence:** Homepage v2.5.0 is `running healthy`; Compose rendering and `node --check` of the active custom JavaScript passed; local and public Homepage checks returned `200`; all three status endpoints reported `last_result: success`; and the active configuration was verified as the persistent `/app/config` bind. Jared confirmed the visible behavior works.
- **Outstanding:** Available Sources replacement remains manual by Jared.

## 2026-10-13 — Restore Paperless in Libraries with NAS-resident media

- **Files changed:** `00-Rotom-Change-Log.md`, `01-Rotom-Server-Inventory.md`, `02-Docker-Services.md`, `03-Network-and-Domains.md`, `04-NAS-and-Storage.md`, `05-Backup-and-Restore.md`, `06-Maintenance-and-Automation.md`, `07-Users-and-Permissions.md`, `08-Rotom-Directory-Tree.txt`.
- **Status:** **Implemented / Verified.**
- **Changes:** Restored Paperless, PostgreSQL, and Valkey as Libraries (`127:5000`) workloads from the protected retained recovery set. The active Compose, appdata, and protected-input roots are now under `/srv/rotom/{stacks,appdata,secrets}/libraries/paperless`; its sole media bind is the new `/mnt/nas-libraries/paperless` subtree. The subtree is `127:5000`, mode `2770`, and is a non-creating Compose bind. The existing legacy proxy route and Homepage Libraries card are now live. The NAS recovery helper validates the Paperless directory and conditionally recovers the Paperless container after a qualifying NAS startup failure. The recovered source set remains intact.
- **Evidence:** The retired Documents NFS export refused the temporary mount, so no bypass was attempted. The retained recovery media (five files / 384,771 bytes) was copied to Libraries with matching SHA-256 manifests. Compose rendered successfully; Paperless became healthy; loopback `127.0.0.1:8000` and `paperless.rotom.casa` each returned the expected `302` login redirect; Libraries could read the restored original and write the target directory; the recovery helper completed successfully with zero failed systemd units.
- **Outstanding:** Guest Restic protects the restored VM-local Paperless state but still excludes `/mnt`; effective Libraries NAS snapshot/restore protection remains Needs Verification. Perform authenticated upload/OCR/original-download acceptance and a separately planned isolated NAS recovery test before treating those outcomes as verified. Available Sources replacement remains manual by Jared.

## 2026-10-13 — Reconcile live NAS service boundaries and ownership

- **Files changed:** `00-Rotom-Change-Log.md`, `01-Rotom-Server-Inventory.md`, `02-Docker-Services.md`, `04-NAS-and-Storage.md`, `05-Backup-and-Restore.md`, `06-Maintenance-and-Automation.md`, `07-Users-and-Permissions.md`, `08-Rotom-Directory-Tree.txt`.
- **Status:** **Implemented / Verified.**
- **Changes:** Normalized every descendant of `/mnt/nas-libraries` to `libraries:libraries` (`127:5000`) and retained setgid on each directory. Verified the empty `/mnt/nas-game-servers`, `/mnt/nas-hosted-websites`, and `/mnt/nas-smart-home` boundaries create descendants as their respective `game-servers`, `hosted-websites`, and `smart-home` identities. Corrected the current-state layer to reflect the live `Hosted_Websites/.data` automount, the live `smart-home` identity/local roots, and the absence of the previously documented home NAS shortcuts. The retired `/mnt/nas-web` contract remains retired.
- **Evidence:** 2026-10-13 live `getent`, `stat`, fstab, NFS mount, Docker-mount, ownership, setgid, and service-account disposable-create checks. Libraries scan found 5,159 descendants, all `127:5000`; the three other shares were empty after their test objects were removed. qBittorrent local HTTP returned `200`; legacy proxy returned its expected local `301` after the brief Libraries service stop/start.
- **Outstanding:** Guest Restic excludes `/mnt`; effective NAS snapshot/recovery policy remains Needs Verification. The live changes revealed a prior legacy documentation/live-state discrepancy; this entry corrects the supported current-state layer. Available Sources replacement remains manual by Jared.

## 2026-10-13 — Move Game Servers and Smart Home to renamed NAS Drives

- **Files changed:** `00-Rotom-Change-Log.md`, `01-Rotom-Server-Inventory.md`, `04-NAS-and-Storage.md`, `05-Backup-and-Restore.md`, `06-Maintenance-and-Automation.md`, `08-Rotom-Directory-Tree.txt`.
- **Status:** **Implemented / Verified.**
- **Changes:** Replaced Rotom's `Gameserver/.data -> /mnt/nas-gameserver` and `Smarthome/.data -> /mnt/nas-smarthome` guest contracts with fstab-backed systemd automounts for `Game_Servers/.data -> /mnt/nas-game-servers` and `Smart_Home/.data -> /mnt/nas-smart-home`. Replaced the matching `game-servers` and `smart-home` home shortcuts and removed the former empty local mountpoints and shortcuts. No container, Compose, application-state, backup-policy, or NAS-side data migration was performed.
- **Evidence:** 2026-10-13 read-only temporary NFS preflights and final live traversal both mounted the exact `Game_Servers/.data` and `Smart_Home/.data` sources as NFSv3 `sec=sys`; their automount units were active and systemd reported no failed units. Final Docker inspection found no running bind using either former path.
- **Outstanding:** Available Sources replacement remains manual by Jared. The retired NAS drive contents/retention were not inspected or removed.

## 2026-10-13 — Rename Library local identity and roots to Libraries

- **Files changed:** `00-Rotom-Change-Log.md`, `01-Rotom-Server-Inventory.md`, `02-Docker-Services.md`, `04-NAS-and-Storage.md`, `05-Backup-and-Restore.md`, `07-Users-and-Permissions.md`, `08-Rotom-Directory-Tree.txt`.
- **Status:** **Implemented / Verified.**
- **Changes:** Renamed the local Linux account and group `library` to `libraries`, retaining UID:GID `127:5000`, and moved its home to `/home/libraries`. Renamed the active local Compose, mutable-state, and protected-input roots to `/srv/rotom/{stacks,appdata,secrets}/libraries`; updated the affected Compose binds and recreated Jellyfin, Radarr, Sonarr, RomM, qBittorrentVPN, and Prowlarr. The NAS mount `/mnt/nas-libraries` and its internal `library/` data directory were intentionally unchanged. A transient singular appdata tree created during the first recreation was moved to `/srv/rotom/backup-staging/libraries-rename-transient-20261013` for reversible review rather than deleted.
- **Evidence:** 2026-10-13 final inspection confirmed `libraries:x:127:5000::/home/libraries:/usr/bin/zsh`, the former account/group and all four singular local roots absent, active Compose paths free of singular local-root references, and all eight affected containers running with plural appdata mounts. Jellyfin/Radarr/Sonarr/Prowlarr returned `302`; qBittorrent returned `200` with `wg0` at `10.2.0.2/32`; RomM and its database were running (database healthy); and systemd had no failed units.
- **Outstanding:** Available Sources replacement remains manual by Jared. Review and remove the retained transient staging tree only with separate authorization after confirming it is no longer needed.

## 2026-10-13 — Finalize Homepage Uptime Kuma retirement presentation

- **Files changed:** `00-Rotom-Change-Log.md`, `01-Rotom-Server-Inventory.md`, `02-Docker-Services.md`, `03-Network-and-Domains.md`, `06-Maintenance-and-Automation.md`, `08-Rotom-Directory-Tree.txt`.
- **Status:** **Implemented / Verified.**
- **Changes:** Removed the stale Uptime Kuma card and its `siteMonitor` from Homepage's Platform section, completing the presentation cleanup for the already-retired service. Renamed the Homepage service section and matching layout key from **Library** to **Libraries**. Timestamped rollback copies of the affected live YAML files were retained.
- **Evidence:** 2026-10-13 live YAML/API inspection found no Uptime Kuma card or `uptime.rotom.casa` monitor after the change and showed the **Libraries** key in both services and layout YAML. Homepage Compose validation passed; the container was `running healthy`; local-host and public HTTPS checks returned `200`.
- **Outstanding:** Available Sources replacement remains manual by Jared.

## 2026-10-13 — Retire local Media mountpoint remnant

- **Files changed:** `00-Rotom-Change-Log.md`, `01-Rotom-Server-Inventory.md`, `02-Docker-Services.md`, `04-NAS-and-Storage.md`, `05-Backup-and-Restore.md`, `06-Maintenance-and-Automation.md`, `08-Rotom-Directory-Tree.txt`.
- **Status:** **Implemented / Verified.**
- **Changes:** Removed the retired guest-local `/mnt/nas-media` directory after confirming that its fstab/systemd contract and active Compose references were already absent. The empty local `library/games` descendants were removed with guarded `rmdir`; the active Library contract remains `/mnt/nas-libraries`. Historical Media path records remain dated evidence and are not instructions to recreate the mount.
- **Evidence:** 2026-10-13 final inspection found `/mnt/nas-media` absent, no active fstab or systemd match, and `/mnt/nas-libraries` mounted from NAS `Libraries/.data`. Pre-removal inspection found only empty local directories and no active configuration reference.
- **Outstanding:** NAS-side Media export/data was not inspected or changed. Available Sources replacement remains manual by Jared.

## 2026-10-13 — Align Hosted Websites and Game Servers local domains

- **Files changed:** `00-Rotom-Change-Log.md`, `01-Rotom-Server-Inventory.md`, `02-Docker-Services.md`, `04-NAS-and-Storage.md`, `05-Backup-and-Restore.md`, `06-Maintenance-and-Automation.md`, `07-Users-and-Permissions.md`, `08-Rotom-Directory-Tree.txt`.
- **Status:** **Implemented / Verified.**
- **Changes:** Recorded the completed local rename from `web` to `hosted-websites` (`902:5004`) and from `gameserver` to `game-servers` (`995:5001`). Active website and Palworld Compose/state paths now use the matching hyphenated domains. Recorded retirement of Rotom's guest-only Web NFS fstab/automount/mountpoint and stale home symlink; NAS-side Web export/data was not changed. Preserved historical names, paths, and prior IDs as dated evidence rather than rewriting them as current state.
- **Evidence:** 2026-10-13 live identity, ownership, path, Compose-label/bind, and mount checks. Aloha was recreated from `/srv/rotom/{stacks,appdata}/hosted-websites` and its public HTTPS probe returned `200`. Palworld Jared and Fran were recreated without starting; persistent local file counts remained 301 and 212. `/mnt/nas-gameserver` and its retained home symlink remain; `/mnt/nas-web` is absent.
- **Outstanding:** Available Sources replacement remains manual by Jared. NAS-side Web export/data was intentionally not inspected; verify it separately before any NAS cleanup or recovery action.

## 2026-10-13 — Retire Documents local remnants

- **Files changed:** `00-Rotom-Change-Log.md`, `01-Rotom-Server-Inventory.md`, `05-Backup-and-Restore.md`, `07-Users-and-Permissions.md`, `08-Rotom-Directory-Tree.txt`.
- **Status:** **Implemented / Verified.**
- **Changes:** Removed the unused retired Documents local state roots `/srv/rotom/appdata/documents` and `/srv/rotom/secrets/documents`. No Documents account/group, home, local mount, Compose stack, container, or active Compose reference remains. Historical Paperless/Documents deployment and recovery records are retained, but neither local Documents appdata nor local Documents secrets are available for recovery.
- **Evidence:** 2026-10-13 preflight found each exact target was an empty 4 KiB directory, with no active Compose/container reference and no `documents` account/group. Post-removal checks found both paths absent; the active container set remained running.
- **Outstanding:** NAS Documents data/export and historical Restic evidence were not inspected or changed. Available Sources replacement remains manual by Jared.

## 2026-10-13 — Move Rotom legacy documentation checkout to Platform documentation

- **Files changed:** `00-Rotom-Change-Log.md`, `01-Rotom-Server-Inventory.md`, `06-Maintenance-and-Automation.md`, `07-Users-and-Permissions.md`, `08-Rotom-Directory-Tree.txt`.
- **Status:** **Implemented / Verified.**
- **Changes:** Recorded the current Rotom legacy documentation checkout and resolver fallback at `/home/platform/documentation/rotom-runbook`; updated current-state AI assistant, publisher, permissions, and directory-tree references. Dated `/home/infra/documentation` references remain historical evidence.
- **Evidence:** 2026-10-13 live `retired-helper path` and `/home/jared/.config/retired-helper/repository` both resolved the Platform path; `/home/infra` was absent; `stat` verified `/home/platform` `nobody:nogroup` mode `0750` and its documentation/repository directories `jared:jared` mode `0755`. A scoped live configuration search found no active old-path reference.
- **Outstanding:** Available Sources replacement remains manual by Jared.

## 2026-10-12 — Retire Customapps from Rotom

- **Files changed:** `00-Rotom-Change-Log.md`, `01-Rotom-Server-Inventory.md`, `02-Docker-Services.md`, `03-Network-and-Domains.md`, `04-NAS-and-Storage.md`, `05-Backup-and-Restore.md`, `06-Maintenance-and-Automation.md`, `07-Users-and-Permissions.md`, `08-Rotom-Directory-Tree.txt`.
- **Status:** **Implemented / Verified.**
- **Changes:** Retired the unused `customapps` (`904:5008`) Linux account/group; its absent configured `/home/apps` path and actual default-only `/home/customapps` tree; the `/mnt/nas-customapps` fstab/systemd automount contract and local mountpoint; and the empty `/srv/rotom/{stacks,appdata,secrets}/customapps` directories. The only stack file was the future-domain contract. No running process, active system/cron/stack reference, workload, Compose definition, or failed unit remained.
- **Evidence:** Root mounted `Customapps/.data` read/write and found it empty before retirement; its generated mount had zero tasks. The targeted fstab removal passed `findmnt --verify` with zero parse errors (two pre-existing unrelated `/media/cdrom0` warnings), generated units and local mountpoint were absent, and final checks found no account/group, home, local Customapps directory, active configuration reference, or failed unit.
- **Outstanding:** The UniFi NAS-side `Customapps` export/drive was not deleted or independently rechecked after the guest retirement because Rotom has no authorized NAS-management path. It was empty when mounted; remove it separately through the UniFi management plane if intended.

## 2026-10-12 — Grant Jared read access to local home trees

- **Files changed:** `00-Rotom-Change-Log.md`, `01-Rotom-Server-Inventory.md`, `07-Users-and-Permissions.md`.
- **Status:** **Implemented / Verified.**
- **Changes:** Added the named `jared` POSIX ACL with read/traverse access recursively to local service-home content and added the matching default named-user ACL to `/home` and local service directories for ordinary future descendants. Jared's own home is already readable through ownership, so its redundant named ACL was removed to preserve SSH-required private-key protections. The change does not apply to targets of `nas-*` shortcut symlinks: those are independent NFS permission boundaries that do not support the requested local POSIX ACL operation.
- **Evidence:** Live root inspection confirmed the access/default ACL on `/home` and representative service and `desktopcmd` directories; Jared-context local-tree checks found no unreadable regular files or inaccessible directories, and all service-home roots remained non-writable to Jared. The GitHub private key initially appeared group-readable through the ACL mask, then recovered to its required owner-only `0600` mode after removal of the redundant ACL from Jared's owner tree. Ownership and base owner/group ACL entries were retained; the required ACL mask is reflected as `r-x` in the conventional group-class mode display.
- **Outstanding:** Default ACL inheritance applies to ordinary future local content; a creating application can later restrict or replace it. NAS shortcut targets remain governed by their existing NAS permissions. This corrects the 2026-10-10 current-policy wording that said ACL application did not change displayed mode bits: POSIX ACL masks necessarily determine that display, without granting the base group new access.

## 2026-10-10 — Complete Available Sources documentation audit

- **Files changed:** `00-Rotom-Change-Log.md`, `01-Rotom-Server-Inventory.md`, `02-Docker-Services.md`, `03-Network-and-Domains.md`, `04-NAS-and-Storage.md`, `06-Maintenance-and-Automation.md`, `07-Users-and-Permissions.md`, `08-Rotom-Directory-Tree.txt`.
- **Status:** **Documentation only.** No live Rotom, PVE, Docker, NAS, network, backup, account, proxy, or external-service state was changed.
- **Changes:** Reviewed every current Available Sources member (`00`–`08`) a second time against the latest recorded evidence. Reconciled the current Docker inventory to the 2026-10-10 24-running-container record, aligned the directory-tree recovery-helper scope with the documented Downloader/Media/Documents/Filesync contract, removed orphaned headings, and clarified dated historical versus current state without rewriting historical evidence. `05-Backup-and-Restore.md` was reviewed and left unchanged because it remains the canonical supported backup/recovery record.
- **Evidence:** Complete cross-document legacy documentation review; no new live inspection was performed during this documentation-only audit.
- **Outstanding:** Existing Needs Verification items remain, including the next timer-triggered guest Restic run after repair, NAS snapshot recovery for Documents/Filesync before payload becomes authoritative, NAS metadata persistence, recovery rehearsals, alert/WOL delivery, certificate renewal, and exposure-policy review.

## 2026-10-10 — Extend NAS-backed Docker recovery to Documents and Filesync

- **Files changed:** `00-Rotom-Change-Log.md`, `01-Rotom-Server-Inventory.md`, `02-Docker-Services.md`, `06-Maintenance-and-Automation.md`.
- **Status:** **Implemented / Verified.**
- **Changes:** Extended the enabled root-owned `/usr/local/sbin/rotom-nas-docker-recovery` helper without changing any Compose restart policy. It now mounts and validates the Documents and Filesync NFS boundaries in addition to its retained Downloader/Media checks, then can recover `paperless`, `romm`, and `syncthing` alongside the existing covered consumers. The helper still leaves running containers untouched and starts a stopped container only when its policy is `unless-stopped` or `always` and Docker recorded a NAS/mount startup-failure signature.
- **Evidence:** A 2026-10-10 live run mounted `/mnt/nas-documents`, `/mnt/nas-media`, and `/mnt/nas-filesync`, recovered the three previously stopped containers, and completed successfully. Paperless and Syncthing reported healthy; local Paperless, RomM, and Syncthing endpoints returned `302`, `200`, and `200` respectively. Fresh `docker ps -a` showed 24 container objects, all running; `systemctl --failed` was empty.
- **Outstanding:** Normal future-boot observation remains useful, but the helper's live recovery path is verified.

## 2026-10-10 — Grant Jared read access to the Rotom v2 namespace

- **Files changed:** `00-Rotom-Change-Log.md`, `01-Rotom-Server-Inventory.md`, `07-Users-and-Permissions.md`.
- **Status:** **Implemented / Verified.**
- **Changes:** Added a named `jared` POSIX ACL with read/traverse access recursively to the existing `/srv/rotom` tree, including application state, protected inputs, and backup staging. Added the matching default named-user ACL to every existing directory so new descendants inherit the access policy. Ownership, group ownership, and mode bits were not changed.
- **Evidence:** Live root ACL inspection confirmed `user:jared:r-x` plus a matching default ACL on representative top-level and protected/service-owned directories. A Jared-context traversal check found no unreadable regular file or inaccessible directory in `/srv/rotom`; protected top-level `secrets/` and `backup-staging/` remained non-writable to Jared. One pre-existing descendant is owned by Jared and therefore remains writable through its owner permissions; it was not changed.
- **Outstanding:** Default ACL inheritance provides the policy for ordinary new content; a creating application can later restrict or replace an ACL/mode, which must be evaluated if Jared loses access to such content.

## 2026-10-05 — Verify PVE VM backup cadence and retain the 100 GiB VM disk baseline

- **Files changed:** `00-Rotom-Change-Log.md`, `01-Rotom-Server-Inventory.md`, `04-NAS-and-Storage.md`, `05-Backup-and-Restore.md`, `06-Maintenance-and-Automation.md`, `08-Rotom-Directory-Tree.txt`.
- **Status:** **Implemented / Verified.**
- **Changes:** A manual whole-VM VZDump completed before a temporary capacity assessment. VMID `100`'s thin VirtIO SCSI disk was briefly enlarged from `100 GiB` to `150 GiB`, but no guest partition or filesystem was changed. After the backup completed, the VM was cleanly stopped, its thin LV and Proxmox `scsi0` configuration were restored to `100 GiB`, and it booted successfully. The recorded current configuration therefore remains the original `100 GiB` disk. The PVE storage audit also records the current Samsung NVMe/LVM layout and distinguishes host-root free space, thin-pool free space, and unassigned VG capacity.
- **Evidence:** PVE reported `nvme0n1` at `232.9 GiB`; LVM root `67.75 GiB` with about `57 GiB` filesystem availability, swap `8 GiB`, thin pool `136.46 GiB` at `69.06%` allocated with about `42.2 GiB` free, and VG `VFree` `16 GiB`. Post-rollback `lvs` reported `vm-100-disk-1` at `100.00 GiB`; `qm config 100` reported `scsi0 ... size=100G`; and VMID `100` was running. The manual VZDump logged successful completion at `2026-10-05 23:00:53 PDT`; the subsequent PVE archive listing showed eight current VMID `100` archives, including six `05:00` scheduler-produced archives from 2026-09-30 through 2026-10-05, a separately listed 2026-09-29 archive, and manual `vzdump-qemu-100-2026_10_05-22_47_06.vma.zst`. `qm agent 100 ping` returned successfully.
- **Outstanding:** The 2026-10-05 archive listing proves archive availability and successful VZDump completion, but no new zstd or full VMA verification was supplied for those current archives. The earlier 2026-09-28 fully verified archive is historical evidence only and was absent from the current listing. Do not allocate the entire nominal thin-pool headroom without a separate capacity plan and margin.

## 2026-10-05 — Retire unused JDownloader service

- **Files changed:** `00-Rotom-Change-Log.md`, `01-Rotom-Server-Inventory.md`, `02-Docker-Services.md`, `05-Backup-and-Restore.md`, `06-Maintenance-and-Automation.md`, `07-Users-and-Permissions.md`, `08-Rotom-Directory-Tree.txt`.
- **Status:** **Implemented / Verified.**
- **Changes:** Retired the unused private JDownloader Compose module. Removed only its container, project network, image, Compose definition, 296 KiB VM-local configuration, and two dedicated protected MyJDownloader input files. The shared Media RomM inbox, its contents, and the independent Igir, qBittorrent importer, and browser-upload paths remain intact.
- **Evidence:** Pre-removal inspection verified that JDownloader had no host-published ports, no dependent containers, and only its dedicated local configuration/secret directories plus the shared `/mnt/nas-media/downloads/romm-inbox` bind. `docker compose down` removed `jdownloader` and `jdownloader_default`; the three dedicated paths are absent. After confirming no remaining container used it, the pinned JDownloader image was untagged and deleted. The shared inbox remains present at 7.5 GiB; RomM and qBittorrentVPN remain running, while `romm-igir.timer`, `romm-qbt-importer.timer`, and `romm-upload-bridge.service` remain active.
- **Outstanding:** None. Historical JDownloader records remain preserved as historical evidence.

## 2026-10-05 — Repair guest Restic legacy proxy SQLite staging source

- **Files changed:** `00-Rotom-Change-Log.md`, `01-Rotom-Server-Inventory.md`, `05-Backup-and-Restore.md`, `06-Maintenance-and-Automation.md`.
- **Status:** **Implemented / Verified.**
- **Changes:** Corrected the root-only guest Restic worker's legacy proxy SQLite source from an obsolete location to the active v2 database location.
- **Evidence:** Scheduled runs on 2026-10-02 through 2026-10-05 failed only at the stale-path preflight. The corrected worker passed `bash -n`; a manual service run created snapshot `8efea294` at 2026-10-05 21:45 PDT, completed normal `7 daily / 4 weekly / 12 monthly` retention/prune, and exited `0`. The prior failed-unit state was cleared; weekly maintenance remains enabled for its next scheduled run.
- **Outstanding:** Observe the next unattended guest Restic run after this repair. Existing PVE, NAS, router, WOL, and recovery-rehearsal gaps remain unchanged.

## 2026-10-01 — Restore Homepage Uptime Kuma monitor resolution

- **Files changed:** `00-Rotom-Change-Log.md`, `02-Docker-Services.md`, `06-Maintenance-and-Automation.md`.
- **Status:** **Implemented / Verified.**
- **Changes:** Homepage's Uptime Kuma `siteMonitor` was red because the Homepage container intermittently failed to resolve `uptime.rotom.casa` (`EAI_AGAIN`). Added the targeted `uptime.rotom.casa:192.168.1.69` `extra_hosts` mapping to `/srv/rotom/stacks/infra/homepage/compose.yaml` and recreated only Homepage. Uptime Kuma, retired reverse proxy, public DNS, certificates, and the Uptime Kuma monitor configuration were unchanged.
- **Evidence:** The active Compose definition validated. The rebuilt Homepage was healthy, carried the exact mapping, resolved the hostname internally, and reached the Uptime Kuma TLS route, which returned its expected redirect followed by the dashboard response. Homepage's canonical local request returned HTTP `200`, and no new matching DNS error appeared in post-rebuild logs.
- **Outstanding:** The separate Jared Wines card remains intentionally unavailable because its website is intentionally undeployed.

## 2026-10-01 — Record boot-time Game NAS recovery limitation

- **Files changed:** `00-Rotom-Change-Log.md`, `01-Rotom-Server-Inventory.md`, `02-Docker-Services.md`, `04-NAS-and-Storage.md`, `06-Maintenance-and-Automation.md`, `08-Rotom-Directory-Tree.txt`.
- **Status:** **Verified / Documentation only.**
- **Changes:** Recorded the 2026-10-01 boot incident in which the initial Game and Filesync NFS mount attempts failed while the NAS network route was unavailable. Clarified that `/mnt/nas-game/.rotom-qbt-media-ready` is a qBittorrentVPN sentinel, not a torrent-payload location; the qBittorrent guard checks both Media and Game every 15 seconds, but does not restart containers. Corrected the recovery-helper scope: it covers Downloader and Media only. RomM and JDownloader have required Game bind mounts but no Game-specific sentinel, guard, or automatic restart/recovery path.
- **Evidence:** Root live inspection recorded `mount.nfs: Network is unreachable` for Game and Filesync during the 12:57 PDT boot; Docker then recorded mount-start errors for JDownloader, RomM, qBittorrentVPN, Radarr, Sonarr, and Jellyfin. After the NAS returned, the Game and Filesync NFS mounts, required Game/Media paths and markers, all six affected containers, the qBittorrent guard, and zero failed systemd units were verified. Active torrent payload remained `/mnt/nas-media/torrents`; no legacy service-home Docker-tree deletion caused the incident.
- **Outstanding:** The existing helper/guard design was documented, not changed. A future implementation decision is required before adding automatic Game recovery for RomM or JDownloader.

## 2026-10-01 — Organize repository-support files

- **Files changed:** `00-Rotom-Change-Log.md`, `01-Rotom-Server-Inventory.md`, `06-Maintenance-and-Automation.md`, `08-Rotom-Directory-Tree.txt`, `AGENTS.md`, `README.md`, `CONTRIBUTING.md` → `support/CONTRIBUTING.md`, `tooling/retired-helper` → `support/tooling/retired-helper`.
- **Status:** **Documentation only.**
- **Changes:** Kept the nine-file Core Numbered Reference Set, root `AGENTS.md`, root `README.md`, and `.gitignore` at the repository root. Moved repository-only contribution guidance and the canonical helper source into `support/`; root documentation and current-state references now use the new paths. `support/` is repository support material, not an legacy documentation membership boundary or an Available Sources destination.
- **Evidence:** Explicit user decision on 2026-10-01; repository path/reference review before the move.
- **Outstanding:** None. The identical `/usr/local/bin/retired-helper` installations on Mac and Rotom were unchanged; this task only moved their tracked canonical source path inside the repository.

## 2026-10-01 — Record JDownloader and current Docker inventory

- **Files changed:** `00-Rotom-Change-Log.md`, `01-Rotom-Server-Inventory.md`, `02-Docker-Services.md`, `06-Maintenance-and-Automation.md`, `08-Rotom-Directory-Tree.txt`.
- **Status:** **Verified / Documentation only.**
- **Changes:** Recorded the supplied root `docker ps -a` inventory: 25 container objects, 24 running, and Syncthing exited normally. Added the newly observed running `jdownloader` container; its bare TCP `3129` port is container-only in the supplied output. The two Palworld containers were running and healthy. Gamarr remains retired and absent.
- **Evidence:** User-supplied `sudo docker ps -a` output from 2026-10-01. It enumerated each current container/status and did not expose secret values.
- **Outstanding:** JDownloader's authoritative Compose path, persistent binds, service identity, network attachments, restart policy, and recovery/backup contract were not inspected; do not infer them from `docker ps -a` alone.

## 2026-10-01 — Add legacy documentation repository README and contribution guide

- **Files changed:** `README.md`, `CONTRIBUTING.md`, `00-Rotom-Change-Log.md`, `01-Rotom-Server-Inventory.md`.
- **Status:** **Documentation only / Verified.**
- **Changes:** Added repository-support `README.md` as the GitHub landing page and navigation index, plus `CONTRIBUTING.md` as the concise repository-facing change guide. Both direct readers to this document as the sole canonical legacy documentation maintenance contract. They document the current nine-file Core Numbered Reference Set and safety expectations, but neither file is part of the Core Numbered Reference Set or changes Available Sources membership.
- **Evidence:** Explicit user decision on 2026-10-01; the new files were created in the verified current legacy documentation Git checkout after reconciling its then-current GitHub `main` history.
- **Outstanding:** None.

## 2026-09-30 — Remove obsolete qBittorrent NAS readiness markers

- **Files changed:** `00-Rotom-Change-Log.md`, `08-Rotom-Directory-Tree.txt`.
- **Status:** **Implemented / Verified.**
- **Changes:** Removed the empty, unreferenced legacy directories `/mnt/nas-media/.rotom-qbt-nas-ready` and `/mnt/nas-game/.rotom-qbt-nas-ready` using non-recursive directory removal. The active Media qBittorrent safety marker `/mnt/nas-media/.rotom-qbt-media-ready` remains unchanged.
- **Evidence:** Live reference scans found neither removed path in `/etc`, `/usr/local`, or `/srv/rotom`; qBittorrentVPN mounts only the active Media marker at `/run/rotom-nas-media`. Both removed directories were verified empty, then absent after removal. The enabled active media-guard timer checks the retained Media marker and underlying NFS filesystem.
- **Outstanding:** None.

## 2026-09-30 — Retire unused Game Downloads bindfs view

- **Files changed:** `00-Rotom-Change-Log.md`, `01-Rotom-Server-Inventory.md`, `02-Docker-Services.md`, `03-Network-and-Domains.md`, `06-Maintenance-and-Automation.md`, `07-Users-and-Permissions.md`, `08-Rotom-Directory-Tree.txt`.
- **Status:** **Implemented / Verified.**
- **Changes:** Retired the unused read-only `/mnt/nas-downloads-game-ro` bindfs view, its enabled `rotom-downloads-game-ro.service`, and the view-specific branch of `rotom-nas-docker-recovery`. The helper retains its separate `/mnt/nas-game` NFS readiness check. No NAS data, Game NFS mount, Palworld path, or container bind was changed.
- **Evidence:** Live Docker inspection found no container mounted the view. The retired service was stopped/disabled and removed, its empty local mountpoint was removed after unmount confirmation, and the revised recovery helper passed syntax and healthy-state validation with success status. No active unit, helper reference, or local path remains.
- **Outstanding:** None.

## 2026-09-30 — Restore Jared Wines Homepage card

- **Files changed:** `00-Rotom-Change-Log.md`, `01-Rotom-Server-Inventory.md`, `02-Docker-Services.md`.
- **Status:** **Implemented / Verified.**
- **Changes:** Restored the existing **Jared Wines** card in Homepage's **Hosted Websites** section with its established `https://jaredwines.com` link and `siteMonitor`. The card is presentation/monitoring configuration only; the retained Jared Wines Compose module was not started and no legacy proxy, DNS, TLS, container, or content change was made.
- **Evidence:** Homepage became healthy and returned local HTTP `200` after the targeted card restore. The public Jared Wines request returned HTTP `502`, matching the intended unstarted/no-container state.
- **Outstanding:** The card will report the target unavailable until Jared Wines is deliberately deployed; this task did not change that deployment decision.

## 2026-09-30 — PVE web UI legacy proxy route and Homepage card

- **Files changed:** `00-Rotom-Change-Log.md`, `01-Rotom-Server-Inventory.md`, `02-Docker-Services.md`, `03-Network-and-Domains.md`, `06-Maintenance-and-Automation.md`, `08-Rotom-Directory-Tree.txt`.
- **Status:** **Implemented / Verified.**
- **Changes:** PVE's `pvedaemon` and `pveproxy` were started and enabled, and legacy proxy host `pve.rotom.casa` provides the PVE web UI through HTTPS to `192.168.1.68:8006`, with its existing certificate, forced TLS, WebSocket upgrade, and an enabled access list. Homepage now includes an unmonitored **PVE** link under **Rotom Management**. No DNS, certificate, firewall, WAN, or storage configuration was changed.
- **Evidence:** Supplied PVE output confirmed both services active and enabled, with the local PVE API responding. The live legacy proxy record was enabled with HTTPS upstream `192.168.1.68:8006`, certificate ID `24`, access-list ID `1`, forced TLS, and WebSocket upgrade. Local-SNI `https://pve.rotom.casa` returned the Proxmox Virtual Environment page; direct PVE HTTPS also returned HTTP `200`. Homepage was healthy and its local canonical request returned HTTP `200` after the card change.
- **Outstanding:** Interactive PVE authentication and VM-console WebSocket use were not exercised because no administrator credentials were used by this task.

## 2026-09-29 — Confirm NAS Auth drive retirement

- **Files changed:** `00-Rotom-Change-Log.md`, `04-NAS-and-Storage.md`, `08-Rotom-Directory-Tree.txt`.
- **Status:** **Verified.**
- **Changes:** Recorded Jared's confirmation that the NAS `Auth` drive was deleted, completing the Auth account and guest-boundary retirement recorded below.
- **Evidence:** Jared explicitly confirmed the deletion. Rotom had already verified that no `auth` account, `/home/auth`, `/mnt/nas-auth`, Auth fstab/automount contract, or `Auth/.data` NFS export remained.
- **Outstanding:** None. Retained `Customapps` remains unchanged and must not be deleted.

## 2026-09-29 — Retire unused Auth account and guest boundary

- **Files changed:** `00-Rotom-Change-Log.md`, `01-Rotom-Server-Inventory.md`, `02-Docker-Services.md`, `04-NAS-and-Storage.md`, `05-Backup-and-Restore.md`, `06-Maintenance-and-Automation.md`, `07-Users-and-Permissions.md`, `08-Rotom-Directory-Tree.txt`.
- **Status:** **Implemented / Verified** for Rotom and the NFS export; NAS UI deletion was then unverified.
- **Changes:** Retired the unused `auth` Linux account/group (`905:5009`), its default-only `/home/auth` tree and `nas-auth` shortcut, plus the `Auth/.data -> /mnt/nas-auth` fstab/automount contract and local mountpoint. The separate `Customapps` identity and reserved mount remain unchanged.
- **Evidence:** No auth-owned process, deployed workload, Docker mount, or operational configuration reference was found. The Auth export was unavailable; `showmount` lists `Customapps/.data` but no `Auth/.data`. After targeted removal, the account/group/home/mountpoint and fstab entry were absent, Jellyfin remained up, and `systemctl --failed` reported zero failed units.
- **Outstanding:** NAS-side deletion confirmation was pending at the time; it is recorded in the newer entry above. `Customapps` remains retained and must not be deleted.

## 2026-09-29 — Retire stale Apps mount; retain Customapps boundary

- **Files changed:** `00-Rotom-Change-Log.md`, `01-Rotom-Server-Inventory.md`, `02-Docker-Services.md`, `04-NAS-and-Storage.md`, `05-Backup-and-Restore.md`, `07-Users-and-Permissions.md`, `08-Rotom-Directory-Tree.txt`.
- **Status:** **Implemented / Verified.**
- **Changes:** Corrected current terminology to `customapps` (`904:5008`) while preserving its compatibility home `/home/apps`. Retired only the stale `Apps/.data -> /mnt/nas-apps` Rotom fstab/automount contract, local mountpoint, and `/home/apps/nas-apps` shortcut; replaced the shortcut with `/home/apps/nas-customapps -> /mnt/nas-customapps`. The separate empty `Customapps/.data` boundary remains mounted and reserved.
- **Evidence:** Live `getent` identifies `customapps` with home `/home/apps`; `Customapps/.data` mounted successfully and was empty. The Apps export was unavailable, no workload configuration referenced either Apps or Customapps boundary beyond fstab, and the Apps mount was the sole failed unit. After targeted removal, `Customapps` remained mounted, the new compatibility shortcut was readable as `customapps`, Jellyfin remained up, and `systemctl --failed` reported zero failed units. Jared then confirmed that the NAS `Apps` drive was deleted.
- **Outstanding:** None. `Customapps` remains retained and must not be deleted.

## 2026-09-29 — Adopt AI assistant SSH and PVE execution lanes

- **Files changed:** `00-Rotom-Change-Log.md`, `01-Rotom-Server-Inventory.md`, `06-Maintenance-and-Automation.md`.
- **Status:** **Documentation only / Adopted operational policy.**
- **Changes:** Adopted the operational division of responsibility: AI assistant performs routine Rotom inspection and authorized changes through the `rotom` SSH alias as `jared`, using `sudo` only when needed; Jared manually executes every PVE check and change through `pve` from paste-ready, ticket-specific command blocks supplied by AI assistant. Each PVE block must distinguish preflight, targeted action, and verification, and Jared's output is the PVE evidence source.
- **Evidence:** Jared explicitly selected this execution model. Existing Mac key-only aliases for both `rotom` and `pve` are recorded as verified; this documentation update does not change SSH keys, account privileges, PVE, or Rotom.
- **Outstanding:** A future Rotom task must establish that AI assistant can use the `rotom` alias non-interactively before relying on the agent-operated lane; failure is a reported access blocker, not permission to fall back to PVE or change SSH configuration.

## 2026-09-29 — Retire empty Downloads NAS boundary

- **Files changed:** `00-Rotom-Change-Log.md`, `01-Rotom-Server-Inventory.md`, `04-NAS-and-Storage.md`, `08-Rotom-Directory-Tree.txt`.
- **Status:** **Implemented / Verified.**
- **Changes:** Retired the distinct empty UNAS `Downloads` drive and its unused Rotom `/mnt/nas-downloads` fstab/systemd-automount contract. The local mountpoint was removed after the mount was stopped. This does not affect active `Downloader/.data` at `/mnt/nas-downloaders`, or the retained `Game` rollback library.
- **Evidence:** A final mounted inspection found `Downloads/.data` contained 0 bytes and no entries; the supplied configuration-reference scan found no active workload reference. The exact fstab entry was removed, its generated automount was absent after daemon reload, the local directory was removed, `Downloader/.data` remained mounted, and `systemctl --failed` reported zero failed units. Jared then confirmed deletion of the empty NAS drive.
- **Outstanding:** `Game` remains retained rollback material and was not changed.

## 2026-09-29 — Retire superseded PVE rollback copies

- **Implemented / Verified:** With Jared's explicit authorization, retired inactive PVE rollback copies `/etc/fstab.pre-proxmox-restic-backup.20260927-152218`, `/etc/network/interfaces.pre-wol`, and `/etc/network/interfaces.pre-e1000e-offload-20260927` after confirming the active fstab/network replacements exist, differ as historical copies should, and have no active reference.
- **Verified:** PVE remained `running` with zero failed units; `pve-restic-backup.timer` remained active; `local`, `local-lvm`, and `nas-rotom-vm-backup` storage were active. No active PVE network configuration, backup worker, Restic repository/snapshot, VZDump archive, or recovery staging data was changed.
- **Documentation updated:** `06-Maintenance-and-Automation.md` retains the historical WOL/offload implementation evidence but records that its temporary pre-change copies are no longer retained.

## 2026-09-29 — Retire superseded Rotom backup rollback copies

- **Implemented / Verified:** With Jared's explicit authorization, retired two superseded `retired-helper` helper copies and ten inactive legacy Restic/backup rollback copies: historical `update-to-nas` sudoers, `unas-backup` units/status API, legacy backup helpers, and the pre-Restic-share-cutover fstab copy. Each had a current replacement and no active reference.
- **Verified:** The current legacy documentation helper/check remained healthy before and after the helper-copy removal. The active `rotom-restic-backup.timer` and `rotom-restic-backup-status-api.service` remain active; current fstab, worker, units, and status API files remain present; no failed systemd unit was reported.
- **Scope:** No Restic repository/snapshot, NAS data, current backup staging, credential, policy, timer schedule, or active recovery control was changed.
- **Documentation updated:** `08-Rotom-Directory-Tree.txt` removes the now-retired rollback-copy paths from the current filesystem topology.

## 2026-09-29 — Jared PVE backup-launcher access and journal visibility

- **Files changed:** `00-Rotom-Change-Log.md`, `01-Rotom-Server-Inventory.md`, `05-Backup-and-Restore.md`, `06-Maintenance-and-Automation.md`, `07-Users-and-Permissions.md`.
- **Status:** **Implemented / Verified.**
- **Changes:** The two root-owned PVE manual launchers, `/usr/local/bin/backup-rotom-vm-to-nas` and `/usr/local/bin/backup-restic-to-nas`, now re-execute themselves through `sudo` when invoked by a non-root user. This keeps their existing root-only workers, service ownership, backup scope, mounts, retention, and protected Restic credential boundary unchanged while allowing routine invocation by the PVE administrator `jared` through normal sudo authentication. `jared` was added to the PVE `systemd-journal` group so the account can directly follow system service logs, including `rotom-vm-vzdump-manual.service`.
- **Evidence:** Live read-only inspection on 2026-09-29 confirmed `jared` membership in `sudo` and `systemd-journal`, the group membership entry, and both launcher handoffs. Jared reconnected after the group change and confirmed direct `journalctl -fu rotom-vm-vzdump-manual.service` access.
- **Outstanding:** The manual backup jobs were intentionally not started solely to test access because each can write backup state and apply its existing retention behavior. No dedicated passwordless sudo rule for either PVE launcher was inspected or recorded.

## 2026-09-29 — Adopt Jared's routine PVE administration identity

- **Files changed:** `00-Rotom-Change-Log.md`, `01-Rotom-Server-Inventory.md`, `03-Network-and-Domains.md`, `06-Maintenance-and-Automation.md`, `07-Users-and-Permissions.md`, `08-Rotom-Directory-Tree.txt`.
- **Status:** **Implemented / Verified / Documentation policy.**
- **Changes:** Created PVE Linux account `jared`, added it to `sudo`, created enabled Proxmox identity `jared@pam`, and granted it propagated `Administrator` access at `/`. Moved the existing PVE SSH public key to Jared's PVE account, removed the matching root-authorized key, and changed the canonical Mac `pve` shortcut to use `jared@pve`. Adopted the policy that UniFi Gateway and UNAS routine administration uses UniFi roles; appliance SSH remains supported root-console access only for targeted troubleshooting, with no unsupported local Linux Jared account.
- **Evidence:** Supplied 2026-09-29 terminal output shows `jared` as UID/GID `1000:1000` with `sudo` membership, enabled `jared@pam`, its `/` Administrator ACL, and successful `sudo pveversion` output for PVE Manager `9.2.20` / kernel `7.0.14-19-pve`. Jared confirmed the PVE key is on the new account, the canonical shortcut targets Jared, and the root key was removed. No credential or key material was recorded.
- **Outstanding:** Zsh/Oh My Zsh installation for PVE Jared was requested but its completion was not supplied, so it is not recorded as implemented. No fresh direct configuration audit of the UniFi Gateway or UNAS was performed.

## 2026-09-28 — Verify universal legacy documentation helper and layered AI assistant instructions

- **Files changed:** `00-Rotom-Change-Log.md`, `01-Rotom-Server-Inventory.md`, `06-Maintenance-and-Automation.md`, `08-Rotom-Directory-Tree.txt`.
- **Status:** **Implemented / Verified / Documentation only.** The legacy documentation/Git/AI assistant integration is now in its final supported form; this entry documents the completed architecture and supersedes the current-state verification gaps recorded earlier on 2026-09-28 without rewriting those historical entries.
- **Changes:** The canonical `retired-helper` source is versioned as repository support tooling at `tooling/retired-helper` and the same script is installed at `/usr/local/bin/retired-helper` on both the Mac and Rotom. `retired-helper` now resolves the expected legacy documentation repository from the current working tree when possible and otherwise falls back to the per-user path file `~/.config/retired-helper/repository`; `retired-helper path` exposes the resolved checkout. The supported command set is `path`, `status`, `check`, `pull`, `diff`, `log [N]`, `commit "message"`, `push`, and `help`. The repository-root `AGENTS.md` is shared Git/AI assistant support metadata and carries common legacy documentation instructions; it is not an legacy documentation member unless intentionally added to Available Sources. The Mac global `~/.former-ai/AGENTS.md` is reduced to the command-line editor preference, while Rotom `/home/jared/.former-ai/AGENTS.md` contains Rotom machine/live-state safety rules and points AI assistant to `retired-helper path`, the repository `AGENTS.md`, and this document for canonical maintenance policy. Shared workflow instructions use `retired-helper path` rather than depending on a hard-coded checkout path; the verified physical checkout paths remain inventory facts.
- **Evidence:** Mac commit `152fd74` added repository `AGENTS.md` and `tooling/retired-helper`, was pushed successfully, and subsequent `retired-helper check` reported a clean `main` matching `origin/main`. The Mac installed helper and repository copy both hashed `42866ab6dbb5c47f996289d751cb26767dc79c756638cbeb9851c9e45fbdbe7b`. Rotom fast-forwarded to the same commit, installed the repository helper, passed `bash -n`, `retired-helper path`, `retired-helper status`, and `retired-helper check`, resolved the checkout successfully from `/srv` through the fallback config, and produced the same SHA-256 for `/usr/local/bin/retired-helper` and `tooling/retired-helper`. Fresh read-only AI assistant sessions on both Mac and Rotom correctly discovered the intended instruction hierarchy and canonical legacy documentation maintenance authority. Jared also confirmed the Mac global `AGENTS.md` cleanup.
- **Outstanding:** None for the helper/instruction architecture. Available Sources replacement and publication of this documentation update remain the normal manual completion steps for a ChatGPT-on-Mac `Update the legacy documentation` task.

## 2026-09-28 — Move Rotom legacy documentation checkout and refine ChatGPT handoff

- **Files changed:** `00-Rotom-Change-Log.md`, `01-Rotom-Server-Inventory.md`, `06-Maintenance-and-Automation.md`, `08-Rotom-Directory-Tree.txt`.
- **Status:** **Implemented / Documentation only.** Jared reports that the Rotom legacy documentation checkout moved from `/home/infra/documentation/retired-helper` to `/home/infra/documentation/rotom-runbook`. The legacy documentation also adopts an explicit ChatGPT-on-Mac handoff that ends with Jared publishing the delivered files from the Mac checkout.
- **Changes:** Current Rotom AI assistant/legacy documentation workflow references now use `/home/infra/documentation/rotom-runbook`. Historical entries that recorded `/home/infra/documentation/retired-helper` remain dated evidence rather than being silently rewritten. For ChatGPT on Mac, `Update the legacy documentation` still produces the materially changed replacement files plus the complete legacy documentation ZIP and performs no Git action itself; ChatGPT must now tell Jared to copy the changed files into `/Users/jared/Documents/ChatGPT/rotom-runbook`, manually replace the matching Available Sources files, then run `retired-helper commit "<relevant concise commit message>"`, `retired-helper check`, and `retired-helper push` on the Mac and verify success. AI assistant on Mac continues to work directly in `/Users/jared/Documents/ChatGPT/rotom-runbook` and AI assistant on Rotom now works directly in `/home/infra/documentation/rotom-runbook`.
- **Evidence:** User-reported checkout-path change and workflow decision in the current chat; no terminal output was supplied for the renamed Rotom checkout or helper after the move.
- **Outstanding:** Reverify the Rotom checkout, `/home/jared/.former-ai/AGENTS.md`, and any path-dependent Rotom `/usr/local/bin/retired-helper` helper against `/home/infra/documentation/rotom-runbook` before treating the renamed Rotom path/helper integration as freshly verified. Mac helper revalidation against `/Users/jared/Documents/ChatGPT/rotom-runbook` remains outstanding as already recorded.

## 2026-09-28 — Move Mac legacy documentation checkout to canonical repository directory

- **Files changed:** `00-Rotom-Change-Log.md`, `01-Rotom-Server-Inventory.md`, `06-Maintenance-and-Automation.md`, `08-Rotom-Directory-Tree.txt`.
- **Status:** **Implemented / Documentation only.** Jared reports that the Mac legacy documentation checkout moved from `/Users/jared/Documents/ChatGPT/Rotom-Home-Server` to `/Users/jared/Documents/ChatGPT/rotom-runbook`; this legacy documentation task records that new current path and makes no live Mac, Rotom, GitHub, or Available Sources change.
- **Changes:** Current Mac AI assistant/legacy documentation workflow references now use `/Users/jared/Documents/ChatGPT/rotom-runbook`. Historical entries and verification evidence that recorded the former `/Users/jared/Documents/ChatGPT/Rotom-Home-Server` checkout are preserved as dated history rather than silently rewritten. The AI assistant-on-Rotom checkout remains `/home/infra/documentation/retired-helper`, and the ChatGPT-versus-AI assistant execution policy is otherwise unchanged.
- **Evidence:** User-reported Mac path change in the current chat. No terminal output was supplied in this task to re-run `retired-helper check` against the renamed checkout.
- **Outstanding:** Reverify the Mac `/usr/local/bin/retired-helper` helper against `/Users/jared/Documents/ChatGPT/rotom-runbook` if its repository path is hard-coded or otherwise path-dependent; update the helper if needed before relying on Mac AI assistant commit/push from the new checkout.

## 2026-09-28 — Adopt environment-specific legacy documentation execution workflow

- **Files changed:** `00-Rotom-Change-Log.md`, `01-Rotom-Server-Inventory.md`, `06-Maintenance-and-Automation.md`, `08-Rotom-Directory-Tree.txt`.
- **Status:** **Documentation only.** The legacy documentation maintenance contract now distinguishes ChatGPT delivery from AI assistant direct-checkout execution; no live Rotom, Mac, GitHub, or Available Sources change is claimed by this documentation task.
- **Changes:** `Update the legacy documentation` now has three explicit execution modes. ChatGPT on Mac produces changed replacement files plus the complete legacy documentation ZIP for Jared to replace manually and does not commit/push. AI assistant on Mac updates `/Users/jared/Documents/ChatGPT/Rotom-Home-Server` directly; AI assistant on Rotom updates `/home/infra/documentation/retired-helper` directly. Both AI assistant modes finish the final legacy documentation state with `retired-helper commit` using a relevant concise message, `retired-helper check`, then `retired-helper push`, and verify success. Available Sources replacement remains manual in every mode. A revised Rotom `/home/jared/.former-ai/AGENTS.md` replacement was prepared separately to implement the Rotom-side rule while keeping document 00 canonical.
- **Evidence:** Jared explicitly selected the three-environment workflow in the current chat and supplied the current Rotom `AGENTS.md`; the Mac and Rotom checkout paths are already recorded in the legacy documentation. No helper execution, Git commit/push, agent installation, or Available Sources replacement was performed or verified by this documentation update.
- **Outstanding:** Install/replace the Rotom `AGENTS.md` and verify a fresh AI assistant session follows it. Rotom `/usr/local/bin/retired-helper` deployment and the final no-confirmation Mac helper revision remain subject to their previously recorded verification gaps until terminal evidence is supplied. If Mac AI assistant does not already have an instruction file that loads the canonical legacy documentation maintenance contract, add/verify that separately.

## 2026-09-28 — Adopt `retired-helper` helper workflow for routine legacy documentation Git operations

- **Files changed:** `00-Rotom-Change-Log.md`, `01-Rotom-Server-Inventory.md`, `06-Maintenance-and-Automation.md`, `08-Rotom-Directory-Tree.txt`.
- **Status:** **Implemented / Verified on Mac / Proposed / Needs Verification on Rotom / Documentation only.** A single `retired-helper` command namespace was adopted for routine legacy documentation Git operations. The Mac helper is installed and functionally exercised; the final no-confirmation revision and the Rotom-targeted deployment have not yet been reverified from supplied output.
- **Changes:** Adopted the supported interface `retired-helper status`, `retired-helper check`, `retired-helper pull`, `retired-helper diff`, `retired-helper log [N]`, `retired-helper commit "message"`, `retired-helper push`, and `retired-helper help`. The helper disables Git paging with `git --no-pager`; `status` stays local-only; `check` validates repository identity, the tracked core `00`–`08` set, `.DS_Store` state, filesystem access, GitHub reachability, and ahead/behind/divergence; `pull` requires a clean tree and only fast-forwards; `commit` stages all changed, deleted, and new non-ignored legacy documentation files before committing the supplied message; and `push` refuses dirty, behind, or diverged state. The final design deliberately removes Y/N confirmation prompts so the wrapper behaves more like normal Git while retaining legacy documentation-specific guardrails. The verified Mac checkout is `/Users/jared/Documents/ChatGPT/Rotom-Home-Server`; the Rotom-targeted helper uses `/home/infra/documentation/retired-helper` and includes the existing `/home/infra` traversal/access check.
- **Evidence:** Supplied Mac terminal output shows `/usr/local/bin/retired-helper` passed `bash -n`, was installed root-owned/executable, and successfully ran `retired-helper help`, `retired-helper status`, `retired-helper diff`, and `retired-helper check`; the check verified the expected SSH remote, `main`, `origin/main`, all nine core files tracked, no tracked `.DS_Store`, and a successful GitHub fetch. `retired-helper pull` correctly refused while seven intentional legacy documentation files were locally modified. The same output also demonstrates non-paged `retired-helper log`/`retired-helper diff` behavior. No post-change terminal evidence was supplied for the later no-confirmation revision or for the Rotom-targeted helper.
- **Outstanding:** Verify the final no-confirmation helper revision on Mac and install/verify the Rotom-targeted `/usr/local/bin/retired-helper`. Until Rotom verification is supplied, the already-verified AI assistant pull path remains `git -C /home/infra/documentation/retired-helper pull --ff-only`; after helper verification, update `/home/jared/.former-ai/AGENTS.md` to use `retired-helper pull`. Also verify an explicit Mac Git `user.name`/`user.email` configuration before relying on `retired-helper commit`; earlier supplied Git output showed an automatically derived commit identity.

## 2026-09-28 — Establish Git-backed legacy documentation checkout and AI assistant discovery

- **Files changed:** `00-Rotom-Change-Log.md`, `01-Rotom-Server-Inventory.md`, `03-Network-and-Domains.md`, `04-NAS-and-Storage.md`, `06-Maintenance-and-Automation.md`, `07-Users-and-Permissions.md`, `08-Rotom-Directory-Tree.txt`.
- **Status:** **Implemented / Verified / Documentation only.** Rotom now has a Git-backed local legacy documentation checkout and a verified Jared-scoped AI assistant discovery path. This documentation task records the already-completed live changes and also corrects four current document headers that still used the superseded physical host name `proxmox`; it makes no additional live-system change.
- **Changes:** Installed Debian package `acl`; restored narrow `jared` execute-only traversal on `/home/infra`; configured Jared's general GitHub SSH identity at `~/.ssh/d_ed25519_github` without documenting key material; cloned `git@github.com:jaredwines/rotom-runbook.git` to `/home/infra/documentation/retired-helper`; retained branch `main`; pulled the upstream `.gitignore`/`.DS_Store` cleanup with `--ff-only`; and created `/home/jared/.former-ai/AGENTS.md` so AI assistant starts from `01-Rotom-Server-Inventory.md`, reads the relevant legacy documentation, inspects live state before changes, treats the checkout as read-only during normal work, and reports live/legacy documentation discrepancies instead of silently forcing either side to match. `/home/jared/.former-ai` was tightened to mode `0700` and `AGENTS.md` to `0600`. AI assistant CLI updated from `0.157.1` to `0.158.0`. Current host labels in documents 03, 04, 06, and 07 were corrected to canonical PVE host `pve`.
- **Evidence:** Supplied Rotom terminal output shows package `acl` installed successfully; final `/home/infra` ACL `user:jared:--x`; `/home/infra/documentation` observed `root:root` mode `0755`; `/home/infra/documentation/retired-helper` observed `jared:infra` mode `0750`; successful GitHub SSH authentication as account `jaredwines`; successful clone and clean `main` working tree tracking the expected SSH remote; successful fast-forward pull that deleted tracked `.DS_Store` and added `.gitignore`; and two fresh AI assistant sessions, including after upgrade to `0.158.0`, correctly identifying `/home/infra/documentation/retired-helper`, `01-Rotom-Server-Inventory.md`, and the live-vs-legacy documentation discrepancy policy. No secret value or private-key content is recorded.
- **Outstanding:** The older top-level `/home/infra/documentation/AGENTS.md` and `README.md` described in pre-migration evidence were not re-inspected in this task; their current presence/content remains unverified and they are not required by the verified Jared-global AI assistant workflow. Fran is not recreated/configured for AI assistant. Jared must manually replace the corresponding Mac-folder and Available Sources copies with this legacy documentation update package.

## 2026-09-27 — mitigate Proxmox Intel I219-V / e1000e transmit hang

- **Files changed:** `00-Rotom-Change-Log.md`, `06-Maintenance-and-Automation.md`.
- **Status:** **Implemented / Verified / Monitoring / Documentation only.** A live and persistent Proxmox NIC workaround was applied after the physical Intel I219-V (`nic0`, `e1000e`) repeatedly reported `Detected Hardware Unit Hang` immediately before the Rotom VM and Proxmox host lost NAS/network reachability. This legacy documentation update records the verified final state and makes no additional live-system change.
- **Changes:** On Proxmox, `ethtool -K nic0 tso off gso off` was applied live and then made persistent by adding `post-up /usr/sbin/ethtool -K nic0 tso off gso off` to the existing `iface nic0 inet manual` stanza in `/etc/network/interfaces`, alongside the existing Wake-on-LAN `post-up /usr/sbin/ethtool -s nic0 wol g`. Pre-change rollback copy `/etc/network/interfaces.pre-e1000e-offload-20260927` was created. GRO, checksum offloads, EEE, bridge configuration, and other NIC features were intentionally left unchanged.
- **Evidence:** The failing boot logged repeated `e1000e 0000:00:1f.6 nic0: Detected Hardware Unit Hang` events from approximately `20:56:04` through the final pre-reboot kernel log at `20:59:46`; during the same interval Proxmox reported `nas-rotom-proxmox-backup` offline and the Rotom guest logged NFS server `192.168.1.70` not responding. After the mitigation, `ethtool -k nic0` reported TSO `off`, GSO `off`, and GRO `on`; `ethtool nic0` reported `1000Mb/s`, full duplex, `Wake-on: g`, and link detected; `ifquery --check nic0` and `ifquery --check vmbr0` passed. Older sampled boots `-2` through `-6` did not show the same transmit-hang signature, and boot `-7` ended with an orderly `systemd-shutdown` sequence.
- **Outstanding:** Treat the NIC workaround as **Implemented / Monitoring**, not a proven permanent fix. The `e1000e` transmit hang is the confirmed cause of the observed network/NFS outage immediately before the reset, but available evidence does not prove that the NIC hang directly caused the subsequent whole-Proxmox-host reboot. After a future normal reboot/power cycle, verify TSO/GSO remain disabled and continue checking the kernel journal for any new `Hardware Unit Hang` or `NETDEV WATCHDOG` events.

## 2026-09-27 — make manual Proxmox VM backup disconnect-safe

- **Files changed:** `00-Rotom-Change-Log.md`, `01-Rotom-Server-Inventory.md`, `04-NAS-and-Storage.md`, `05-Backup-and-Restore.md`, `06-Maintenance-and-Automation.md`, `08-Rotom-Directory-Tree.txt`.
- **Status:** **Implemented / Verified / Documentation only.** The manual whole-VM Proxmox backup path was changed from a foreground SSH-owned `exec vzdump` helper to a fixed systemd-owned manual service while the native `rotom-daily` scheduler, VZDump storage, retention policy, and both Restic layers were left unchanged. This legacy documentation update records the verified final state and makes no additional live-system change.
- **Changes:** `/usr/local/bin/backup-proxmox-to-nas` is now a root-only human launcher that checks `backup-proxmox-manual.service`, refuses to start a second manual backup while the service is active, starts the service with `systemctl start --no-block`, returns the shell promptly, and prints journal/status commands. New root-only worker `/usr/local/sbin/proxmox-vzdump-manual` (`0700`) retains VMID `100`, storage `nas-rotom-proxmox-backup`, snapshot mode, and zstd; it also holds non-blocking `flock` `/run/lock/proxmox-vzdump-manual.lock` as a second duplicate-manual-run guard. New `/etc/systemd/system/backup-proxmox-manual.service` is a manual `Type=oneshot` service using that worker with `Nice=10` and best-effort I/O priority 7; no timer was added. Rollback copy `/usr/local/bin/backup-proxmox-to-nas.pre-systemd.20260927-163449` preserves the previous foreground helper. Native `/etc/pve/jobs.cfg` job `rotom-daily` remains independent at `05:00`, snapshot + zstd, `repeat-missed=0`, retention `7 daily / 4 weekly / 6 monthly`.
- **Evidence:** The first new launcher invocation returned in about `0.042s`; systemd then owned VZDump PID `12067` with PPID `1` while the service remained `activating/start`. A second `backup-proxmox-to-nas` invocation reported that a manual backup was already running and did not create another VZDump. The SSH session was exited and reconnected; the same systemd-owned VZDump PID and its `zstd` child were still running and progress continued. The backup reached 100%, reported `42.31GB`, finished VM 100 in `00:08:40`, ended its PVE task `OK`, and systemd completed with `Result=success`, `ExecMainStatus=0`, `ActiveState=inactive`, `SubState=dead`; no backup processes remained and VM 100 remained `running`. The final observed storage listing contains archive/log pairs for `14_08_51`, `16_01_27`, and the new `16_38_06`. The `14_08_51` archive retains the explicit full `zstd -dc | vma verify -` exit-0 evidence; `16_38_06` has successful VZDump/service-completion evidence but was not separately full-VMA-verified in the supplied output.
- **Outstanding:** The first genuinely scheduler-triggered unattended `rotom-daily` `05:00` run still has not been observed. The `16_01_27` archive is present in the current listing but has no separate full-VMA-verification evidence in this chat. Archive protection/retention policy remains a separate decision; no Restic behavior was changed by this work.

## 2026-09-27 — deploy and verify Proxmox host-configuration Restic backup

- **Files changed:** `00-Rotom-Change-Log.md`, `01-Rotom-Server-Inventory.md`, `03-Network-and-Domains.md`, `04-NAS-and-Storage.md`, `05-Backup-and-Restore.md`, `06-Maintenance-and-Automation.md`, `07-Users-and-Permissions.md`, `08-Rotom-Directory-Tree.txt`.
- **Status:** **Implemented / Verified / Documentation only.** A third current recovery layer was added for Proxmox host configuration/reconstruction data, intentionally separate from guest Restic and whole-VM VZDump. This legacy documentation task records the verified final state and makes no additional live infrastructure change.
- **Changes:** NAS share `Proxmox_Restic_Backup/.data` is exported only to Proxmox `192.168.1.68` and mounted on the host at `/mnt/nas-proxmox-restic-backup` through a Proxmox `/etc/fstab` systemd automount. The encrypted Restic repository is `/mnt/nas-proxmox-restic-backup/proxmox-restic-backup` (repository `8ca0218c64`, format v2). Root-only `/usr/local/sbin/proxmox-restic-backup` rebuilds `/var/backups/proxmox-restic-recovery`, preserves selected Proxmox/network/boot/APT/SSH/systemd/`/usr/local` configuration plus reconstruction inventories, preserves a resolved copy of public `/root/.ssh/authorized_keys`, and deliberately excludes `/etc/pve/priv`, private `*.key` material, `/etc/restic/nas-password`, SSH private keys, VM disks, VZDump archives, and mounted NAS data. Manual operator command `/usr/local/bin/backup-restic-to-nas` runs the implementation directly so Restic output remains visible in the terminal. `proxmox-restic-backup.service` runs the same implementation with `HOME=/root`; `proxmox-restic-backup.timer` is enabled/active for daily `04:00`, `Persistent=true`, `AccuracySec=1min`. Retention is `7 daily / 4 weekly / 12 monthly`. Post-reboot testing exposed that the autofs trigger could exist without the underlying NFS mount, so the script now performs `timeout 35s ls -A` on the mount before its NFS/exact-source guard; the corrected manual path then triggered NFS and completed successfully from an initial autofs-only state.
- **Evidence:** The new UNAS export appeared in `showmount` restricted to `192.168.1.68`; the NFSv3 mount passed write/read/delete testing. `restic init` created repository `8ca0218c64`; initial `restic check` returned no errors. First snapshot `0cf1c62a` was created successfully, and an isolated restore recovered 284 files/directories; required PVE/network/scripts/inventory files were present, representative files compared identical, `/etc/pve/priv` and the Restic password were absent, and the restore scratch directory was removed. Service execution later returned `Result=success` / `ExecMainStatus=0`; adding `HOME=/root` removed the Restic cache warning. Final interactive execution created snapshot `a59fc03f` at `2026-09-27 15:57:03 PDT`, completed retention/prune, retained `0cf1c62a` plus `a59fc03f`, and removed redundant same-day snapshot `b1920314`. VMID 100 remained running and native PVE job `rotom-daily` remained unchanged at `05:00`.
- **Outstanding:** The first genuinely timer-triggered unattended `proxmox-restic-backup.timer` run at `04:00` has not yet been observed. Guest Restic and PVE `rotom-daily` first-unattended-run observations remain separate open checks. Off-site/failure-domain protection remains future recovery-policy work because all current NAS backup layers terminate on the same UNAS appliance.

## 2026-09-27 — enable persistent Proxmox Wake-on-LAN and verify power-cycle recovery

- **Files changed:** `00-Rotom-Change-Log.md`, `01-Rotom-Server-Inventory.md`, `02-Docker-Services.md`, `03-Network-and-Domains.md`, `04-NAS-and-Storage.md`, `06-Maintenance-and-Automation.md`, `08-Rotom-Directory-Tree.txt`.
- **Status:** **Implemented / Verified / Documentation only.** The live change made Proxmox Wake-on-LAN persistent on the physical NUC NIC and then exercised a complete host power-off/return cycle. This legacy documentation task records that verified state and makes no additional live infrastructure change.
- **Changes:** On Proxmox, physical `nic0` (Intel I219-V / `e1000e`, MAC `1c:69:7a:0e:f2:f7`) already reported `Supports Wake-on: pumbg`, `Wake-on: g`, and PCI power wake `enabled`. `/etc/network/interfaces` was backed up to `/etc/network/interfaces.pre-wol`, then the existing `iface nic0 inet manual` stanza gained `post-up /usr/sbin/ethtool -s nic0 wol g` so magic-packet WOL is reasserted whenever the interface is brought up. No bridge addressing, `vmbr0` membership, gateway, DNS, or VM network identity changed. A physical `systemctl poweroff` was then performed; after the host returned, Proxmox again reported `Wake-on: g`, VMID `100` was `running`, and `onboot: 1` remained set. The Rotom guest initially exposed transient failed `nas-downloaders`, `nas-game`, and `nas-media` mount units with only the 11 non-NAS-dependent containers running; the existing `rotom-nas-docker-recovery.service` then completed successfully and restored qBittorrentVPN, Radarr, Sonarr, Gamarr, and Jellyfin. Final guest state returned to zero failed systemd units and the exact 16-container production set.
- **Evidence:** `ifquery --check nic0` and `ifquery --check vmbr0` both passed with the new `post-up` line present; pre- and post-cycle `ethtool nic0` reported `Supports Wake-on: pumbg` / `Wake-on: g`. Post-return `qm status 100` reported `running` and `qm config 100` showed `onboot: 1`. Final Rotom verification showed `systemctl --failed` at zero, all 16 expected containers running, qBittorrentVPN `wg0` up at `10.2.0.2/32`, and genuine NFSv3 mounts for `/mnt/nas-downloaders` from `Downloader/.data`, `/mnt/nas-media` from `Media/.data`, and `/mnt/nas-game` from `Game/.data`. `rotom-nas-docker-recovery.service` ended `active (exited)` with status `0/SUCCESS` after logging recovery of the affected NAS-backed services.
- **Outstanding:** The supplied transcript proves persistent host-side WOL configuration and a successful physical power-cycle recovery, but it does **not** include a captured magic-packet sender invocation or otherwise prove that the NUC's return from the powered-off state was caused by Wake-on-LAN rather than another power-on method. End-to-end magic-packet wake therefore remains **Needs Verification**.

## 2026-09-27 — centralize and simplify legacy documentation maintenance governance

- **Files changed:** `00-Rotom-Change-Log.md`, `01-Rotom-Server-Inventory.md`, `06-Maintenance-and-Automation.md`, `07-Users-and-Permissions.md`.
- **Status:** **Documentation only.** No Rotom, Proxmox, Docker, NAS, networking, application, backup, or other live infrastructure state was changed.
- **Changes:** Made this file the sole canonical legacy documentation maintenance contract; replaced the former long-form documentation-update commands with the single canonical command `Update the legacy documentation`; defined that command around the final supported state established in the current chat; excluded superseded ideas, abandoned approaches, failed experiments, suggested-but-unrun commands, and temporary troubleshooting states unless they retain lasting historical, recovery, or diagnostic value; added a complete-legacy documentation contradiction check; retained the documentation-only authorization boundary; and changed delivery to materially changed files individually plus one ZIP containing the complete current legacy documentation set. `01-Rotom-Server-Inventory.md` now limits itself to legacy documentation membership/source mapping with a short pointer here, `06-Maintenance-and-Automation.md` no longer duplicates the maintenance contract, and the stale `07-Users-and-Permissions.md` maintenance cross-reference now points to `00`. Earlier changelog entries retain their original wording as historical evidence.
- **Evidence:** Explicit user decision in this chat plus a cross-document review of the current nine-file Available Sources set for maintenance-governance duplication and references. No live-system verification was required because this is a documentation-governance change only.
- **Outstanding:** Jared must manually replace the corresponding changed Available Sources/Mac-folder copies and the complete packaged set as appropriate. No live-system follow-up is created by this governance change.

## 2026-09-21 — Standardize dated legacy documentation ZIP filename

- **Files changed:** `00-Rotom-Change-Log.md`, `01-Rotom-Server-Inventory.md`, `06-Maintenance-and-Automation.md`.
- **Status:** **Documentation only / Adopted.** No live Rotom service, Docker container, NAS export, mount, account, permission, backup job, firewall rule, or application data was changed.
- **Changes:** Standardized the complete legacy documentation package filename as **`Rotom-Support-YYYY-MM-DD.zip`**, using the documentation-update date in Rotom's `America/Los_Angeles` project timezone. Individual legacy documentation filenames remain unchanged. Future canonical legacy documentation updates should use the dated ZIP filename instead of an undated `Rotom-Runbook.zip`.
- **Evidence:** Explicit user decision in this chat after the 2026-09-21 legacy documentation package was renamed to `Rotom-Runbook-2026-09-21.zip`.
- **Outstanding:** None.

## 2026-09-20 — Remove three non-numbered standards from Available Sources

- **Files changed:** `00-Rotom-Change-Log.md`, `01-Rotom-Server-Inventory.md`, `06-Maintenance-and-Automation.md`, `08-Rotom-Directory-Tree.txt`.
- **Status:** Documentation only. No live Rotom service, container, NAS export, mount, account, permission, network, proxy, backup job, automation, application data, derived Guide PDF, or derived Manual PDF was changed.
- **Changes:** Recorded the user's removal of `Rotom-Architecture-and-Deployment-Standard.md`, `Rotom-Home-Server-Guide-Maintenance.md`, and `Rotom-Home-Server-Manual-Maintenance.md` from the project's Available Sources. Because Available Sources defines legacy documentation set membership, the current maintained set is now exactly the nine-file Core Numbered Reference Set (`00`–`08`). Updated the current source map and documentation-workflow references accordingly. Historical change-log entries that mention the removed files or earlier 10/11/12-file source sets remain unchanged as historical records and are not current membership claims.
- **Evidence:** Explicit user statement in this chat that all three files were removed from legacy documentation set / Available Sources, followed by a cross-document review of the current numbered source set for current-state membership references. No live Rotom verification was required.
- **Outstanding:** The replacement `00`–`08` files still need to be installed in the user's normal Mac/Available Sources copies. The three removed files should remain outside Available Sources unless a future explicit decision adds them back.

## 2026-09-19 — Apply canonical fact-ownership documentation restructure

- **Files changed:** `00-Rotom-Change-Log.md`, `01-Rotom-Server-Inventory.md`, `02-Docker-Services.md`, `03-Network-and-Domains.md`, `04-NAS-and-Storage.md`, `05-Backup-and-Restore.md`, `06-Maintenance-and-Automation.md`, `07-Users-and-Permissions.md`, `08-Rotom-Directory-Tree.txt`, `Rotom-Architecture-and-Deployment-Standard.md`, `Rotom-Home-Server-Guide-Maintenance.md`, `Rotom-Home-Server-Manual-Maintenance.md`.
- **Status:** Documentation only. No live Rotom service, container, NAS export, mount, account, permission, network, proxy, backup job, automation, or application data was changed.
- **Changes:** Applied the accepted documentation-architecture design while preserving the `00`–`08` filenames and governance-file roles. Added compact document-role metadata, made canonical fact ownership explicit, reorganized current state ahead of historical material where needed, added reconstruction-critical and related-document sections, separated current/proposed/Needs Verification annotations in the directory-tree reference, and updated Guide/Manual/architecture-standard source-consumption rules to use the canonical subject documents rather than competing duplicated detail. Historical change-log entries were preserved.
- **Evidence:** Content-preserving migration of the complete current Available Sources set against `Rotom-Runbook-Restructure-Design.md`, followed by filename/link, source-membership, and semantic preservation checks. Existing Rotom-specific facts were not replaced with outside knowledge.
- **Factual corrections:** None discovered that required changing the recorded live Rotom state. Existing unresolved items remain Needs Verification or retain their prior evidence qualification.
- **Outstanding:** The restructure changes documentation organization only. Future edits should update the canonical subject file first, then only necessary contextual/index references plus this change log.

## 2026-09-19 — Make Guide diagram centering and arrow routing deterministic

- **Files changed:** `00-Rotom-Change-Log.md`, `Rotom-Home-Server-Guide-Maintenance.md`.
- **Status:** Documentation/governance refinement only; no live Rotom service, Docker container, NAS export, mount, backup job, account, network, proxy, storage configuration, or production Guide PDF was changed by this task.
- **Changes:** Strengthened the Guide diagram standard after review of the generated PDF showed two repeatable failures: text inside diagram bubbles/nodes could render visibly off-center, and some arrowheads could point in the wrong semantic direction. Node labels must now be laid out inside an inner label frame derived from the same final node bounds, with true two-axis centering; HTML/CSS generation should use a flex-style centering model, while SVG text must use a matching `foreignObject` label frame or measured rendered text bounds rather than baseline/`y`/`dy` placement. Connector geometry must now start from an explicit `source -> destination` relationship, choose source/destination edges from relative node position, recompute attachment points after node growth, place ordinary arrowheads at the destination end only, and use destination arrowheads on each branch of one-to-many flows. Added semantic-arrow QA, border/clearance checks, and corresponding Definition-of-Done requirements.
- **Evidence:** User review of the regenerated `Rotom-Home-Server-Guide.pdf` in this chat identified visibly misaligned bubble text and misdirected arrows. Review of the current maintenance standard showed that it required visual centering and general arrow consistency but did not define a deterministic construction algorithm for label frames, source/destination direction, attachment edges, or branch arrowheads. This is presentation/governance evidence, not live-system evidence.
- **Outstanding:** The production `Rotom-Home-Server-Guide.pdf` was not regenerated in this standards-only task. The next Guide regeneration should apply these deterministic node/connector rules and visually inspect every major diagram.

## 2026-09-19 — Reorder Guide for identity-first infrastructure and final documentation appendix

- **Files changed:** `00-Rotom-Change-Log.md`, `Rotom-Home-Server-Guide-Maintenance.md`; derived artifact `Rotom-Home-Server-Guide.pdf` regenerated with the same permanent filename.
- **Status:** Documentation/presentation reorganization only; no live Rotom service, Docker container, NAS export, mount, backup job, account, network, proxy, storage configuration, or application data was changed.
- **Changes:** Reordered the Guide so the reader moves from **System Overview** into **Identity & Infrastructure** before networking/storage details. The two-page **Rotom Linux Users** section now follows **Workload Ownership**, making the account model and `sudo -iu` administration workflow available before the infrastructure chapters that depend on those identities. Network, Docker, storage, Media/Game flows, backup, automation, status, and the Docker catalog follow in their existing logical sequence. **legacy documentation set & ChatGPT** is now the sole **Part V / Documentation Appendix** and is the final substantive section on pages 19–20. The Table of Contents, internal link destinations, page-level part eyebrows, preferred 20-page pacing map, workflow, appendix/section placement rules, and Definition of Done were updated to match.
- **Evidence:** Direct regeneration and inspection of the 20-page Guide in this chat, including the grouped page-2 Table of Contents and the reordered page sequence. This is presentation/governance evidence, not live-system evidence.
- **Outstanding:** None created by this reorganization. Future Guide regenerations should preserve the new order unless a later approved maintenance-standard change supersedes it.

## 2026-09-19 — Synchronize Guide maintenance standard with five-part PDF organization

- **Files changed:** `00-Rotom-Change-Log.md`, `Rotom-Home-Server-Guide-Maintenance.md`.
- **Status:** Documentation/governance synchronization; the production `Rotom-Home-Server-Guide.pdf` had already been reorganized in this chat. No live Rotom service, Docker container, NAS export, mount, backup job, account, network, proxy, storage configuration, or application data was changed by this documentation task.
- **Changes:** Updated the Guide maintenance standard to make the accepted five-part PDF organization a maintained rule: **Part I / System Overview**, **Part II / Infrastructure**, **Part III / Data Flows & Protection**, **Part IV / Status & Reference**, and **Part V / Appendices**. The standard now requires those exact group labels in the Table of Contents, matching part labels in substantive page eyebrows, no standalone part-divider pages, the corresponding 20-page pacing map, and QA/workflow checks that preserve the five-part grouping and navigation. It also explicitly replaces the older generic `ARCHITECTURE / REFERENCE / REQUIRED END MATTER` TOC grouping.
- **Evidence:** Direct inspection of the finished `Rotom-Home-Server-Guide.pdf` produced in this chat, including its page-2 grouped Table of Contents and the matching part labels on pages 3–20. This is presentation/governance evidence, not live-system evidence.
- **Outstanding:** None created by this synchronization. Future Guide regeneration should preserve the five-part organization unless a later approved maintenance-standard change supersedes it.

## 2026-09-19 — Lock Guide typography to the accepted old PDF

- **Files changed:** `00-Rotom-Change-Log.md`, `Rotom-Home-Server-Guide-Maintenance.md`.
- **Status:** Documentation/governance refinement only; no live Rotom service, Docker container, NAS export, mount, backup job, account, network, proxy, storage configuration, or production Guide PDF was changed by this task.
- **Changes:** Tightened the Guide typography standard so future regenerations match the accepted historical PDF by semantic role instead of using a looser small-text range. The standard now explicitly locks Arimo/Cousine Regular and Bold faces, upright style, CSS-equivalent weights 400/700, measured role-specific point sizes for ordinary paragraphs, card copy, callouts, tables, diagram labels, Docker Catalog cards, Project Documentation cards, commands, state pills, cover text, and footer text. It prohibits synthesized medium/semibold weights, italics, visible fallback families, global shrink-to-fit, and use of `6.05–6.45 pt` as an alternate general body scale. It also adds a ±0.05 pt role-size tolerance and requires extracted-font-span QA on the finished PDF.
- **Evidence:** Direct comparison of the user-supplied `Rotom-Home-Server-Guide(old).pdf` with the current generated `Rotom-Home-Server-Guide.pdf`. The old PDF embeds Arimo, Arimo-Bold, Cousine, and Cousine-Bold and uses the measured reference hierarchy now recorded in the Guide maintenance standard; the newer PDF retained the families but reduced ordinary page copy on several pages into smaller `6.2–6.45 pt` treatments. This is presentation/governance evidence, not live-system evidence.
- **Outstanding:** `Rotom-Home-Server-Guide.pdf` was not regenerated by this standards-only task. The next Guide regeneration should use the revised typography lock and compare representative finished-PDF spans against the accepted old PDF before delivery.

## 2026-09-19 — Establish evolving Manual visual design system

- **Files changed:** `00-Rotom-Change-Log.md`, `Rotom-Home-Server-Manual-Maintenance.md`.
- **Status:** Documentation/governance refinement only; no live Rotom service, Docker container, NAS export, mount, backup job, account, network, proxy, storage configuration, or derived PDF was changed by this task.
- **Changes:** Reworked the Manual presentation standard into an explicitly evolving visual design system. Established `MVS-1 — Technical Editorial / Navy + Teal` as the current baseline; added semantic color tokens, evidence-state styling, preferred typography, responsive type/spacing/page-grid guidance, cover and chapter grammar, table/card/callout standards, diagram integration, code/identifier treatment, TOC/navigation styling, page furniture, accessibility/print behavior, and a formal Visual Evolution Workflow. Added a Manual Visual System revision field to document control and expanded regeneration/Definition-of-Done rules so small visual corrections may refine the active revision while material changes to palette, typography, page grammar, cover language, card language, diagram language, or overall visual identity advance the MVS revision and supersede conflicting rules. The standard now explicitly favors controlled visual evolution over permanent pixel-level freezing.
- **Evidence:** User request in this chat to make the Manual maintenance file define a polished visual standard that can change over time, plus review of the existing Manual diagram, presentation, pagination, and Visual Correction Feedback Loop sections. This is presentation/governance evidence, not live-system evidence.
- **Outstanding:** `Rotom-Home-Server-Manual.pdf` was not regenerated as part of this standards-only change. The next Manual regeneration should apply `MVS-1` unless a newer visual revision is intentionally adopted first.

## 2026-09-19 — Require two-axis centering for Guide diagram labels

- **Files changed:** `00-Rotom-Change-Log.md`, `Rotom-Home-Server-Guide-Maintenance.md`.
- **Status:** Documentation/governance refinement only; no live Rotom service, container, NAS, mount, backup, account, network, proxy, storage configuration, or production Guide PDF was changed by this task.
- **Changes:** Strengthened the Guide visual standard after review of the generated PDF exposed bubble/node labels that were visibly out of line. Diagram labels must now be visually centered both horizontally and vertically as complete rendered text blocks; multiline labels must use balanced internal whitespace; node height must grow rather than pushing text off center; one-off baseline/`y`/`dy` nudges are disallowed as a general layout method; and rendered-PDF visual QA must reject labels that visibly ride high, low, left, or right. The component micro-geometry tokens, adaptive layout rules, page-by-page QA checklist, optical-alignment section, and Definition of Done were updated so the requirement is enforced throughout future regenerations.
- **Evidence:** User review of the current generated `Rotom-Home-Server-Guide.pdf` identified visibly misaligned text inside diagram bubbles/nodes. This is presentation/governance evidence, not a new live-system fact.
- **Outstanding:** The production `Rotom-Home-Server-Guide.pdf` was not regenerated in this documentation-only task; the revised standard governs the next regeneration.

## 2026-09-19 — Consolidate Guide visual history and clarify Shared Drive tree

- **Files changed:** `00-Rotom-Change-Log.md`, `08-Rotom-Directory-Tree.txt`.
- **Status:** Documentation cleanup only; no live Rotom service, container, NAS, mount, backup, account, network, proxy, storage configuration, Guide standard, or derived PDF was changed by this cleanup.
- **Changes:** Consolidated four adjacent same-task Guide visual-standard entries into the single historical summary immediately below so the change log follows its own rule to combine related work without losing substantive design decisions or measurement evidence. Added current `/mnt/nas-shared-drive` to the main `/mnt` topology in `08-Rotom-Directory-Tree.txt`; its displayed `Important` and `rotom` child names remain explicitly historical captured contents rather than a claim that those names are continuously current.
- **Evidence:** Cross-document consistency audit of the current twelve-file replacement set. `04-NAS-and-Storage.md` and the later Shared Drive section of `08-Rotom-Directory-Tree.txt` already record `/mnt/nas-shared-drive` as a current fstab-backed systemd automount with live NFSv3 verified on 2026-09-19. The four consolidated Guide entries all described successive refinements from the same accepted 20-page PDF design task on 2026-09-19.
- **Outstanding:** No new live-server verification was performed. The directory tree remains a preserved observed baseline plus targeted verified additions, not a continuously refreshed full filesystem scan. The production `Rotom-Home-Server-Guide.pdf` still requires separate regeneration if the preferred visual standard is to become the current production PDF.

## 2026-09-19 — Finalize Guide visual baseline and responsive design system

- **Files changed:** `00-Rotom-Change-Log.md`, `Rotom-Home-Server-Guide-Maintenance.md`.
- **Status:** Documentation/governance refinement only; no live Rotom service, container, NAS, mount, backup, account, network, proxy, storage configuration, or derived PDF was changed by this design-standard work.
- **Changes:** Consolidates the previously separate same-task entries for adopting the user-preferred 20-page editorial Guide, converting it into a deterministic measured production standard, adding responsive micro-geometry tokens, and locking the remaining reusable visual components. The maintenance standard preserves the US-Letter page model; dark navy/teal editorial cover; embedded Arimo/Cousine typography; `41.76–570.24 pt` body grid; measured title/footer hierarchy and palette; grouped TOC; spacious architecture-first pages; grid-based cards, callouts, diagrams, and orthogonal teal connectors; two-column Docker Container Catalog; two-page Project Documentation appendix; two-page Linux Users ending; preferred 20-page pacing; explicit do-not-drift/redesign rules; and visual-regression QA. Responsive tokens fix reusable spacing, line pitch, borders, radii, insets, connector/arrowhead geometry, catalog/source-card geometry, workload chips, state pills, diagram panels/nodes, TOC rules, and cover geometry while allowing content to wrap, grow vertically, reflow diagrams, or add pages instead of shrinking the design system. Final production output requires embedded Arimo/Cousine; catalog RUNNING/HEALTHY and STOPPED/EXITED pills preserve their measured treatments; TOC leaders are measured solid rules rather than dotted leaders; and the cover uses the locked upper-left-to-lower-right gradient recipe.
- **Evidence:** User comparison and preference in this chat plus direct measurement and visual review of the accepted `Rotom-Home-Server-Guide(old).pdf`. Recorded measurements include `612 × 792 pt` page size; `0.75 pt` card/table borders; `6.75 pt` standard card radius; `5.25 pt` source-card radius/gap; `3.75 pt` callout radius; `2.2 pt` diagram connectors with approximately `13.16 × 13.15 pt` arrowheads; `8.781 pt` state-pill height; `12.45 pt` workload-chip height with `#D5E0EA` border; diagram panel approximately `#F9FCFE`/`#E0E7EF`; primary Rotom node `#EEFAF7`/`#29B79F`; RUNNING/HEALTHY pill `#EAF8F4`/`#147562`; STOPPED/EXITED pill `#FCEBED`/`#A3414B`; TOC leader `#A8B6C5` with `5.25 pt` label/page-number gaps and `#E7EDF3` row rules; clipped `319.8 pt` cover ring; and cover corner checkpoints approximately `#08111F`, `#0D1D34`, `#112940`, and `#143A42`. This is presentation/governance evidence, not live-system evidence.
- **Outstanding:** The production `Rotom-Home-Server-Guide.pdf` was not regenerated as part of the design-standard work. Future regeneration should apply the locked visual system while allowing current Rotom content to reflow or add pages as needed.

## 2026-09-19 — Harden Guide structure, diagram, and PDF navigation standards

- **Files changed:** `00-Rotom-Change-Log.md`, `Rotom-Home-Server-Guide-Maintenance.md`.
- **Status:** Documentation/governance improvement only; no live Rotom service, Docker container, NAS export, mount, backup job, account, network, proxy, storage configuration, or derived PDF content was changed by this task.
- **Changes:** Incorporated the repeatable lessons from refining the current Guide: required an architecture-first section order; made a near-front Table of Contents with verified internal PDF links and final-page-number matching mandatory; formalized a complete Docker Container Catalog using consistent **Function / Method / Purpose** descriptions; standardized connector/arrow styling, explicit grid-based diagram geometry, connector-label spacing, and optical alignment; strengthened full-page visual QA and finished-PDF navigation QA; and required major structural/visual changes to be regenerated cleanly so successful corrections become maintained Guide design language rather than one-off PDF patches. Preserved the Guide/Manual boundary and the existing required end-matter order.
- **Evidence:** User decision in this chat after reviewing and refining the current derived Guide, plus a full review of the existing `Rotom-Home-Server-Guide-Maintenance.md` to consolidate the new rules into its existing role, workflow, content-priority, diagram, appendix-source-map, regeneration, and Definition-of-Done sections. No live Rotom verification was required.
- **Outstanding:** None created by this governance change. `Rotom-Home-Server-Guide.pdf` was intentionally not modified by this task; the updated standard governs future Guide regeneration. Existing unrelated operational verification gaps remain unchanged.

## 2026-09-19 — Add manual diagram geometry and visual-correction feedback standards

- **Files changed:** `00-Rotom-Change-Log.md`, `Rotom-Home-Server-Manual-Maintenance.md`.
- **Status:** Documentation only; no live Rotom service, Docker container, NAS export, mount, backup job, account, network, proxy, storage configuration, or derived PDF content was changed by this documentation task.
- **Changes:** Added a reusable Diagram Geometry and Connector Standard requiring visually centered node/bubble text, balanced multiline padding, consistent node alignment, and one uniform arrow/connector system for shaft weight, arrowheads, endpoint spacing, attachment points, bends, and relationship semantics. Added a Visual Correction Feedback Loop requiring accepted repeatable PDF presentation corrections to be generalized into `Rotom-Home-Server-Manual-Maintenance.md`, applied across the full manual, re-rendered and visually checked, and recorded in the change log rather than remaining one-off PDF fixes. Updated the recommended regeneration guidance and Definition of Done so this feedback loop is mandatory for future manual revisions.
- **Evidence:** User decision in this chat after reviewing the regenerated manual and correcting misaligned diagram bubble text and inconsistent arrows. This entry records the adopted maintenance/design rule; it does not assert a new live Rotom configuration fact.
- **Outstanding:** None created by this documentation change. Future manual regenerations should apply these standards and capture any additional repeatable presentation lessons through the same feedback loop.

## 2026-09-19 — Final strict-audit documentation fixes

- **Files changed:** `00-Rotom-Change-Log.md`, `01-Rotom-Server-Inventory.md`, `05-Backup-and-Restore.md`, `08-Rotom-Directory-Tree.txt`.
- **Status:** Documentation correction only; no live Rotom service, Docker container, NAS export, mount, backup job, account, network, proxy, or storage configuration was changed by this task.
- **Changes:** Corrected the remaining Homebridge backup-summary wording so only the known corrected `/home` files are asserted to be within normal Restic scope; the associated verification record's path and backup coverage remain unknown. Changed the later backup summary to describe all NAS source data under `/mnt`—including Media, Game, Shared Drive, and the backup mount itself—as outside the host Restic source scope rather than mentioning only Media/Game. Updated the inventory quick-reference description of `/home/rotom/documentation` so it is clearly the authoritative on-server AI assistant/control-document location, while Available Sources remains the membership boundary for legacy documentation set. Reconciled `08-Rotom-Directory-Tree.txt` with the current twelve-file governance model: none of the twelve Project Documentation files are deployed under `/home/rotom/documentation`, and `AGENTS.md`/`README.md` are separate on-server control/index files.
- **Evidence:** Final strict cross-document audit of the current twelve-file source set using the already recorded 2026-09-19 server, NFS, backup, Homebridge, and governance evidence. No new live Rotom verification was required.
- **Outstanding:** A post-Homebridge Restic snapshot containing the corrected Homebridge Compose file and `/home/jared/rotom-manual-verify.sh` has not yet been documented or path-verified. The associated verification record's storage path remains unspecified, so its backup coverage is unknown. Existing unrelated operational verification gaps remain unchanged.

## 2026-09-19 — Correct NFS summary and post-Homebridge backup wording

- **Files changed:** `00-Rotom-Change-Log.md`, `01-Rotom-Server-Inventory.md`, `02-Docker-Services.md`, `04-NAS-and-Storage.md`, `05-Backup-and-Restore.md`, `06-Maintenance-and-Automation.md`, `07-Users-and-Permissions.md`, `Rotom-Home-Server-Manual-Maintenance.md`.
- **Status:** Documentation correction only; no live Rotom service, Docker container, NAS export, mount, backup job, account, network, or proxy configuration was changed by this task.
- **Changes:** Updated the current NFS summaries to reflect the final 2026-09-19 verification that Media, Game, Backup, and Shared Drive all use NFSv3 with `sec=sys`. Clarified that Restic snapshot `f0d51eaa` at `2026-09-19 06:39:30 PDT` is the **latest verified snapshot in the documentation**, not proof of backup coverage for changes made later that day. The Homebridge Compose correction and `/home/jared/rotom-manual-verify.sh` change are within the normal `/home` Restic include scope, but the path of the associated verification record was not supplied and its backup scope should not be assumed. No post-change snapshot containing the known corrected `/home` files has yet been documented or path-verified. This supersedes the earlier Homebridge change-log entry's `Outstanding: None` wording only with respect to post-change backup verification; the Homebridge functional correction itself remains verified. Replaced the nonportable `chatgpt-conversation://` links with plain-text historical evidence references. A second consistency pass also corrected remaining `Current snapshot` wording in maintenance summaries, added the post-Homebridge backup-verification gap to the consolidated backup/verification sections, and brought `07-Users-and-Permissions.md` into line with the final four-mount NFSv3 evidence while preserving the fact that Shared Drive's detailed permission model remains unverified. A third pass corrected the remaining top-level `current path-verified snapshot` labels, clarified that `restic ls latest` referred to the snapshot that was latest at verification time, and restored Glances to the `rotom` account's complete current workload list in the permissions document. A fourth pass removed the unsupported assumption that the unspecified Homebridge verification-record path is covered by `/home`; only the known Compose file and `/home/jared/rotom-manual-verify.sh` are asserted to be in normal Restic scope. A fifth pass clarified the Manual-maintenance wording around the historical `/data` Media root so it cannot be misread as invalidating Jellyfin's current `/data/library` read-only mapping. A sixth pass narrowed the Backup document's opening verification claim so it distinguishes verified backup scope/path coverage through `f0d51eaa` from the still-unverified post-Homebridge snapshot state. A seventh pass removed one remaining shorthand phrase that could still imply the unspecified verification record is under `/home`; only the known Compose file and `/home/jared/rotom-manual-verify.sh` are asserted to be in normal Restic scope.
- **Evidence:** Existing final 2026-09-19 NFS verification recorded in `04-NAS-and-Storage.md`; documented Restic snapshot timestamp and coverage; and the later-in-day Homebridge correction evidence supplied by the user. No new backup run or live NFS check was performed.
- **Outstanding:** Run the normal Rotom backup and verify a resulting snapshot contains the corrected Homebridge Compose configuration and `/home/jared/rotom-manual-verify.sh` if a documented post-change recovery point is desired. If backup coverage of the associated verification record matters, first identify its path rather than assuming it is under `/home`. Existing unrelated operational verification gaps remain unchanged.

## 2026-09-19 — Final documentation consistency cleanup after Homebridge rename

- **Files changed:** `00-Rotom-Change-Log.md`, `01-Rotom-Server-Inventory.md`, `02-Docker-Services.md`, `03-Network-and-Domains.md`, `04-NAS-and-Storage.md`, `06-Maintenance-and-Automation.md`.
- **Status:** Documentation correction only; no live Rotom service, Docker container, NAS export, mount, network, backup, account, or proxy configuration was changed by this task.
- **Changes:** Added the previously omitted Radarr `172.18.0.0/16` bridge network to the current network summaries in the server inventory and Docker inventory. Refreshed the Docker, networking, and maintenance document update summaries to include the verified Homebridge `homebrige` → `homebridge` correction. Clarified the distinction between `/home/rotom/documentation` as the authoritative on-server AI assistant/control-document location and Available Sources as the membership boundary for legacy documentation set. Corrected the historical Shared Drive wording so its capacity figures are explicitly described as observations from the 2026-09-15 audit rather than current overview values. Also updated the documentation-definition paragraph in the server inventory to include the current Manual Maintenance standard in the non-numbered Project Documentation set.
- **Evidence:** Cross-document consistency review of the then-current twelve-file legacy documentation set, using the already recorded 2026-09-19 network and Homebridge verification evidence. No new live verification was required.
- **Outstanding:** None created by this cleanup. Existing unrelated operational verification gaps remain unchanged.

## 2026-09-19 — Correct Homebridge container-name typo

- **Files changed:** `00-Rotom-Change-Log.md`, `01-Rotom-Server-Inventory.md`, `02-Docker-Services.md`, `03-Network-and-Domains.md`, `06-Maintenance-and-Automation.md`.
- **Status:** Implemented and verified. The live Homebridge configuration was changed; no other Rotom service architecture, storage, networking, account, backup, or proxy configuration was intentionally changed.
- **Changes:** Corrected the Homebridge Docker container name from the historical misspelling `homebrige` to `homebridge` in `/home/smart-home/docker/homebridge/compose.yaml`. Updated `/home/jared/rotom-manual-verify.sh` and its associated verification record to use the corrected name. Homepage required no configuration change because its existing Homebridge service configuration was already correct and Docker discovery uses the socket. A whole-home scan found no remaining `homebrige` references. Homebridge started successfully after the change and restored its cached accessories.
- **Evidence:** User-supplied AI assistant completion output from Rotom reporting the Compose edit, verification-script/record update, whole-home reference scan, successful Homebridge startup, and cached-accessory restoration.
- **Outstanding:** None for the container-name correction. Existing unrelated verification gaps remain unchanged.

## 2026-09-19 — Confirm the 12-file source set and correct documentation-maintenance inconsistencies

- **Files changed:** `00-Rotom-Change-Log.md`, `01-Rotom-Server-Inventory.md`, `06-Maintenance-and-Automation.md`, `Rotom-Home-Server-Guide-Maintenance.md`, `Rotom-Home-Server-Manual-Maintenance.md`.
- **Status:** Documentation/governance correction only; no live Rotom service, Docker container, NAS export, mount, network, backup, account, or other server state was changed.
- **Changes:** Confirmed that the current Project-backed Available Sources set now contains twelve legacy documentation set files, including `Rotom-Home-Server-Manual-Maintenance.md`. Removed adoption-era wording that still described the Manual Maintenance standard as pending. Corrected the inventory's local-hostname/FQDN wording and its summary of legacy proxy database records. Clarified that none of the twelve Project Documentation files are currently deployed under `/home/rotom/documentation`, where only `AGENTS.md` and `README.md` were verified. Updated the Guide source-map wording to treat the twelve-file set as current. Corrected the Manual maintenance standard's source-authority wording, Game/Gamarr executive representation, Media/Jellyfin path diagram, disaster-recovery numbering, future-architecture evidence terminology, and Appendix L requirement.
- **Evidence:** Current Project-backed Available Sources membership in this project; cross-document consistency review against `01-Rotom-Server-Inventory.md`, `03-Network-and-Domains.md`, `04-NAS-and-Storage.md`, `06-Maintenance-and-Automation.md`, and both maintenance standards. No additional live Rotom verification was required because these corrections reconcile already documented evidence and governance.
- **Outstanding:** `Rotom-Home-Server-Guide.pdf` and `Rotom-Home-Server-Manual.pdf` are derived artifacts and were not regenerated by this documentation-only correction. Existing operational verification gaps remain unchanged.

## 2026-09-19 — Add Home Server Manual maintenance standard to Project Documentation

- **Files changed:** `00-Rotom-Change-Log.md`, `01-Rotom-Server-Inventory.md`, `06-Maintenance-and-Automation.md`, `Rotom-Home-Server-Guide-Maintenance.md`; new Project Documentation file `Rotom-Home-Server-Manual-Maintenance.md`.
- **Status:** Documentation/governance update only; no live Rotom service, Docker container, NAS export, mount, network, backup, account, or other server state was changed.
- **Changes:** Replaced the former one-off `Rotom-Systems-Architecture-and-Operations-Manual-Prompt.md` concept with the standing `Rotom-Home-Server-Manual-Maintenance.md` standard for the derived `Rotom-Home-Server-Manual.pdf`. Updated the Project Documentation source map and Guide source-map appendix requirements so the intended current Available Sources set contains twelve files: the nine-file Core Numbered Reference Set plus the Architecture/Deployment, Guide Maintenance, and Manual Maintenance standards. The Manual standard uses the complete current Available Sources set as its source of truth, preserves evidence-state distinctions, fixes the production PDF filename as `Rotom-Home-Server-Manual.pdf`, and updates stale manual-generation assumptions such as `game-server`, `/home/game-server`, the old `/data` Media path model, and omission of Gamarr/Game NAS architecture.
- **Evidence:** User decision in this chat; review of the current Project Documentation source map; and the newly prepared `Rotom-Home-Server-Manual-Maintenance.md`. No additional live Rotom verification was required because this change governs documentation generation rather than live configuration.
- **Outstanding:** Available Sources synchronization remains a manual project-maintenance action. After the replacement files are installed and `Rotom-Home-Server-Manual-Maintenance.md` is added to Available Sources, the twelve-file set described here becomes the current Project Documentation set. `Rotom-Home-Server-Manual.pdf` has not been regenerated by this documentation-only task.

## 2026-09-19 — Reconcile Guide end-matter governance after appendix expansion

- **Files changed:** `00-Rotom-Change-Log.md`, `01-Rotom-Server-Inventory.md`, `Rotom-Home-Server-Guide-Maintenance.md`.
- **Status:** Documentation only; no live Rotom account, sudo policy, Docker service, NAS, network, backup, or other server state was changed.
- **Changes:** Reviewed the complete current Project Documentation set after adding the Linux-user Guide appendix. Clarified the source-map role of `Rotom-Home-Server-Guide-Maintenance.md` so it explicitly covers both required Guide end-matter sections, updated the maintenance standard's self-description from a singular appendix reference to both required appendices, and made the **Rotom Linux Users** appendix an explicit narrow exception to the Guide's normal minimal-procedure rule so the required `sudo -iu ...` / `exit` examples cannot be dropped as procedural detail. No current Rotom architecture or account facts changed.
- **Evidence:** Cross-document review of the current eleven-file Available Sources set, especially `01-Rotom-Server-Inventory.md`, `07-Users-and-Permissions.md`, and the Guide maintenance standard. The existing account model and workload ownership were already documented and did not require another live Rotom check.
- **Outstanding:** None for this documentation-governance reconciliation. Existing operational verification items remain unchanged.


## 2026-09-19 — Add Linux-user appendix to Guide standard

- **Files changed:** `00-Rotom-Change-Log.md`, `Rotom-Home-Server-Guide-Maintenance.md`.
- **Status:** Documentation only; no live Rotom account, sudo policy, Docker service, NAS permission, SSH configuration, or other server state was changed.
- **Changes:** Added a required final **Rotom Linux Users** appendix to the Guide maintenance standard. The appendix defines the seven named operational accounts, their purposes and current workload roles, and the standard administrator workflow for switching into them on Rotom with `sudo -iu NAME_OF_USER` and returning with `exit`. The Guide regeneration workflow now requires the existing **legacy documentation set & ChatGPT** appendix followed by **Rotom Linux Users** as the final substantive section of `Rotom-Home-Server-Guide.pdf`.
- **Evidence:** User request in this chat plus the current named-account model in `07-Users-and-Permissions.md` and workload ownership recorded in `01-Rotom-Server-Inventory.md` / `02-Docker-Services.md`. No additional live Rotom verification was required because this change documents already-recorded account roles and Guide-generation behavior.
- **Outstanding:** The current production PDF was not regenerated by this documentation-only task; the Linux-user appendix will be added the next time the Guide is regenerated using the maintenance standard.


## 2026-09-19 — Add Project Documentation appendix to Guide standard

- **Files changed:** `00-Rotom-Change-Log.md`, `Rotom-Home-Server-Guide-Maintenance.md`.
- **Status:** Documentation only; no live Rotom, Docker, NAS, network, backup, account, or service configuration was changed.
- **Changes:** Added a required end-of-PDF **legacy documentation set & ChatGPT** appendix to the Guide maintenance standard. The appendix defines legacy documentation set, outlines the current eleven Project Documentation files with each file's purpose, role, and ChatGPT usage, explains Available Sources membership and source precedence, documents the ChatGPT update/synchronization model, and requires the appendix to be regenerated from the current source map whenever the Guide is rebuilt. The Guide workflow and Definition of Done now require this appendix as the final substantive section of `Rotom-Home-Server-Guide.pdf`.
- **Evidence:** User request in this chat plus the current eleven-file source map in `01-Rotom-Server-Inventory.md`. No live-system verification was needed because this is documentation/governance behavior only.
- **Outstanding:** The current production PDF was not regenerated by this documentation-only change. The new appendix requirement takes effect the next time `Rotom-Home-Server-Guide-Maintenance.md` is used to regenerate the Guide.


## 2026-09-19 — Correct post-audit documentation inconsistencies

- **Files changed:** `00-Rotom-Change-Log.md`, `03-Network-and-Domains.md`, `05-Backup-and-Restore.md`, `06-Maintenance-and-Automation.md`.
- **Status:** Documentation correction only; no live Rotom, Docker, NAS, network, backup, mount, or service configuration was changed.
- **Changes:** Replaced the remaining stale Gamarr LAN-only/legacy proxy sentence with the already-verified active `gamarr.rotom.casa -> 192.168.1.69:6767` route and its verified TLS/access-list details; made the Restic boundary explicit that the `/mnt` exclusion places Media, Game, Shared Drive, and the Backup destination outside the host backup source scope; and expanded the deferred normal-reboot automount verification from Media/Game only to all four current fstab-backed NAS automounts.
- **Evidence:** Existing 2026-09-19 read-only manual-verification audit and the already-reconciled current inventory/storage records. No additional Rotom check was required because these were cross-document consistency corrections to facts already verified in this chat.
- **Outstanding:** The normal future reboot itself remains unobserved, so automount persistence across reboot is still a deferred verification item. Other previously recorded unresolved items are unchanged.

## 2026-09-19 — Comprehensive live verification and documentation-source reconciliation

- **Files changed:** `00-Rotom-Change-Log.md`, `01-Rotom-Server-Inventory.md`, `02-Docker-Services.md`, `03-Network-and-Domains.md`, `04-NAS-and-Storage.md`, `05-Backup-and-Restore.md`, `06-Maintenance-and-Automation.md`, `07-Users-and-Permissions.md`, `08-Rotom-Directory-Tree.txt`, `Rotom-Home-Server-Guide-Maintenance.md`. `Rotom-Architecture-and-Deployment-Standard.md` was reviewed and did not require a factual change.
- **Status:** Verified / documentation update only. The verification commands were read-only; no Rotom service, Docker container, NAS export, mount, firewall rule, account, database, backup repository, or other live configuration was changed by this documentation task.
- **Changes:** Incorporated the comprehensive 2026-09-19 manual-verification audit and the follow-up inspection of `/etc/cron.d/weekly-linux-update` and `/usr/local/sbin/weekly-linux-update`. Gamarr is now documented with its active legacy proxy route `gamarr.rotom.casa -> 192.168.1.69:6767`, legacy proxy certificate ID `24`, forced SSL, no access list, and working HTTPS response; its current Docker health is supplied by the image healthcheck even though no explicit Compose `healthcheck:` directive is present. Legacy Smart Hub/Portainer/OliveTin/PalTools legacy proxy rows remain `enabled=1` in the legacy proxy database but are absent from the current generated proxy-host configuration, so they are recorded as stale/unresolved database records rather than active generated routes. Fresh host evidence reconfirmed all four NAS mounts as live NFSv3 filesystems, the Media/Game/Backup ordinary-account access boundaries, hardlink-compatible Media/Game filesystem-device pairs, current Restic/timer/status-API state, current WOL NIC configuration, the failed `casper-md5check.service`, Docker log limits, and current service/container metadata. The authoritative `/home/rotom/documentation` top level is now explicitly recorded as containing only `AGENTS.md` and `README.md`; the numbered Project Documentation files are not deployed there. The current Available Sources membership is also reconciled to eleven files: the nine-file Core Numbered Reference Set plus `Rotom-Architecture-and-Deployment-Standard.md` and `Rotom-Home-Server-Guide-Maintenance.md`.
- **Evidence:** User-supplied `rotom-manual-verification.txt` from the 2026-09-19 read-only audit; follow-up output showing `/etc/cron.d/weekly-linux-update:3:0 4 * * 0 root /usr/local/sbin/weekly-linux-update`; and direct read of the update script confirming `apt-get update`, `apt-get -y upgrade`, `apt-get -y autoremove`, `apt-get -y autoclean`, logging to `/var/log/weekly-linux-update.log`, and reboot only when `/var/run/reboot-required` exists.
- **Outstanding:** UniFi control-plane implementation, final automount persistence through a normal future reboot, qBittorrent live-runtime NFS-loss behavior, full bare-metal disaster recovery, full end-to-end Palworld recovery, Backup/Game share permission persistence across a future UNAS/UniFi Drive restart/update, a future natural Let's Encrypt renewal, end-to-end alert delivery, end-to-end Wake-on-LAN, intended `jaredwines.com` state, exact intended public exposure for broad UFW/Docker-published services, current Arcane per-project qBittorrent update/auto-heal treatment, and VPN credential rotation after prior chat exposure remain unverified. Never expose VPN credential values while verifying rotation.

## 2026-09-19 — Correct Game NAS Docker dependency summary

- **Files changed:** `00-Rotom-Change-Log.md`, `03-Network-and-Domains.md`.
- **Status:** Documentation correction only; no live Rotom, Docker, NAS, network, or service change.
- **Changes:** Corrected the remaining stale Network Dependencies sentence that said no Docker workload depended on `/mnt/nas-game`. The current summary now records that qBittorrentVPN uses the Media and Game torrent trees, Gamarr uses the full Game share, and Docker as a whole remains independent of NAS availability.
- **Evidence:** Existing verified 2026-09-19 deployment documentation for central qBittorrentVPN and Gamarr, including the current Game NAS bind mounts and service-storage model.
- **Outstanding:** No new technical gap. Existing deferred checks remain unchanged.


## 2026-09-19 — Final cross-document current-state reconciliation

- **Files changed:** `00-Rotom-Change-Log.md`, `02-Docker-Services.md`, `03-Network-and-Domains.md`, `04-NAS-and-Storage.md`, `05-Backup-and-Restore.md`.
- **Status:** Documentation correction only; no live Rotom, Docker, NAS, network, backup, Palworld, or service change.
- **Changes:** Reconciled four remaining historical/current-state wording issues. The Prowlarr migration section now notes that the later full Docker-network audit resolved its initially uncaptured subnet/gateway; the Shared Drive section now treats the earlier directory-only observation as historical and records the later verified active NFSv3 automount; the NAS/storage Scope now explicitly includes `/mnt/nas-shared-drive`; and the Palworld recovery wording now distinguishes the successful representative `Level.sav` restore from the still-untested full end-to-end Palworld service/world recovery rehearsal.
- **Evidence:** Consistency review against the final 2026-09-19 evidence already recorded in the documentation set: `prowlarr_default` `172.22.0.0/16` with gateway `172.22.0.1` and Prowlarr `172.22.0.2`; active `/mnt/nas-shared-drive` NFSv3 automount; and successful isolated restoration of both current Palworld `Level.sav` files from Restic.
- **Outstanding:** No new technical gap. Existing deferred checks remain unchanged: normal post-change automount persistence through a future reboot, controlled qBittorrent live-NFS-loss behavior, full disaster-recovery and end-to-end Palworld recovery rehearsals, UNAS permission persistence after restart/update, UniFi router-side verification, observation of a future normal certificate renewal, end-to-end WOL/alert delivery, and the intended state of `jaredwines.com`.


## 2026-09-19 — Final deferred-test and storage-summary cleanup

- **Files changed:** `00-Rotom-Change-Log.md`, `02-Docker-Services.md`, `04-NAS-and-Storage.md`, `06-Maintenance-and-Automation.md`.
- **Status:** Documentation correction only; no live Rotom, Docker, NAS, network, certificate, backup, or service change.
- **Changes:** Marked the 2026-09-15 Docker container count/status as historical and explicitly superseded by the 2026-09-19 consolidated audit; added the verified `/mnt/nas-shared-drive` NFSv3 automount to the storage overview table; changed certificate follow-up from a forced renewal test to observing the next normal renewal unless troubleshooting requires intervention; and removed the unnecessary instruction to repeat the already-verified qBittorrent missing-sentinel startup test during future reboot validation.
- **Evidence:** Consistency review against the current 2026-09-19 documentation set and its already-recorded final verification evidence: 16 running containers plus exited `jaredwines.com`, Shared Drive active as an fstab-backed NFSv3 automount, qBittorrent missing-sentinel startup/recreation failure already verified, and the currently served Let's Encrypt certificate verified valid while a future natural renewal remains unobserved.
- **Outstanding:** Genuine deferred checks are unchanged: normal post-change reboot persistence of the final automount configuration, controlled qBittorrent behavior during live NFS loss, full disaster-recovery/Palworld restore rehearsals, UNAS permission persistence after restart/update, UniFi router-side verification, observation of a future normal certificate renewal, end-to-end WOL/alert delivery, and the intended state of `jaredwines.com`.


## 2026-09-19 — Final consistency cleanup of revised documentation set

- **Files changed:** `00-Rotom-Change-Log.md`, `02-Docker-Services.md`, `04-NAS-and-Storage.md`, `05-Backup-and-Restore.md`, `06-Maintenance-and-Automation.md`.
- **Status:** Documentation correction only; no live Rotom, Docker, NAS, network, backup, account, or service change.
- **Changes:** Removed the last stale current-state wording found during review of the revised source set. The Docker inventory now treats blank-port interpretation as a resolved caveat rather than an open verification item; NAS/storage now records Jared's final verified absence from media GID `5000`; backup migration notes now acknowledge that current snapshot `f0d51eaa` path-verifies Prowlarr, qBittorrentVPN, and Gamarr after the earlier migration-time gaps; and maintenance wording now clearly separates the original 2026-09-18 backup-protection checkpoint from the later 2026-09-19 current access matrix, snapshot verification, and successful timer-triggered backup run.
- **Evidence:** Consistency review of the current 10-file source set against the final 2026-09-19 verification evidence already recorded in these documents, including final `id`/group checks, current Compose/network reconciliation, snapshot `f0d51eaa`, and the latest successful scheduled backup service result.
- **Outstanding:** No new technical gap. Existing deferred operational tests remain unchanged: post-change reboot persistence, controlled qBittorrent live-NFS-loss behavior, full disaster-recovery/Palworld restore rehearsals, UNAS permission persistence after restart/update, UniFi router-side verification, future certificate renewal, end-to-end WOL/alert delivery, and the intended state of `jaredwines.com`.

## 2026-09-19 — Reconcile stale carry-forward wording after final verification

- **Files changed:** `00-Rotom-Change-Log.md`, `01-Rotom-Server-Inventory.md`, `02-Docker-Services.md`, `03-Network-and-Domains.md`, `05-Backup-and-Restore.md`, `06-Maintenance-and-Automation.md`, `08-Rotom-Directory-Tree.txt`.
- **Status:** Documentation correction only; no live Rotom, Docker, NAS, network, backup, or account change.
- **Changes:** Removed stale current-state wording that survived the final 2026-09-19 verification update. The inventory now records Jared's verified absence from media GID `5000`; Docker and network scope text now acknowledges the later full Compose/network reconciliation; backup coverage rows now mark Prowlarr, qBittorrentVPN, and Gamarr as path-verified in snapshot `f0d51eaa`; scheduled backup wording now records the successful timer-triggered run under backup-root mode `0700`; the historical September 18 backup section is explicitly superseded where later evidence applies; maintenance now distinguishes the successful representative isolated Restic restore from still-untested full-system and full Palworld recovery; and the directory tree notes the later Prowlarr snapshot verification while retaining rollback-source retirement as deferred.
- **Evidence:** Consistency review against the final 2026-09-19 verification evidence already recorded in the immediately following change-log entry, including final `id`/group checks, the full Docker-network/Compose audit, timer/service output, snapshot `f0d51eaa` path verification, `restic check --read-data`, and the isolated representative restore.
- **Outstanding:** No new technical gap created by this correction. Existing genuine deferred checks remain as recorded in the final verification entry: post-change reboot persistence, controlled qBittorrent live-NFS-loss behavior, full disaster-recovery/Palworld restore rehearsals, UNAS permission persistence after restart/update, UniFi router-side verification, future certificate renewal, end-to-end WOL/alert delivery, and the intended state of `jaredwines.com`.

## 2026-09-19 — Consolidate final Rotom verification audit and recovery evidence

- **Files changed:** `00-Rotom-Change-Log.md`, `01-Rotom-Server-Inventory.md`, `02-Docker-Services.md`, `03-Network-and-Domains.md`, `04-NAS-and-Storage.md`, `05-Backup-and-Restore.md`, `06-Maintenance-and-Automation.md`, `07-Users-and-Permissions.md`, `08-Rotom-Directory-Tree.txt`, `Rotom-Architecture-and-Deployment-Standard.md`.
- **Status:** Verified / documentation update only. The audit commands were read-only except for an isolated Restic restore under `/tmp`, which was deleted after verification; no running-service configuration was changed, no container was restarted, no NFS filesystem was unmounted, and no Restic snapshot was created/forgotten/pruned by the verification work.
- **Changes:** Reconciled the final 2026-09-19 read-only audits across hardware, Docker, networking, NAS, identities, Jellyfin GPU capability, Arcane, qBittorrentVPN, retired reverse proxy, Restic, Wake-on-LAN, and current backup protection. Hardware is now recorded as a Wortmann_AG `1009664;1400107` / PC-MICRO system using an Intel `NUC8BEB` motherboard with Core i5-8259U and Iris Plus 655. Refreshed the complete live Docker bridge/subnet map and corrected Homepage/Glances runtime addresses. Verified `/mnt/nas-shared-drive` as an active NFSv3 automount, Jared's final absence from media GID 5000, current `game` denial on the backup share, qBittorrent NAS sentinels, Sonarr/Radarr root folders, Jellyfin process/device access, QSV/VAAPI functional encode capability, the current legacy proxy wildcard certificate, the corrected Homepage backup-status UFW rule/listener, Wake-on-LAN magic-packet configuration, and current `jaredwines.com` Compose/container state. Arcane stale project records are now directly verified in `arcane.db`; Arcane has no notification-provider records. Restic path coverage was verified in current snapshot `f0d51eaa`; `restic check --read-data` read all 933 packs across 19 snapshots with no errors, and an isolated representative restore successfully recovered both Palworld `Level.sav` files plus Home Assistant and service configuration files before the 125 MiB scratch tree was deleted.
- **Important current-state findings:** Jellyfin's Intel GPU path and both QSV and VAAPI encode paths are functional, but Jellyfin application configuration currently has `HardwareAccelerationType=none`; hardware acceleration capability is verified but application use is disabled. `jaredwines.com` has a present Compose file and an exited container with exit code 0; whether it should be running is an administrator decision. qBittorrent's Media/Game sentinels are present as directories mode `2555`, UID `997`, with GIDs `5000` and `5001` respectively; an earlier unprivileged `test -e` false-negative demonstrated that existence checks through inaccessible parent directories must be repeated with a sufficiently privileged identity before declaring a path missing.
- **Evidence:** Supplied 2026-09-19 command output: `hostnamectl`/`dmidecode`/`lspci`; complete `docker network inspect` and Compose-label audit; `id`/`getent`; `findmnt`/systemd automount/showmount; Docker mounts and WireGuard; UFW and listener checks; read-only Sonarr/Radarr SQLite root-folder queries; Jellyfin process/GPU/FFmpeg tests with `QSV_TEST=PASS` and `VAAPI_TEST=PASS`; read-only Arcane SQLite inspection; TLS inspection; `restic check` and `restic check --read-data`; isolated Restic restore; current backup-share access matrix; `ethtool`; and root-level sentinel `stat`.
- **Outstanding:** Observe the current Media/Game automount configuration through a normal future Rotom reboot; test qBittorrent behavior during live NFS loss only in a controlled maintenance window; perform a full end-to-end Palworld server restore rehearsal and broader disaster-recovery rehearsal; verify backup-share mode persistence after a future UNAS/UniFi Drive restart/update; inspect UniFi DHCP reservation/VLAN/WAN-forward/router-firewall/local-DNS implementation; observe a real future Let's Encrypt renewal; configure/test an alert destination if desired; perform an end-to-end Wake-on-LAN delivery test; and decide whether `jaredwines.com` is intentionally stopped.

## 2026-09-19 — Correct Game NAS Docker-dependency wording

- **Files changed:** `00-Rotom-Change-Log.md`, `06-Maintenance-and-Automation.md`.
- **Status:** Documentation correction only; no live Rotom, Docker, NAS, account, mount, or service change.
- **Changes:** Corrected a stale sentence that said no Docker service depended on `/mnt/nas-game`. The current state is that central qBittorrentVPN bind-mounts `/mnt/nas-game/torrents`, Gamarr bind-mounts the full `/mnt/nas-game` tree at `/game`, and Palworld remains local under `/home/game`. The corrected paragraph also points to qBittorrent's verified NAS startup fail-closed bind/sentinel protection and retains the existing warning that host Restic excludes `/mnt`.
- **Evidence:** Documentation consistency review against the completed 2026-09-19 central qBittorrentVPN/Gamarr deployment already recorded in `02-Docker-Services.md`, `04-NAS-and-Storage.md`, and the preceding change-log entry. No new live command was run for this wording-only correction.
- **Outstanding:** Existing migration follow-up is unchanged: current Restic path-level verification for qBittorrentVPN/Gamarr/Prowlarr remains advisable; the specific Arcane qBittorrent project/update state remains uncaptured; VPN credential rotation after chat exposure was recommended but not verified; and no live runtime-NFS-loss watchdog test was performed.

## 2026-09-19 — Complete central qBittorrentVPN and Gamarr deployment

- **Files changed:** `00-Rotom-Change-Log.md`, `01-Rotom-Server-Inventory.md`, `02-Docker-Services.md`, `03-Network-and-Domains.md`, `04-NAS-and-Storage.md`, `05-Backup-and-Restore.md`, `06-Maintenance-and-Automation.md`, `07-Users-and-Permissions.md`, `08-Rotom-Directory-Tree.txt`, `Rotom-Architecture-and-Deployment-Standard.md`.
- **Status:** Implemented and verified for the functional deployment; documentation records remaining backup/security follow-up separately.
- **Changes:** Moved the active qBittorrentVPN project from `/home/media/docker/qbittorrentvpn` to `/home/rotom/docker/qbittorrentvpn`, changed its application identity from `127:5000` to `997:5000`, retained `UMASK=002`, port `8080`, ProtonVPN/WireGuard, and the existing local `/config` state, and changed the Media container path model from `/data` to `/media`. Sonarr and Radarr now mount `/mnt/nas-media` at `/media`; qBittorrent mounts only `/mnt/nas-media/torrents` at `/media/torrents` plus `/mnt/nas-game/torrents` at `/game/torrents`. Game torrent directories are `997:5001` mode `2775`. Added qBittorrent categories for Movies, Shows, and Games using the corresponding Media/Game completed and incomplete paths. Installed Gamarr at `/home/game/docker/gamarr` using `ghcr.io/gamarr-app/gamarr:latest`, `PUID=995`, `PGID=5001`, port `6767`, local `/config`, and `/mnt/nas-game -> /game`. Created the Game library/torrent layout under `/mnt/nas-game`, verified hardlink support, and verified the Gamarr → Prowlarr → qBittorrent → Game NAS → Gamarr import workflow with continued seeding. Added NAS startup fail-closed guards to qBittorrent using long bind syntax with `create_host_path: false` plus NAS-resident read-only sentinel directories at `/mnt/nas-media/.rotom-qbt-nas-ready` and `/mnt/nas-game/.rotom-qbt-nas-ready`; startup failed as intended when either sentinel was temporarily absent. VPN credentials were moved out of `compose.yaml` into `/home/rotom/docker/qbittorrentvpn/.env`, mode `0600`, and the stale pre-guard Compose copy that still contained credential variables was deleted. The old `/home/media/docker/qbittorrentvpn` rollback tree was also deleted after the user accepted the migration.
- **Evidence:** Docker inspection verified the final qBittorrent working directory, `PUID=997`, `PGID=5000`, `UMASK=002`, config bind, Media/Game torrent binds, and read-only sentinel binds. Disposable writes produced `997:5000` on Media and `997:5001` on Game. WireGuard showed an active `wg0` handshake and VPN egress; an earlier deliberate `wg0`-down test blocked Internet egress, verifying the VPN kill switch. Both missing-sentinel tests failed container creation with `bind source path does not exist`, and qBittorrent restarted normally after restoration. `findmnt -M`, `stat -f`, and `/proc/mounts` verified both Media and Game are active NFSv3 filesystems from `192.168.1.70`. Gamarr was verified listening on `6767`, using `/game`, writing as `995:5001`, querying Prowlarr through Torznab, handing a release to qBittorrent, importing to the Game library, hardlinking in the final commissioning test, and leaving the torrent available for seeding. The user subsequently confirmed the completed guide and that everything was working.
- **Important deviations/lessons:** The user intentionally cleared the existing qBittorrent torrent/download queue during the container-path rename, so historical torrents were not preserved through the final path migration. Gamarr appends `/api` to its Torznab URL; the working Prowlarr base is `http://192.168.1.69:9696/2`, not a value already ending in `/api`. Container-side account names can differ from host names; numeric UID/GID values are authoritative for NFS ownership. Hardlinks share inode metadata, so ownership changes through one pathname affect every hardlink to that inode.
- **Backup/cleanup:** The user deleted `/home/media/docker/qbittorrentvpn` before a fresh post-migration Restic path verification. The latest snapshot explicitly listed in this chat is automatic snapshot `02330a5e` from `2026-09-19 04:23:30 PDT`; its contents were not successfully queried because the first `restic ls` attempt used the literal placeholder `SNAPSHOT_ID`. Do not claim that snapshot contains the final qBittorrent/Gamarr state until checked. The Prowlarr rollback tree remains separately documented.
- **Outstanding:** A fresh Restic snapshot/path-level verification for `/home/rotom/docker/qbittorrentvpn`, `/home/game/docker/gamarr`, and preferably `/home/rotom/docker/prowlarr` is still advisable. The specific Arcane project/update treatment for the newly moved qBittorrent project was not separately captured. VPN credential rotation was recommended after credentials were exposed in chat, but completion was not verified; never record credential values in project documentation. A full live-NAS runtime-loss test while qBittorrent is already running was not performed; the verified protection is the container startup/recreation fail-closed path.

## 2026-09-19 — Migrate Prowlarr from media to rotom ownership

- **Files changed:** `00-Rotom-Change-Log.md`, `01-Rotom-Server-Inventory.md`, `02-Docker-Services.md`, `03-Network-and-Domains.md`, `04-NAS-and-Storage.md`, `05-Backup-and-Restore.md`, `06-Maintenance-and-Automation.md`, `07-Users-and-Permissions.md`, `08-Rotom-Directory-Tree.txt`. `Rotom-Architecture-and-Deployment-Standard.md` was reviewed and did not require a change.
- **Status:** Implemented and verified; old source retained temporarily for rollback.
- **Changes:** Migrated the active Prowlarr Compose project and persistent config/database from `/home/media/docker/prowlarr` to `/home/rotom/docker/prowlarr`. The target copy is owned `rotom:rotom`; the LinuxServer identity changed from `PUID=127` / `PGID=5000` to `PUID=997` / `PGID=986` while preserving `UMASK=002`, image, restart policy, published TCP port `9696`, reverse-proxy hostname, and the existing `/config` data. Prowlarr still has no `/mnt/nas-media` bind. The application process was verified running as `rotom:rotom`. Arcane recognizes the single current Prowlarr project under `/home/rotom/docker/prowlarr`; its UI showed auto-update enabled. The original `/home/media/docker/prowlarr` tree remains intact as the rollback source and is not the active Compose project.
- **Evidence:** Preflight captured the live Compose file, Docker metadata, source ownership/size, target absence, HTTP behavior (`302` locally and through `https://prowlarr.rotom.casa`), and unchanged Sonarr/Radarr/qBittorrentVPN/Jellyfin runtime state. Prowlarr was stopped cleanly; because Jared cannot traverse `/home/media`, the attempted direct `docker compose down` from Jared's shell could not enter the source directory, so `sudo docker stop prowlarr` was used instead. The stopped source was copied with `rsync -aHAX --numeric-ids`; `diff -qr` returned no differences before target ownership changed. The recreated container reported working directory `/home/rotom/docker/prowlarr`, config bind `/home/rotom/docker/prowlarr/config -> /config`, `PUID=997`, `PGID=986`, `UMASK=002`, and a live Prowlarr process as `rotom:rotom`. Local and proxied HTTP remained `302`; exactly one Prowlarr container was attached to `prowlarr_default`; the other media containers remained running. Prowlarr UI acceptance confirmed the existing indexers, history, Sonarr and Radarr applications, successful indexer/application tests, and no first-run or database/config corruption condition. The recreated container was observed at `172.22.0.2` on `prowlarr_default`; the network subnet/gateway were not captured by this targeted check.
- **Backup/rollback:** No new Restic/NAS backup was created by this migration guide. Both the old and new trees are beneath `/home` and therefore fall within the existing Restic include scope on a future run, but the latest verified Restic snapshot still predates this Prowlarr migration. The old media-owned source must remain until a separate retirement step. A path-only manifest `/home/jared/prowlarr-pre-migration-files.txt` was created during preparation; deletion was discussed after acceptance but was not confirmed in the supplied evidence.
- **Outstanding:** Run and verify a post-migration Restic snapshot containing `/home/rotom/docker/prowlarr` before retiring the old source if a durable recovery point is desired. Source-tree retirement and deletion of the temporary path-only manifest remain separate cleanup actions.

## 2026-09-19 — Correct final Game NFS protocol wording

- **Files changed:** `00-Rotom-Change-Log.md`, `04-NAS-and-Storage.md`.
- **Status:** Documentation correction only; no live Rotom, Docker, NAS, account, mount, or service change.
- **Changes:** Corrected the last over-broad NFS protocol sentence in `04-NAS-and-Storage.md`. The ownership/permissions section now states specifically that the **Media and Backup** mounts use NFSv3 with `sec=sys`, matching the evidence already recorded elsewhere and avoiding an unsupported claim about the permanently commissioned Game mount's negotiated NFS version.
- **Evidence:** Documentation consistency review against the verified 2026-09-19 Game commissioning output. The temporary Game mount explicitly used `vers=3`, but the permanent `findmnt` output did not capture the complete negotiated option list, so the documentation continues not to assert an unshown persistent `vers=` value. No new live command was run for this wording-only correction.
- **Outstanding:** Existing deferred checks are unchanged: observe `/mnt/nas-game` after a normal future Rotom reboot; verify Game and Backup share-root permission persistence after a future UNAS/UniFi Drive restart or reconfiguration; verify a new post-GID-migration Restic snapshot; and clean up the stale Jared Palworld `.env` identity values when separately reviewed.

## 2026-09-19 — Complete Game commissioning wording cleanup

- **Files changed:** `00-Rotom-Change-Log.md`, `04-NAS-and-Storage.md`.
- **Status:** Documentation correction only; no live Rotom, Docker, NAS, account, mount, or service change.
- **Changes:** Corrected the two remaining stale two-mount phrases in `04-NAS-and-Storage.md`. The Backup mount section now says specifically that the **Media and Backup** mounts use NFSv3 and `sec=sys`, avoiding an implication that Game was part of that older two-mount observation. The startup/dependency section now states that `docker.service` has no global `RequiresMountsFor=` dependency on **any NAS path** and is not globally coupled to NAS availability. This completes the two-mount wording cleanup described in the earlier 2026-09-19 documentation-correction entry.
- **Evidence:** Documentation consistency review against the already verified 2026-09-19 Game commissioning state. No new live command was run for this wording-only correction.
- **Outstanding:** Existing deferred checks are unchanged: observe `/mnt/nas-game` after a normal future Rotom reboot; verify Game and Backup share-root permission persistence after a future UNAS/UniFi Drive restart or reconfiguration; verify a new post-GID-migration Restic snapshot; and clean up the stale Jared Palworld `.env` identity values when separately reviewed.

## 2026-09-19 — Correct post-Game-commissioning documentation inconsistencies

- **Files changed:** `00-Rotom-Change-Log.md`, `01-Rotom-Server-Inventory.md`, `02-Docker-Services.md`, `03-Network-and-Domains.md`, `04-NAS-and-Storage.md`, `06-Maintenance-and-Automation.md`, `07-Users-and-Permissions.md`. `05-Backup-and-Restore.md`, `08-Rotom-Directory-Tree.txt`, and `Rotom-Architecture-and-Deployment-Standard.md` were reviewed and did not require changes.
- **Status:** Documentation correction only; no live Rotom, Docker, NAS, account, mount, or service change.
- **Changes:** Corrected the stale current-account row in `07-Users-and-Permissions.md` from `game` `995:985` to the verified current `995:5001`; added `/mnt/nas-game` to the front-page storage table in `01-Rotom-Server-Inventory.md`; refreshed the 2026-09-19 metadata/source notes in `02-Docker-Services.md` and `03-Network-and-Domains.md`; added `/mnt/nas-game` to the generated NFS mount/automount summary in `06-Maintenance-and-Automation.md`; and replaced stale two-mount wording in `04-NAS-and-Storage.md` with wording that covers all current NAS mounts. Historical `995:985` and `/mnt/nas-game-server` references remain where they explicitly describe earlier verified or proposed state.
- **Evidence:** Consistency review against the already supplied 2026-09-19 acceptance output: `id game` verified UID `995`, primary GID `5001`, and Docker supplementary GID `984`; both Palworld containers were healthy with explicit `PUID=995` / `PGID=5001`; `/etc/fstab` contained the exact Game export at `/mnt/nas-game`; `mnt-nas\x2dgame.automount` was active; the mounted Game share remained `988:5001` mode `2770`; and the service-user/negative access matrix passed. No new live command was run for this documentation-only correction.
- **Outstanding:** Existing deferred checks are unchanged: observe `/mnt/nas-game` after a normal future Rotom reboot; verify Game and Backup share-root permission persistence after a future UNAS/UniFi Drive restart or reconfiguration; verify a new post-GID-migration Restic snapshot; and clean up the stale Jared Palworld `.env` identity values when separately reviewed.

## 2026-09-19 — Commission dedicated Game NFS mount and migrate game service GID to 5001

- **Files changed:** `00-Rotom-Change-Log.md`, `01-Rotom-Server-Inventory.md`, `02-Docker-Services.md`, `03-Network-and-Domains.md`, `04-NAS-and-Storage.md`, `05-Backup-and-Restore.md`, `06-Maintenance-and-Automation.md`, `07-Users-and-Permissions.md`, `08-Rotom-Directory-Tree.txt`. `Rotom-Architecture-and-Deployment-Standard.md` was reviewed and did not require a change.
- **Status:** Implemented and verified on Rotom; normal post-change reboot persistence remains deferred.
- **Changes:** Migrated the existing `game` service group from GID `985` to dedicated primary GID `5001` while preserving UID `995` and `/home/game`. Targeted group ownership beneath `/home/game` was migrated from `985` to `5001`; Docker/containerd internal overlay objects under `/var/lib/containerd` were deliberately left untouched. Both Palworld Compose files were changed from `PUID=995` / `PGID=985` to `PUID=995` / `PGID=5001`, validated, and recreated against the same existing data trees. Commissioned the UniFi `Game` NFS share at `/mnt/nas-game`, changed only the Game share root from numeric `988:988` mode `0770` to `988:5001` mode `2770`, and added the verified Game export to `/etc/fstab` with the existing `_netdev,nofail,x-systemd.automount,x-systemd.device-timeout=30s` pattern. No game library directories or application data were moved to NAS.
- **Evidence:** Preflight confirmed `game` as `995:985`, GID `5001` unused on Rotom, the exact `Game/.data` export advertised to `rotom.casa`, and `/mnt/nas-game` absent from `fstab`. The temporary NFS mount exposed the new share as `988:988` mode `0770`; `game` was denied while Jared had access through the old group path. Before the GID change, 10,732 objects under `/home/game` carried GID `985`; the targeted migration left zero GID-985 objects under `/home/game`, while 1,014 old-GID objects outside the home were confined to `/var/lib/containerd` and were not modified. A stopped-state SHA-256 manifest covered 234 Palworld `.sav` files; the post-recreation manifest compared with no differences. Both Palworld containers became healthy with live `PUID=995` / `PGID=5001` and processes resolving as `game:game`. The Game share then verified as `988:5001` mode `2770`; `game` passed read/write/traverse, `jared`, `fran`, `media`, `rotom`, `smart-home`, and `web-host` all failed read/write/traverse, and a disposable file was created as `995:5001` mode `0664` and removed. `findmnt --verify --verbose` returned 0 parse errors and 0 errors; after `systemctl daemon-reload`, `mnt-nas\x2dgame.automount` was active and the permanent NFS mount resolved to the exact Game export.
- **Outstanding:** A normal future Rotom reboot has not yet been observed to re-establish `/mnt/nas-game`; no deliberate NAS-outage test was performed. No new post-GID-migration Restic snapshot was supplied or verified in this chat. The Jared Palworld `.env` still contains stale `PUID=1003` / `PGID=1003` values, but the current Compose files use explicit `995:5001` values; treat the `.env` entries as cleanup debt rather than current runtime identity.

## 2026-09-19 — Expand legacy documentation set to all Available Sources

- **Files changed:** `00-Rotom-Change-Log.md`, `01-Rotom-Server-Inventory.md`, `06-Maintenance-and-Automation.md`, `Rotom-Architecture-and-Deployment-Standard.md`.
- **Status:** Documentation policy only; no live Rotom change.
- **Changes:** Redefined **legacy documentation set** as every file intentionally kept in this project's Available Sources, regardless of filename, extension, format, document type, or purpose. The numbered `00`–`08` files are now the **Core Numbered Reference Set** within the larger documentation set. The canonical request **“Update the legacy documentation set using everything we changed, verified, and learned in this chat.”** now means review every Available Sources file, update only affected files, preserve unaffected files, record substantive changes in this log, return the complete current documentation set, and create one ZIP containing every current legacy documentation set file. The workflow explicitly preserves existing filenames, includes non-Markdown files, omits checksum/packaging extras unless requested, and keeps Mac-folder, Available Sources, browser, server-deployment, and live-service changes manual unless separately authorized.
- **Evidence:** User policy decision recorded on 2026-09-19. The Project-backed Available Sources set was verified during this update as exactly ten current files: the nine-file Core Numbered Reference Set (`00`–`08`) plus `Rotom-Architecture-and-Deployment-Standard.md`.
- **Outstanding:** Jared must manually replace the revised Available Sources/Mac-folder copies as desired. This policy update does not deploy files to `/home/rotom/documentation` or modify live Rotom state.

## 2026-09-18 — Refine the architecture and deployment standard from verified migration lessons

- **Files changed:** `00-Rotom-Change-Log.md`, `Rotom-Architecture-and-Deployment-Standard.md`.
- **Status:** Documentation policy only; no live Rotom change.
- **Changes:** Added durable guidance from the completed Palworld `game-server` → `game` migration: preserve numeric UID/GID during pure account renames unless the identity itself is changing; verify numeric ownership before using recursive ownership changes; separate independent identity, GID, storage, and NAS migrations; verify critical persistent data before restarting writers after path or identity changes; distinguish active old-path references from historical evidence; and treat backup retention/prune behavior as part of rollback design rather than assuming a manually created snapshot will remain available. The standard also clarifies that temporary migration manifests may be removed after acceptance when they are no longer required for rollback, while application backups and repository-managed backup data remain governed by their normal retention policies.
- **Evidence:** The verified 2026-09-18 Palworld account/home migration preserved UID/GID `995:985`, required no recursive `chown`, passed before/after save-integrity checks, separated the account rename from the still-proposed GID `5001` and `/mnt/nas-game-server` work, distinguished active configuration from historical old-name records, and showed that the later full Restic run removed stopped-state snapshot `53c989ec` under the normal retention policy after creating post-migration snapshot `0d64ab6d`.
- **Outstanding:** None. The numbered state documents `01`–`08` are unchanged by this methodology-only update.

## 2026-09-18 — Rename Palworld service account from game-server to game

- **Files changed:** `00-Rotom-Change-Log.md`, `01-Rotom-Server-Inventory.md`, `02-Docker-Services.md`, `03-Network-and-Domains.md`, `04-NAS-and-Storage.md`, `05-Backup-and-Restore.md`, `06-Maintenance-and-Automation.md`, `07-Users-and-Permissions.md`, `08-Rotom-Directory-Tree.txt`.
- **Status:** Implemented and verified. The proposed GID `5001` and `/mnt/nas-game-server` work remains separate and not deployed.
- **Changes:** Renamed the Palworld service group from `game-server` to `game` while preserving GID `985`, renamed the service user from `game-server` to `game` while preserving UID `995`, and moved the canonical home from `/home/game-server` to `/home/game`. Both Palworld Compose projects now run from `/home/game/docker/...`; no recursive ownership change was needed because numeric ownership stayed `995:985`. The Compose files themselves did not need path edits because each uses the relative bind `.:/palworld`. The active game-account AI assistant project entry was updated to the new Jared Palworld path. Migration-only temporary manifests and the temporary pre-edit AI assistant config copy were removed after verification; Palworld application backups and Restic data were retained.
- **Evidence:** Preflight verified `game-server` as `995:985`, no target `game` account/group or `/home/game`, both healthy Palworld containers, both live `/home/game-server/... -> /palworld` binds, no UID/GID ownership exceptions, no host configuration references in the inspected systemd/cron/sudo/local-script paths, and readable application archives containing `Level.sav` plus player saves. With both containers stopped, SHA-256 manifests covered 140 Jared `.sav` files and 112 Fran `.sav` files; after the account/home move both manifest comparisons were byte-for-byte identical. Post-migration checks verified `game:x:995:985::/home/game:/usr/bin/zsh`, group `game:x:985`, Docker group membership, absence of the old passwd/group names and `/home/game-server`, no ownership exceptions, Compose validation, new bind mounts and Compose working/config paths under `/home/game`, runtime processes as `game` UID/GID `995:985`, both containers healthy, and unchanged world IDs `DB40338954B844C28CEA21471A392F98` (Jared) and `396F5898378F4E9CAE89461F403653D9` (Fran). Active old-name checks were clean after updating `/home/game/.former-ai/config.toml`; historical shell/AI assistant cache records were intentionally not rewritten.
- **Backup evidence:** A stopped-state Rotom snapshot `53c989ec` existed at `2026-09-18 23:00:33 PDT`. The post-migration `backup-to-nas` run created snapshot `0d64ab6d` at `2026-09-18 23:08:43 PDT`, completed normal `7 daily / 4 weekly / 12 monthly` retention and prune, and removed the redundant same-day `53c989ec` snapshot. Snapshot `0d64ab6d` explicitly contains both current `/home/game/.../Level.sav` files. This demonstrates that manual full backups are subject to the same retention policy and may not remain as separate same-day rollback points.
- **Outstanding:** No migration-specific verification remains. Existing unrelated deferred checks remain unchanged, including the next timer-triggered backup under backup-root mode `0700`, persistence of the direct UNAS mode across a future NAS/Drive restart or reconfiguration, the final Jared media-group listing, restore rehearsals, and the firewall/status-API recheck.

## 2026-09-18 — Protect the UNAS backup share from ordinary access

- **Files changed:** `00-Rotom-Change-Log.md`, `01-Rotom-Server-Inventory.md`, `02-Docker-Services.md`, `03-Network-and-Domains.md`, `04-NAS-and-Storage.md`, `05-Backup-and-Restore.md`, `06-Maintenance-and-Automation.md`, `07-Users-and-Permissions.md`, `08-Rotom-Directory-Tree.txt`.
- **Status:** Implemented and verified; deferred timer, persistence, and firewall/status-API checks remain.
- **Changes:** Removed Glances' read-only `/mnt/nas-rotom-backup` bind and recreated the shared Homepage/Glances Compose project successfully. Changed only the UNAS backup-share root mode from `0770` to `0700`, preserving numeric ownership `988:988`, the NFSv3 export, Restic repository contents, backup scripts, timer, retention, and service identities. The resulting ordinary-filesystem policy denies direct read/write/traverse access to `jared`, `fran`, `rotom`, `media`, `game-server`, `smart-home`, and `web-host`, while the root-run backup retains access through the backup export's verified `no_root_squash` behavior. This remains an accident-prevention boundary, not a hard boundary against administrators with sudo or Docker-daemon control.
- **Evidence:** Supplied live output verified UNAS `rpc.mountd --manage-gids`; UID `1000` resolving to `jwines760` with primary GID `988` and supplementary GID `987`; the backup export using `no_root_squash,no_all_squash`; Btrfs mounted `noacl`; the share root changing from `988:988` mode `0770` to `988:988` mode `0700`; all seven ordinary accounts denied; root read/write/traverse access to both the mount root and `rotom-restic-backup`; Jared and Fran each completing `backup-to-nas`; snapshots `d22fbd7a` and then `ed244f4e` being created with retention/prune succeeding; `unas-backup.timer` enabled and active/waiting with the last service result successful; Glances running without the backup bind; and Homepage returning HTTP 200 both locally with the intended Host header and through `https://rotom.casa`. The live Homepage Docker network was also reverified as `172.24.0.0/16` with Homepage at `172.24.0.2`; this makes the older `172.18.0.0/16` network record stale and warrants a targeted firewall/status-API recheck.
- **Outstanding:** The next timer-triggered backup after the `0700` change has not yet been observed. Persistence of the direct UNAS share-root mode across a future UNAS reboot, UniFi Drive restart/update, or share reconfiguration is also unverified. Because the current Homepage network is `172.24.0.0/16` while the older audit recorded a UFW rule for backup-status API port 8787 from `172.18.0.0/16`, verify that rule and the Homepage backup-status path before treating the older firewall record as current.

## 2026-09-18 — Reconcile network and NAS documentation after backup-protection review

- **Files changed:** `00-Rotom-Change-Log.md`, `03-Network-and-Domains.md`, `04-NAS-and-Storage.md`.
- **Status:** Documentation correction only; no live Rotom or UNAS change.
- **Changes:** Marked the September 14 Arcane `172.24.0.0/16` subnet/IP and Homepage/Glances `172.18.0.x` DNAT destinations as historical rather than current because the live Homepage network was reverified on 2026-09-18 as `172.24.0.0/16`. Updated the NAS export history so the older `Shared_NAS` name is explicitly historical and the live 2026-09-18 `Shared_Drive` advertisement is current. Replaced the stale statement that the complete `unas-backup.service` was uninspected with the live verified root-run unit details from the protection work.
- **Evidence:** Documentation consistency review against the supplied 2026-09-18 Docker/network, `showmount`, and `systemctl cat unas-backup.service` output.
- **Outstanding:** Re-read the current full Docker network/NAT/firewall state to establish Arcane's present bridge allocation and confirm the backup-status API path; the older full-network audit remains historical where not separately refreshed.

## 2026-09-18 — Clean up documentation structure and companion-standard indexing

- **Files changed:** `00-Rotom-Change-Log.md`, `01-Rotom-Server-Inventory.md`, `Rotom-Architecture-and-Deployment-Standard.md`.
- **Status:** Documentation only; structure and indexing cleanup.
- **Changes:** Moved the two earlier Available Sources policy entries into the `Change history` section without changing their historical wording. Kept the numbered `00`–`08` files as the core legacy documentation set, added the Architecture and Deployment Standard to the server inventory as a maintained companion standard, and changed the standard's header so it no longer implies membership in the numbered set.
- **Evidence:** Documentation consistency review and user approval recorded on 2026-09-18.
- **Outstanding:** Jared must manually replace these three files in `/Users/jared/Documents/ChatGPT/Rotom-Home-Server` and in Available Sources. No live Rotom change is authorized or required.

## 2026-09-16 — Use manual Available Sources uploads

- **Files changed:** `00-Rotom-Change-Log.md`, `01-Rotom-Server-Inventory.md`.
- **Status:** Documentation policy.
- **Changes:** Restored the verified-replacement-file fallback and recorded that Jared will handle manual Available Sources uploads. AI assistant must not open or control a browser to synchronize Available Sources. Direct synchronization is allowed only if the project controls become accessible without browser automation; otherwise AI assistant provides verified replacement files and clearly states that manual upload is still needed.
- **Evidence:** User decision recorded on 2026-09-16.
- **Outstanding:** The updated `00` and `01` files require manual upload to Available Sources.

## 2026-09-16 — Restore the Available Sources fallback

- **Files changed:** `00-Rotom-Change-Log.md`, `01-Rotom-Server-Inventory.md`.
- **Status:** Documentation policy.
- **Changes:** Restored the standing rule that AI assistant synchronizes matching files to Available Sources when the ChatGPT project controls are accessible. If those controls are unavailable, AI assistant provides verified replacement files and clearly states that manual upload is still needed. Chrome's `ChatGPT` profile remains the preferred browser for synchronization.
- **Evidence:** User decision recorded on 2026-09-16.
- **Outstanding:** None.


## 2026-09-18 — Standardize the documentation-update request

- **Files changed:** `00-Rotom-Change-Log.md`, `01-Rotom-Server-Inventory.md`, `06-Maintenance-and-Automation.md`.
- **Status:** Documentation only; current workflow policy.
- **Changes:** Adopted **“Update the legacy documentation set using everything we changed, verified, and learned in this chat.”** as the canonical standing request for completing a Rotom documentation update from the current chat. The request updates only affected files in the maintained `00`–`08` set, records substantive changes in this change log, and produces verified replacement files using the existing filenames. Jared continues to manually replace both the Mac-folder copies and the matching Available Sources files.
- **Evidence:** User decision recorded on 2026-09-18.
- **Outstanding:** Jared must manually replace these three updated files in `/Users/jared/Documents/ChatGPT/Rotom-Home-Server` and in Available Sources. Do not mark either destination complete until Jared confirms it.


## 2026-09-16 — Make Mac documentation replacement manual

- **Files changed:** `00-Rotom-Change-Log.md`, `01-Rotom-Server-Inventory.md`, `06-Maintenance-and-Automation.md`.
- **Status:** Documentation only; current workflow policy.
- **Changes:** Removed automatic replacement of files in `/Users/jared/Documents/ChatGPT/Rotom-Home-Server` from the standing documentation-update instruction. ChatGPT now prepares verified replacement files only. Jared manually replaces both the matching Mac-folder files and the matching Available Sources files. Earlier entries describing automatic or conditional synchronization are retained as history and are superseded by this entry.
- **Evidence:** User decision recorded on 2026-09-16.
- **Outstanding:** After this update, Jared must manually replace these three files in the Mac documentation folder and Available Sources. Do not mark either destination complete until Jared confirms it.


## 2026-09-16 — Retire the ChatGPT browser workflow

- **Files changed:** `00-Rotom-Change-Log.md`, `01-Rotom-Server-Inventory.md`, `06-Maintenance-and-Automation.md`.
- **Status:** Documentation only; current workflow policy.
- **Changes:** Removed the active Chrome/ChatGPT-browser administration workflow from the server inventory and maintenance guidance. ChatGPT-controlled browser work is no longer part of the Rotom workflow, and Available Sources synchronization remains a manual Jared task using verified replacement files. Native macOS Terminal and `ssh rotom.casa` remain the administration workflow. Earlier Chrome and Safari entries below are retained as historical decisions and are superseded by this entry.
- **Evidence:** User decision recorded on 2026-09-16; the user also stated that Chrome will be removed from the Mac.
- **Outstanding:** Replace the matching files in `/Users/jared/Documents/ChatGPT/Rotom-Home-Server` and manually replace the affected Available Sources copies. This documentation update does not modify `/home/rotom/documentation/AGENTS.md`.


## 2026-09-16 — Consolidate four chats and adopt the Mac administration workflow

- **Files changed:** `00-Rotom-Change-Log.md`, `01-Rotom-Server-Inventory.md`, `02-Docker-Services.md`, `03-Network-and-Domains.md`, `06-Maintenance-and-Automation.md`.
- **Status:** Documentation update; Homepage cutover verified in supplied output; Mac workflow adopted by the user.
- **Changes:** Recorded `https://rotom.casa` as Homepage's canonical URL, legacy proxy host 9 with only `server_name rotom.casa;`, the selected title `Rotom` and description `Home automation and server management`, and wildcard DNS behavior. Adopted Chrome profile `ChatGPT` for assisted web work, Safari for personal browsing, Apple Passwords as the credential source, and native macOS Terminal for SSH. The user has removed Ghostty. This Chrome decision supersedes the earlier Safari synchronization policy below. The normal documentation-update request includes the Mac documentation folder and Available Sources synchronization. Preserved the previously incorporated authoritative-documentation ACLs and shared full-backup access for Jared and Fran.
- **Evidence:** “Create Rotom docs setup guide,” “Add Fran Backup Access,” “Change Homepage URL,” “Selection ChatGPT brower,” and the user's explicit Terminal correction. The Homepage chat includes generated legacy proxy configuration, an HTTPS response with correct SNI (`200 OK`, `X-Served-By: rotom.casa`), and random-subdomain DNS output. This is not a new live server audit; the HTTPS test used `-k` and does not independently validate certificate trust. The ChatGPT project's operating instructions were also updated through Chrome to persist the Terminal and browser preferences.
- **Outstanding:** The presence of a separate explicit `homepage.rotom.casa` DNS record remains unverified; wildcard resolution alone does not establish one. The selected Homepage title/description and exact single-host environment value were not separately printed in the final verification. Deployment of numbered documents and updated operating instructions to `/home/rotom/documentation` remains a separate task; do not infer deployment from this documentation package.

## 2026-09-16 — Use Safari for Available Sources synchronization

- **Files changed:** `00-Rotom-Change-Log.md`, `01-Rotom-Server-Inventory.md`.
- **Status:** Documentation policy.
- **Changes:** Superseded the fallback-only synchronization wording. The standing documentation-update request now directs AI assistant to use Safari access to replace the matching Available Sources after preparing and verifying the revised files. This requires the user's Safari permission and any required confirmation before deleting existing cloud-source files.
- **Evidence:** User decision recorded on 2026-09-16.
- **Outstanding:** None.

## 2026-09-16 — Clarify the Available Sources synchronization fallback

- **Files changed:** `00-Rotom-Change-Log.md`, `01-Rotom-Server-Inventory.md`.
- **Status:** Documentation policy.
- **Changes:** At that time, clarified that the standing documentation-update request included Available Sources synchronization only when the ChatGPT project controls were accessible. That policy is superseded by the later Safari-access decision above. The local `sources/` directory remains a read-only project mirror and is not an alternate way to update cloud sources.
- **Evidence:** Current workspace access limits and the user’s requested documentation workflow.
- **Outstanding:** Available Sources must still be replaced through the ChatGPT project interface for this current update.

## 2026-09-16 — Define the documentation update-and-sync instruction

- **Files changed:** `00-Rotom-Change-Log.md`, `01-Rotom-Server-Inventory.md`.
- **Status:** Documentation policy.
- **Changes:** Defined the standing request “update the legacy documentation set using what we changed and learned from …” to include revising the affected numbered documents, recording the substantive change here, and syncing the matching filenames to the ChatGPT project's Available Sources list when its controls are accessible. Unrelated sources remain unchanged, and this instruction does not authorize a Rotom server change.
- **Evidence:** User decision recorded on 2026-09-16.
- **Outstanding:** None.

## 2026-09-16 — Add shared manual backup access for Jared and Fran

- **Files changed:** `00-Rotom-Change-Log.md`, `01-Rotom-Server-Inventory.md`, `05-Backup-and-Restore.md`, `06-Maintenance-and-Automation.md`, `07-Users-and-Permissions.md`.
- **Status:** Implemented and verified from supplied command output and the user's successful test.
- **Changes:** Recorded `/usr/local/bin/backup-to-nas` as the shared manual launcher for both human administrators. The launcher is `root:root` mode `0755` and invokes the protected `/usr/local/sbin/backup-to-unas` script through `sudo`. Jared retains the exact passwordless rule in `/etc/sudoers.d/update-to-nas`; Fran now has a separate exact-command rule in `/etc/sudoers.d/fran-backup-to-nas`. This grants Fran the same full Rotom backup operation without granting direct access to the NAS backup mount. The backup scope, repository, timer, retention, and protected script were not changed.
- **Evidence:** Supplied output confirms the shared launcher metadata, the Fran sudoers file as `root:root` mode `0440`, successful full sudoers validation, and a successful noninteractive permission check for Fran. The user subsequently confirmed that `backup-to-nas` worked for Fran. `/home/fran` was already included because the existing Restic job includes `/home`.
- **Outstanding:** Earlier per-user launchers were present during setup, but their final disposition was not shown. Treat `/usr/local/bin/backup-to-nas` as the canonical command and verify or remove redundant per-user copies in a separate reviewed cleanup if desired.

## 2026-09-16 — Establish authoritative on-server documentation controls

- **Files changed:** `00-Rotom-Change-Log.md`, `01-Rotom-Server-Inventory.md`, `06-Maintenance-and-Automation.md`, `07-Users-and-Permissions.md`, `08-Rotom-Directory-Tree.txt`.
- **Status:** Implemented and verified from supplied command output.
- **Changes:** Recorded `/home/rotom/documentation` as the authoritative on-server documentation directory. The directory contains `AGENTS.md` and `README.md`, owned by `rotom:rotom` with modes `0750` for the directory and `0640` for the files. Named and default ACLs give `jared` and `fran` read-only documentation access while preserving `rotom` as the writer. Recorded the separate `/home/jared/.former-ai/AGENTS.md` entry point used when Jared starts AI assistant outside the authoritative directory. The numbered legacy documentation set files remain expected content there; their presence on Rotom was not shown.
- **Evidence:** User-supplied `stat`, `getfacl`, and `sudo -u ... test` output from 2026-09-16. The output confirms the two control files, their ownership and modes, ACL entries, and successful read-only access tests for `jared` and `fran`. It also confirms `/home/jared/.former-ai/AGENTS.md` exists as `jared:jared` mode `0600`. No document contents or authentication material were used as evidence.
- **Outstanding:** Copy the numbered files `00` through `08` into `/home/rotom/documentation` only through a separate reviewed synchronization task, then verify their metadata and update this documentation from observed results. Configure and verify a per-user AI assistant entry point for `fran` only if Fran will run AI assistant.

## 2026-09-16 — Consolidate the complete legacy documentation set

- **Files changed:** All nine maintained files, `00-Rotom-Change-Log.md` through `08-Rotom-Directory-Tree.txt`.
- **Status:** Documentation only.
- **Changes:** Reissued the complete set with the proper name **legacy documentation set**, the agreed informal aliases, a consistent document index, and references to the change-log maintenance rules in every topic document. Retained the recorded media UID 127 / primary GID 5000 changes, isolated NFS findings, service-account administration policy, unchanged backup model, and clearly labeled future GIDs and mounts. Preserved valid source content and earlier dated history.
- **Evidence:** The existing project documents, the previously supplied command output, and the naming and documentation-maintenance decisions in this conversation. This consolidation does not claim a new server audit or live configuration change.
- **Outstanding:** Replace the uploaded numbered set with these nine files. Remove any superseded `00-UPDATE-NOTES.md` upload so `00-Rotom-Change-Log.md` is the single maintained change log. Previously documented live-verification gaps remain open.

## 2026-09-16 — Define “legacy documentation set”

- **Files changed:** `00-Rotom-Change-Log.md`, `01-Rotom-Server-Inventory.md`.
- **Status:** Documentation only.
- **Changes:** Established **legacy documentation set** as the proper name, with “project docs,” “rotom project docs,” and “project documentation” as informal aliases. Retained the earlier aliases “project documents” and “project reference files,” explicitly included the directory tree, and completed the source map with the server inventory itself. Clarified how supporting evidence and future documents relate to the set.
- **Evidence:** The user's request to establish a consistent reference name and subsequent clarification of its capitalization and aliases; no server changes or new live checks.
- **Outstanding:** Replace the uploaded copies of these two documents with the updated versions.

## 2026-09-16 — Establish the ongoing change log

- **Files changed:** Renamed `00-UPDATE-NOTES.md` to `00-Rotom-Change-Log.md`; updated `01-Rotom-Server-Inventory.md` with a link and maintenance reminder.
- **Status:** Documentation only.
- **Changes:** Adopted the agreed filename, added the maintenance guide and entry template, and retained the initial documentation update below as the first historical record.
- **Evidence:** The user's filename decision and this document revision; no server changes or new live checks.
- **Outstanding:** Add this file to the project's uploaded references and replace any previously uploaded `00-UPDATE-NOTES.md` copy, so there is only one active change log.

## 2026-09-16 — Media identity and NAS access documentation

**Status:** Documentation only, incorporating previously recorded implementation evidence and separately labeled proposals. **Files changed:** 01–08, listed below; originally accompanied by `00-UPDATE-NOTES.md`.

The initial package contained complete replacement copies of all eight affected project documents, using their original filenames.

The original synced files in `sources/` were left unchanged. These replacements preserve still-valid inventory, configuration, operating procedures, and historical audit evidence. This was a documentation task: no Rotom, NAS, account, container, backup, or network settings were changed or freshly audited.

### Recorded configuration at this update

- Rotom's `media` account is UID **127**, primary GID **5000**, replacing GID **129**. The UID did not change.
- All five media Compose files show `PUID=127`, `PGID=5000`, and `UMASK=002`. Actual qBittorrent, Radarr, and Sonarr processes were also observed as `127:5000`; equivalent process checks were not supplied for Jellyfin and Prowlarr.
- `/mnt/nas-media` is **988:5000**, mode **2770**. Its `library` and `torrents` trees use GID 5000, group-writable files, and group-writable setgid directories. Existing owner UIDs were preserved. New qBittorrent content was recorded as `127:5000`.
- Both media and backup were reported in UNAS Isolated Mode. UNAS `rpc.mountd --manage-gids` and its server-side lookup explain why client supplementary GID 5000 alone failed while primary GID 5000 worked. Numeric IDs matter across hosts; a local `fwupd-refresh` label for 988 does not identify the intended NAS data owner.
- The adopted policy keeps Jared outside the media group for ordinary use and uses `sudo -iu media` for administration on Rotom. The conversation confirms normal Jared access was denied, but does not include a final account listing after the requested group-membership removal. The documents preserve that distinction.
- `/mnt/nas-rotom-backup` remains **988:988**, mode **0770**, with its existing Jared access and root backup service. Restic repository contents and backup policy are unchanged.

### Proposed architecture — not deployed

| Account | Current UID:primary GID | Proposed primary GID | Proposed mount |
|---|---:|---:|---|
| game-server | 995:985 | 5001 | /mnt/nas-game-server |
| smart-home | 126:128 | 5002 | /mnt/nas-smart-home, only if needed |
| web-host | 128:130 | 5003 | /mnt/nas-web-host, only if needed |

The proposed GIDs must be checked for availability on both hosts before implementation. UIDs remain unchanged. No proposal implies moving Palworld worlds, Home Assistant configuration, website data, or databases from their current local service directories. Future NAS data would need an explicit backup review because the current host Restic job excludes `/mnt`.

This is a model for ordinary service-account access. Existing sudo and Docker-daemon privileges still allow administrators to cross those account boundaries.

### Affected documents

| File | Main changes |
|---|---|
| [01-Rotom-Server-Inventory.md](01-Rotom-Server-Inventory.md) | Current identity overview; future architecture; corrected media access summary |
| [02-Docker-Services.md](02-Docker-Services.md) | Compose settings, process evidence, existing mounts, future service identity constraints |
| [03-Network-and-Domains.md](03-Network-and-Domains.md) | NFS identity behavior, mount-state qualifications, proposed shares |
| [04-NAS-and-Storage.md](04-NAS-and-Storage.md) | Numeric ownership/modes, setgid, isolated NFS behavior, unchanged backup, future storage pattern |
| [05-Backup-and-Restore.md](05-Backup-and-Restore.md) | Reconcile old GID 129 snapshots with current GID 5000; preserve backup access; future NAS coverage gap |
| [06-Maintenance-and-Automation.md](06-Maintenance-and-Automation.md) | Preserve current service identity through updates; read-only checks; future mount and backup planning |
| [07-Users-and-Permissions.md](07-Users-and-Permissions.md) | Updated account records, current versus historical access, administration policy, proposed migrations |
| [08-Rotom-Directory-Tree.txt](08-Rotom-Directory-Tree.txt) | Current identity annotations; preserved captured paths; proposed mounts separated from observed tree |

The shared-drive mount and contents observed on September 15 are retained as historical evidence. The later directory listing confirms a mountpoint directory only; it does not prove the share is currently mounted or establish its current contents. No guessed paths were added to the observed tree.

### Evidence and verification limits

Primary evidence is the original project files and the supplied command output and decisions in the historical “Torrent Seeding Explanation” conversation. Unrelated inventory and health observations retain their original September 14–15 audit dates. September 16 is the documentation revision date.

The permission documents also reference the upstream [nfs-utils mountd manual](https://github.com/linux-nfs/nfs-utils/blob/master/utils/mountd/mountd.man) for the distinction between supplementary and primary groups under `--manage-gids`.

No fresh all-account NAS access matrix, Jellyfin/Prowlarr process identity check, post-removal Jared group listing, shared-drive mount check, restore rehearsal, or new backup run was performed for this update. GIDs 5001–5003 and their mounts remain proposals throughout the package.
