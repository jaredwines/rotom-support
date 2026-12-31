# Rotom Publisher Overview

This directory contains the RS-era implementation and checks for the public Rotom Support site through 2026-12-30. The live site now builds from HIS `main`, using `home-infrastructure-support/scripts/publisher/`. These RS files are retained as the pre-cutover source snapshot for history and rollback comparison; they are not the source for the active scheduled publisher. HIS owns routine procedures for Rotom, Gateway, NAS, and PVE; RS retains recovery/rollback documentation and supporting as-built evidence.

## Contents

- [`build-input.py`](build-input.py) prepares the site input, Mermaid rendering configuration, and navigation from tracked repository files, excluding Git-related paths, source code, scripts, systemd unit files, and files whose Git index mode is executable. The same paths are excluded from raw downloads. Git's tracked mode is authoritative so POSIX ACL masks cannot accidentally reclassify ordinary documents.
- [`diagram-expand.js`](diagram-expand.js) and [`diagram-expand.css.js`](diagram-expand.css.js) provide the site-only expand controls for Mermaid diagrams; the builder includes them as assets while excluding source files from repository navigation and raw downloads.
- [`sync`](sync) synchronizes the deployment checkout, builds and validates the site, and publishes it. It keeps the previous site available for rollback until the new site passes its readiness check, then removes that run's temporary copy.
- [`publish-source`](publish-source) is the compatibility entry point for the updater.
- [`rotom-support-sync.service`](rotom-support-sync.service) and [`rotom-support-sync.timer`](rotom-support-sync.timer) define the scheduled update.
- [`test-publisher.py`](test-publisher.py) checks successful rollback-copy cleanup ordering, source selection, navigation, and rejection of symlinks in an isolated fixture.
- [`preview-site.py`](preview-site.py) builds the current checkout in disposable staging with the pinned image from `sync`. It checks core rendered pages and can assert text on affected pages with `--contains SITE_PAGE TEXT`; it does not publish. Use `--sudo-docker` only when authorized Docker access requires it.

## Validation and maintenance

For the documented publication workflow, verification, and recovery guidance, see [Documentation and Synchronization Workflow](../../runbook/06-Maintenance-and-Automation.md#6-documentation-and-synchronization-workflow). Follow the [RS maintenance contract](../../runbook/00-Rotom-Change-Log.md#current-documentation-maintenance-rules) when changing this implementation; installed copies and live publication are separate from repository edits.
