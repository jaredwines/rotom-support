# Rotom Agent Internals Overview

This directory stores agent-facing support material for working on Rotom.

## Contents

- [`AGENTS.md`](../../AGENTS.md) is the authoritative repository instruction file, kept at the repository root for discovery.

- [`rotom-global-AGENTS.md`](rotom-global-AGENTS.md) is a terminology-generalized repository reference copy of the active global AI assistant instructions. Compare it with the active file when either changes; the active file remains outside this repository.

## Validation and maintenance

The active global AI assistant instructions live outside this repository. The tracked copy generalizes assistant-specific naming and is a reference, not a replacement for those instructions. When the active instructions change, compare the reference and update it only when authorized.

Operational facts and procedures belong in the [numbered runbooks](../../runbook/README.md). Follow the root [repository instructions](../../AGENTS.md) and the [RS maintenance contract](../../runbook/00-Rotom-Change-Log.md#current-documentation-maintenance-rules); use the checkout resolved by `rs path`.
