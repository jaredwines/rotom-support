# Rotom Repository Internals Overview

This directory is an RS component containing material that supports work on and publication of the repository. It is not an operational runbook collection, and its tracked files do not override current runbook facts or procedures.

Internals are optimized for both AI assistants and humans maintaining RS tooling, validation, agent support, and publication. Keep instructions precise and preserve the context needed to use and maintain these components safely. Follow the [RS Audience and Quality Standard](../runbook/00-Rotom-Change-Log.md#rs-audience-and-quality-standard).

## Contents

- [`agents/`](agents/README.md) stores agent-support reference material.
- [`tooling/`](tooling/README.md) provides the guarded repository helper and validation scripts.
- [`publisher/`](publisher/README.md) contains the repository mirror implementation and its checks.

For repository commands and checks, start with [tooling](tooling/README.md). For the support-site implementation, start with [publisher](publisher/README.md).

## Validation and maintenance

Use the root [repository instructions](../AGENTS.md) before changing internal repository material. If an internal change alters an RS-owned procedure, fact, publication contract, or source map, also follow the [canonical maintenance contract](../runbook/00-Rotom-Change-Log.md#current-documentation-maintenance-rules). Validate the affected area with the scripts described in the tooling README.
