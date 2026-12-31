# 00 - RS Governance and Change Control

<a id="00---rotom-change-log"></a>

**Documentation set:** Rotom Support
**Document role:** Sole RS governance and maintenance contract; index to the protected dated change history
**Scope:** RS governance for the Rotom system and its documentation
**Baseline verified:** Documentation structure reviewed 2026-12-13; historical evidence dates remain in document 09
**Documentation updated:** 2026-12-13 — Clarify RS governance title
**Related canonical sources:** `01-Rotom-Server-Inventory.md` through `09-RS-Change-History.md`


**Index:** [01-Rotom-Server-Inventory.md](01-Rotom-Server-Inventory.md)

This file owns the current RS maintenance contract and links to [09 — RS Change History](09-RS-Change-History.md), which records meaningful RS changes and the server changes or decisions they describe. The numbered files `01`–`08` remain the detailed state/reference sources for the latest recorded configuration and clearly labeled plans. Older entries in 09 are historical evidence, not instructions to restore an old configuration.

**Terminology:** **Rotom Support** is the proper name for **all intentionally tracked content in the Rotom-Support repository**. Local untracked files, ignored files, temporary artifacts, generated output, and Git's internal metadata are not RS merely because they exist inside the checkout. The numbered files **00–09** are the **Core Numbered Reference Set** within RS. HIS (`jaredwines/home-infrastructure-support`, repository ID `1496725896`) is the accepted routine-procedure authority for Rotom, Gateway, NAS, and PVE; RS retains recovery and rollback procedures and supporting as-built evidence. The RS runbook remains the canonical RS maintenance and retained recovery reference, not the routine procedure source. Other tracked areas retain their narrower defined roles. Within the Rotom project, **RS** is the accepted acronym for **Rotom Support**. **RC** means **Rotom Compose**: the reviewed non-secret deployment configuration in `/srv/rotom/stacks` and its Git history. “Update RC” invokes the current HIS routine review procedure and the exact delivery controls documented in RS document 02; it does not independently authorize a container lifecycle change or an RS update. In current general instructions, use **AI assistant** for whichever AI tool is doing the work; name a specific product only when a procedure depends on it, an exact resource/path uses that name, or historical evidence requires it. “Project docs,” “rotom project docs,” “project documentation,” “project documents,” and “project reference files” are informal aliases only when context does not imply a narrower scope. The active local RS checkout resolved by `rs path` is the working source of truth. Commit and push RS changes through `rs`; the public portal publishes HIS `main` through the scheduled publisher described in [document 06](06-Maintenance-and-Automation.md#6-documentation-and-synchronization-workflow). An RS push does not itself update the site. No separate Available Sources copy is maintained or required. The definition and current source map are maintained in [01-Rotom-Server-Inventory.md](01-Rotom-Server-Inventory.md).

### How to use this file safely

