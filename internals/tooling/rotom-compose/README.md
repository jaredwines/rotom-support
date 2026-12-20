# Rotom Compose Credential Tooling

This folder contains the source and isolated rejection test for the restricted Rotom Compose Git credential bridge. [Document 02](../../../runbook/02-Docker-Services.md) owns the installed helper, access contract, and Compose workflow.

## Contents

- [ai-rotom-rc-credential](ai-rotom-rc-credential) restricts requests to the reviewed Git protocol, host, and repository before invoking the authorized helper.
- [test-ai-rotom-rc-credential](test-ai-rotom-rc-credential) checks rejection of invalid requests without obtaining a credential.

## How to use

The configured Rotom Compose Git workflow invokes the installed credential bridge when needed; follow [Update Rotom Compose Configuration](../../../runbook/02-Docker-Services.md#update-rotom-compose-configuration). Inspect failures using the documented authentication guidance without displaying credentials. The installed helper and sudo rule are separate from this source; review their documented contract before any separately authorized change.

## Validation and maintenance

From the RS checkout, run:

```bash
bash internals/tooling/rotom-compose/test-ai-rotom-rc-credential
```

Also follow the [RS validation contract](../../../runbook/00-Rotom-Change-Log.md#required-rs-validation). Preserve the installed ownership, sudo and credential boundaries. A repository edit does not install or change the live helper.