- Use **Current Documentation Maintenance Rules** for the active RS maintenance contract.
- Use the newest entry in [09 — RS Change History](09-RS-Change-History.md#change-history) to understand the latest recorded change, then follow its named canonical subject document for supported state and procedures.
- Treat older entries in 09 as dated evidence. They may contain retired paths, names, commands, or architecture and must not be replayed as current instructions without reconciliation.
- Use [01-Rotom-Server-Inventory.md](01-Rotom-Server-Inventory.md) when the correct subject document is unknown.

## Current Documentation Maintenance Rules

This section is the **sole canonical maintenance contract** for Rotom Support. `01-Rotom-Server-Inventory.md` defines RS membership and the source map; other RS files may point here, but they should not duplicate this procedure.

### RS Audience and Quality Standard

Optimize the `runbook/` for **AI assistants**: make current facts, task routing, procedures, preconditions, stop conditions, and verification steps precise and easy for an assistant to retrieve and follow safely. The runbook's primary audience is AI assistants; human readability supports oversight and review, rather than being a co-equal optimization target.

Optimize every other RS component—including `architecture/`, `guide/`, `internals/`, root-level files, and any areas or document types added later—for **both AI assistants and humans**. Keep each component's defined purpose and authority clear; supporting content must not create a competing operational source.

For all RS content, optimization must preserve accuracy, completeness, safety requirements, evidence and its provenance, useful context, and clear authority boundaries. Do not simplify, restructure, or shorten content in a way that weakens understanding or safe use. During every RS change, assess the affected material against this standard and make focused improvements where they help the intended audience without reducing content quality. Also flag repeated content or bloat that makes retrieval harder; consolidate only when unique evidence, context, and safeguards remain. Keep evidence dates beside live-status claims so historical observations are not mistaken for current state.

### Content Placement and Document Layout

Place new or revised content by its purpose and reader task. Use the existing subject owner before creating another file: governance and required checks in 00; task routing and the source map in 01; deployment, RC, and application operations in 02; network access in 03; NAS and mount contracts in 04; backup scope, retention, assurance, and restore in 05; schedules, automation, Homepage, monitoring, and publication operations in 06; identity and access in 07; filesystem topology in 08; protected dated change history in 09. The source map in [01](01-Rotom-Server-Inventory.md#9-canonical-fact-ownership) routes these responsibilities.

Use one authoritative home for each current fact, procedure, and standard. Architecture explains relationships, guides orchestrate tasks, and internals contain supporting implementation. Preserve essential inputs and immediate safeguards beside an action even when the detailed contract is linked elsewhere. A disaster-recovery guide must retain enough context to work with its offline recovery kit when online references are unavailable.

For operational documents 02–07, use this order where applicable: purpose/authority and critical safety rules; task or symptom navigation; procedures; current configuration/reference; outstanding verification; historical evidence. Document 00 retains governance and the history index, 01 remains the router and overview, 08 remains the topology reference, and 09 retains protected dated history. Prefer descriptive headings over new files when a distinct section is sufficient. A new file needs a clear purpose, authority, navigation route, and validation coverage.

**Historical identity placeholders:** Dated RS evidence may use `former-ai` for previous account, alias, key-file, or project/path identifier segments. This editorial placeholder is not a current account, path, or command; use only the current `ai` account and `ai-*` aliases for operations. Document 09 records the terminology generalization.

For a reorganization, record the starting commit and working-tree state, preserve unrelated work, and review small groups of changes. Track moved sections from source to destination and compare their unique rules, prerequisites, dependencies, exceptions, warnings, and dated evidence before removing repetitions. Keep factual or procedural corrections explicit and supported by evidence; unresolved contradictions remain labeled **Needs Verification**. Preserve useful public heading anchors and update affected links, task routes, and structural assertions. Existing dated change-history entries remain protected evidence.

### Runbook-First Maintenance Standard

Every RS change must identify the canonical document owner for each changed fact or procedure and assess whether the change affects how Rotom is operated, diagnosed, maintained, recovered, or verified. When it does, review and update the affected operational procedure and current-state reference together. Keep operational procedures before detailed reference and historical evidence.

Each supported state-changing procedure must preserve an observable outcome, precise entry conditions, explicit exclusions, authorization and impact, canonical current-state inputs, read-only preflight, stop conditions, the smallest targeted action, expected immediate result, observable verification, rollback or safe-stop recovery, troubleshooting branches, evidence to retain, and revalidation triggers. Command blocks must use the applicable approved label: **Read-only**, **Read-only; may activate an existing automount**, **Changes Rotom**, **Changes Rotom and protected storage/repository state**, **Credential-sensitive**, **PVE — Jared executes**, **PVE — authorized operator**, or **Destructive — explicit approval required**.

Use **PVE — authorized operator** in PVE recovery instructions for steps performed by a human with prior authorization for that specific action. Use **PVE — Jared executes** where the applicable procedure specifically requires Jared. The [Backup Preservation Rule](05-Backup-and-Restore.md#backup-preservation-rule) governs backup and schedule actions.

Document `01` must be updated whenever a supported task, destination, filename, heading, or canonical owner changes, so an AI assistant can reach the canonical procedure within one or two links. It routes tasks and must not duplicate complete procedures. Do not maintain competing canonical procedures in multiple documents; supporting facts and cross-domain branches must link to the owning document.

Review the affected document's **Maintenance and Revalidation Triggers** whenever current state changes. For every RS change, review audience fit and content quality under the [RS Audience and Quality Standard](#rs-audience-and-quality-standard); include new areas and document types in the shared AI-assistant-and-human policy unless they are part of `runbook/`. Update automated tests whenever a supported task, procedure, ownership boundary, or required structure changes. Before publication, complete the [Required RS Validation](#required-rs-validation) below.

#### Onboarding maintenance

The root README's **New to RS? Start here** section is the shared onboarding path for people and AI assistants. Review it when repository structure, navigation, authority boundaries, audience policy, or required workflows change. Keep its links and steps aligned with the canonical documents, and keep detailed policy in its existing owner. When onboarding changes, check that a person can route a sample task to its procedure and that an AI assistant reaches the same canonical owner while distinguishing current runbook guidance from supplementary and historical material.

For an affected host, distinguish a tracked RS source change from installation or activation of its active copy. When an RS change affects the helper, publisher, or global agent instructions, compare the tracked source with the active copy where access is available; record the host, result, and any remaining synchronization need. An RS commit or push does not install or activate those copies. Follow the applicable operational procedure and separate authorization for any live update.

> An RS update is incomplete if it changes how Rotom is operated, diagnosed, maintained, or recovered without also reviewing and updating the affected runbook procedure, task-router entry, revalidation triggers, and automated tests.

Not every factual change requires a new procedure. Create or update a procedure when the change affects how a person or AI assistant safely operates, diagnoses, maintains, verifies, or recovers Rotom.

Update the change log in document 09 as part of the same task whenever a substantive change is made to any Rotom Support file. This includes documented configuration changes, corrected findings, new verification results, adopted decisions, proposed architecture, methodology changes, and plans that are completed or withdrawn. A documentation-only update still belongs in the change log; it does not mean the server was changed.

Do not add an entry for an unchanged re-upload, download, repackaging, or a formatting-only edit. Record typo corrections only when they change the meaning of a command, path, ID, or other operational detail. Discussion alone does not require an entry until a decision or finding is incorporated into the documentation.

The sole canonical documentation-update command is **`Update the RS`**. It means apply this maintenance procedure to **the final supported state established in the current chat**. It authorizes documentation preparation and packaging only; it does **not** authorize changes to Rotom, Proxmox, Docker, NAS, networking, applications, external services, or other live state unless those changes are separately authorized.

For each `Update the RS` task:

1. Review the current chat and the complete intentionally tracked repository content relevant to the task. Git tracking defines RS membership; do not treat untracked, ignored, temporary, generated, or Git-internal checkout content as RS.
2. Establish the **final supported state** from the chat. Include verified changes, explicit decisions, meaningful corrections, clearly labeled proposals, and unresolved findings worth preserving. Do not promote superseded ideas, abandoned approaches, failed experiments, suggested-but-unrun commands, or temporary troubleshooting states unless they have lasting historical, recovery, or diagnostic value.
3. Update every materially affected RS file while preserving still-valid information, evidence provenance, and the distinctions between **Current**, **Historical**, **Retired**, **Proposed**, and **Needs Verification**. Leave unaffected files unchanged.
4. Cross-check the complete current RS for contradictions introduced or exposed by the update. Reconcile contradictions where the available evidence supports a resolution; otherwise preserve the uncertainty explicitly rather than guessing.
5. Add one dated entry at the top of **Change History** in `runbook/09-RS-Change-History.md` for the documentation task. Use `YYYY-MM-DD` in Rotom's project timezone, `America/Los_Angeles`. State the actual change or evidence date separately if it differs from the documentation date. Combine related work from the same task into one entry.
6. In that entry, list the changed filenames and briefly explain what changed and why. Label relevant items **Implemented**, **Documentation only**, **Proposed**, or **Verified**. Use **Verified** only for results supported by supplied output or an actual check, identify the evidence, and record unresolved checks or limitations. Keep passwords, tokens, keys, and other secrets out of the log.
7. Preserve earlier dated entries as historical evidence. Do not silently rewrite history to match current terminology or policy unless Jared explicitly authorizes an archival terminology rewrite. If an older entry is wrong, add a dated correction identifying what it supersedes. Historical command names are never current instructions.
8. Complete RS delivery according to the execution environment:
   - **Chat-only assistant on Mac:** deliver replacement copies of the **materially changed RS files individually** and package the **complete current tracked RS set**, including unchanged tracked members but excluding Git metadata and untracked or generated artifacts, into one ZIP named **`Rotom-Support-YYYY-MM-DD.zip`** using the documentation-update date in `America/Los_Angeles`. Tell Jared to run `rs path` on the Mac to resolve the active local checkout, copy the materially changed files into that checkout, then run `rs commit "<relevant concise commit message>"`, `rs check`, and `rs push` on the Mac and verify success. The assistant prepares the files and instructions only; it does not execute the RS Git commit or push itself.
   - **AI assistant with a local checkout on Mac:** resolve the active local RS checkout with `rs path` and work directly in that checkout. After the final RS files are complete, run `rs commit "<relevant concise commit message>"`, then `rs check`, then `rs push`, and verify the commit and push succeeded. A separate replacement-file/ZIP package is not required unless Jared explicitly requests one.
   - **AI assistant on Rotom:** resolve the active local RS checkout with `rs path` and work directly in that checkout. When the active sandbox restricts the checkout's `.git` directory or GitHub network access, request the necessary execution access before running `rs check` or other affected `rs` Git operations; retain all helper safety checks. After the final RS files are complete, run `rs commit "<relevant concise commit message>"`, then `rs check`, then `rs push`, and verify the commit and push succeeded. A separate replacement-file/ZIP package is not required unless Jared explicitly requests one.
   - **All environments:** use the RS checkout resolved by `rs path` as the working source and the `rs` helper for delivery. Do not maintain or require a separate Available Sources copy, open or control a browser for synchronization, commit unrelated changes or temporary files, or commit secrets. If an `rs` check, commit, or push fails, stop and report the problem rather than bypassing the guardrails. Preserve existing RS filenames whenever possible and do not add checksum manifests, packaging metadata, generated README files, or other untracked extras unless explicitly requested. Generated packages and separate artifacts belong under `Downloads/`; the local `sources/` mirror remains read-only.
9. For Rotom work tied to an active Linear ticket, keep that ticket current as meaningful work is verified: record material design or scope decisions, verified implementation milestones, blockers, rollbacks, and intentional deferrals as they occur. Do not use Linear as a raw command transcript or duplicate routine diagnostic output. When an AI assistant is actively assisting with the ticket and Linear access is available, these meaningful updates should be made during the work without requiring Jared to separately request each one. The current runbook remains the canonical verified as-built source of truth within RS; update it from the final verified state at ticket closeout.

### Recover an RS branch divergence

**Outcome and scope:** Preserve the local and upstream commits in a reviewed merge commit, validate the combined RS, and publish through `rs`. This applies only to an authorized RS documentation update when `rs check` reports both ahead and behind. It does not authorize reset, clean, rebase, force-push, discarding work, or other server changes. The `rs` helper does not merge diverged branches. Active higher-priority instructions may prohibit a merge after a helper failure; in that case stop and obtain an explicit exception for the affected divergence before merging. A general RS update authorization does not override such a prohibition.

**Read-only preflight:** Resolve `rs path`; confirm repository identity, expected remote, branch and upstream with `rs status` and `rs check`. Record local HEAD, fetched upstream HEAD and their merge base. Inspect both commit lists and diffs from that base, affected files and relevant instructions. Verify the working tree has no staged, unstaged or untracked work that could be overwritten or inadvertently committed; preserve unrelated work and stop if ownership or intent is unclear. Confirm the upstream revision and contents are trustworthy, the changes are in scope, and both histories must be retained. If upstream moves during review, refresh and repeat the affected review. Never publish secrets or unsupported conflicting facts.

**Stop conditions:** Stop on identity or trust uncertainty, unrelated work that cannot be preserved, unclear semantics, unresolved content conflicts, unavailable required authorization, or any other helper failure. Do not treat this procedure as permission to bypass a different safety failure. Report the exact blocker and retain the existing commits and working state.

**Changes repository, only with applicable authorization:** Merge the reviewed upstream revision into the local branch without rewriting either history. Resolve each conflict deliberately, preserving both supported changes and protected dated history; investigate incompatible facts rather than choosing a side mechanically. Review the complete combined diff against both parents and ensure no conflict markers, accidental omissions, unrelated changes or secrets remain. Complete the merge with `rs commit` after resolving conflicts; if Git completes an uncontested merge automatically, review the resulting commit before proceeding. Verify both recorded parent revisions are ancestors of the resulting commit.

**Validation and delivery:** Run all [Required RS Validation](#required-rs-validation) applicable to the combined change, including semantic and content-preservation review. Run `rs check` on the clean merge commit and stop on any failure; use `rs push` only after it passes. Run `rs check` again to verify the published branch matches upstream. Record both starting revisions, merge revision, conflict decisions, validation and push result in the task report. If validation fails or the merge cannot be resolved safely, stop with the commits and working state intact; do not reset, clean, rebase, force-push or bypass the helper. If upstream changes again, reassess rather than forcing publication.

### Required RS Validation

This is the sole required-check policy; other RS pages link here instead of maintaining a second checklist.

- For every RS change, run `bash internals/tooling/repository/test-rr-runbooks`, `python3 internals/tooling/repository/test-rs-docs`, `internals/tooling/repository/rs lint`, and `git diff --check`, then perform a semantic ownership and content-preservation review. Use `rs check` at clean Git checkpoints under the completion workflow above.
- When a guide or one of its dependencies changes, also run `bash internals/tooling/repository/test-guides`. When the helper or CLI behavior changes, run `bash internals/tooling/repository/test-rs-cli`; its fixture is isolated from the real repository.
- For changes to the retained RS publisher snapshot, run `python3 internals/publisher/test-publisher.py` and `python3 internals/publisher/preview-site.py` for an isolated build with the tracked RS publisher and pinned image; these checks do not validate the active HIS site. The public support site now publishes HIS `main`. For an authorized HIS site-content or publisher change, run HIS's `scripts/publisher/test-publisher.py` and `scripts/publisher/preview-site.py`, and follow its publishing procedure. Check affected page links and compatibility anchors; use `--contains SITE_PAGE TEXT` where supported. Use `--sudo-docker` only when authorized Docker access requires it. A change in RS does not install or update publisher copies and does not update the HIS site.
- For the document checker itself, run `python3 internals/tooling/repository/test-rs-docs --self-test`. Before committing a deliberately added link target, use its explicit `--include PATH` option for that candidate; after commit, rerun without the option so Git tracking is authoritative.
- Compare against baseline results, review every changed file, and distinguish existing limitations from regressions. Passing structural tests does not prove operational correctness. Walk representative tasks and check prerequisites, authority, safety, expected outcomes, and evidence before publication. For an onboarding change, include one application task and one storage or recovery task from the README through 01 to the owning procedure.

An approved RS push publishes RS source history but does not update the public support site; the site follows HIS `main` through the timer described in document 06. If an RS documentation change also needs to appear on the site, prepare and review a corresponding HIS change through its own authorized workflow. If recovery from an RS documentation change is needed, use the recorded baseline to prepare reviewed corrective file changes, validate them, and complete the same `rs` commit/check/push workflow. Stop on a helper safety failure rather than bypassing it or rewriting Git history; for divergence, use [Recover an RS branch divergence](#recover-an-rs-branch-divergence) subject to applicable authorization.

### Linear Ticket Activation Contract

`Work on ticket JAR-<number>` starts or resumes that Linear ticket. `Resume ticket JAR-<number>` is equivalent.

Retrieve the current ticket and review its status, scope, progress, attachments, assignee, and recent changes. Read the applicable HIS routine procedure and inspect relevant live state; use RS recovery/rollback material when that is the ticket scope. Continue from the latest verified milestone without repeating completed work. The ticket coordinates the task; HIS governs routine procedures and RS retains the recovery/rollback reference.

The instruction authorizes the ticket's explicitly described, non-destructive Rotom work, including stated inspection, implementation, verification, targeted service lifecycle, RC and RS maintenance, and meaningful Linear updates. It does not authorize destructive work, protected-information disclosure, material scope expansion, or bypassing any guardrail.

Move a Backlog or Todo ticket to In Progress when implementation begins. Keep Linear updated with material decisions, verified milestones, blockers, rollbacks, and intentional deferrals—not routine command output.

Before completing the ticket, update the owning repository when verified results change its documented state: use HIS for routine procedures and RS for recovery/rollback facts. Update RS through its canonical maintenance workflow. Mark the ticket Done only after its acceptance criteria pass, required repository and RC updates are committed and pushed successfully, and the final live, RC, HIS, RS, and Linear states are consistent. If no owning documentation changes, record that determination in the ticket instead of making a documentation-only change.

On every resume, re-read the ticket. If it changed materially after work began, another actor is working on it, it conflicts with RS or live state, or a required decision, credential, verification, rollback, or guardrail is unresolved, stop and request direction. Do not reopen a Done, Canceled, or Duplicate ticket without explicit instruction.


Keep future entries in document 09 brief: the change log should point to the detailed documents rather than duplicate them. Updating the log for a task does not require a second entry merely to record that log update.

### Entry template

```markdown
## YYYY-MM-DD — Short description

- **Files changed:** filename.md, other-file.txt
- **Status:** Documentation only / Implemented / Proposed / Verified (choose applicable labels)
- **Changes:** What changed and why; distinguish different statuses if needed.
- **Evidence:** Command results, dated audit, or recorded user decision; say when not verified.
- **Outstanding:** Remaining checks, or "None" if none remain.
```

## Change History

See [09 - RS Change History](09-RS-Change-History.md) for the protected dated entries. This heading preserves the established `#change-history` link.
