# Changelog

All notable changes to this marketplace and its plugins are documented here.

The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and
plugin versions follow [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.0.7] — 2026-12-30

cribl-core: fix 24 docs links after the docs.cribl.io restructure

### Changed

- `cribl-product-skills` — SKILL.md updated
- `cribl-stream-packs` — SKILL.md updated
- `cribl-troubleshoot` — references/FURTHER-READING.md updated

## [1.0.6] — 2026-12-18

add cribl-onboarding, a starter guide for Cribl newcomers

### Changed

- `cribl-onboarding` — SKILL.md added, references/APPS.md added, references/ARCHITECTURE.md added, references/DISCOVERY.md added, references/LEARNING-PATHS.md added, references/PRODUCTS.md added, references/QUICKSTART-10-MIN.md added, references/RESOURCES.md added, references/WHAT-CRIBL-DOES.md added
- `cribl-product-skills` — SKILL.md updated

## [1.0.5] — 2026-12-18

Repository and marketplace renamed: `claude-cribl-core-plugins` → `cc-cribl-agent-skills`.

### Changed

- The repository is now `Cribl-Community/cc-cribl-agent-skills`. GitHub redirects the old URL.
- The marketplace `name` is now `cc-cribl-agent-skills`, so plugins install as `cribl-core@cc-cribl-agent-skills` and `app-creation@cc-cribl-agent-skills`. Marketplace catalog version 1.2.0.
- `cribl-core` `repository` URL updated. No skill content changed.

### Migrating

Plugins installed from `claude-cribl-core-plugins` stop updating. Re-add the marketplace under its new name:

```bash
claude plugin marketplace remove claude-cribl-core-plugins
claude plugin marketplace add Cribl-Community/cc-cribl-agent-skills
claude plugin install cribl-core@cc-cribl-agent-skills
claude plugin install app-creation@cc-cribl-agent-skills   # only if you used it
```

## [1.0.4] — 2026-12-17

stream-packs: Git pack upgrades keep each worker group's spec

### Changed

- `cribl-stream-packs` — SKILL.md updated

## [1.0.3] — 2026-12-16

Update all version references and knowledge base timestamps for Cribl 4.21.2

### Changed

- `cribl-stream-packs` — Function allowlist updated from 4.17 to 4.21; added deprecation notes for `tee`, `reverse_dns`, `prometheus_publisher`, `trim_timestamp`
- `cribl-rest-collector-builder` — Version reference updated from 4.15 to 4.21
- `cribl-product-skills` — Removed forward-looking roadmap language from OTel section; DEPLOYMENT-CONTEXTS.md updated to 4.21.x
- `cribl-troubleshoot` — Knowledge base validated date updated to December 2026; all 8 context files updated from 4.x/May 2026 or November 2026 to 4.21.x/December 2026

## [1.0.2] — 2026-12-02

Add cribl-troubleshoot; deployment-context checks in cribl-product-skills

### Changed

- `cribl-product-skills` — SKILL.md updated, references/DEPLOYMENT-CONTEXTS.md added
- `cribl-troubleshoot` — SKILL.md added, references/FURTHER-READING.md added, references/context/CONTEXT-CLOUD.md added, references/context/CONTEXT-CONFIG.md added, references/context/CONTEXT-CORE.md added, references/context/CONTEXT-DISTRIBUTED.md added, references/context/CONTEXT-EDGE.md added, references/context/CONTEXT-PIPELINE.md added, references/context/CONTEXT-PROTOCOLS.md added, references/context/CONTEXT-SEARCH-LAKE.md added, references/examples/example-backpressure.md added, references/examples/example-pq-drain.md added, references/examples/example-worker-oom.md added, references/troubleshooting/COMMON-ERRORS.md added, references/troubleshooting/LOG-ANATOMY.md added, references/troubleshooting/METRICS-REFERENCE.md added, references/troubleshooting/PLAYBOOK-BACKPRESSURE.md added, references/troubleshooting/PLAYBOOK-CONNECTIVITY.md added, references/troubleshooting/PLAYBOOK-DATA-LOSS.md added, references/troubleshooting/PLAYBOOK-EDGE.md added, references/troubleshooting/PLAYBOOK-PERFORMANCE.md added, references/troubleshooting/PLAYBOOK-SEARCH-LAKE.md added, references/troubleshooting/PLAYBOOK-WORKER-HEALTH.md added, references/troubleshooting/TRIAGE-DECISION-TREE.md added

## [1.0.1] — 2026-12-01

Datadog + LogScale dashboard migration; skill credit in generated descriptions

### Changed

- `cribl-dashboard-builder` — SKILL.md updated
- `cribl-rest-collector-builder` — SKILL.md updated
- `cribl-search-packs` — SKILL.md updated
- `cribl-stream-packs` — SKILL.md updated

## [marketplace 1.1.0] — 2026-12-01

### Added

- `app-creation` — the Cribl App authoring plugin (`app-questions`, `app-brief`,
  `app-validate`, `app-implement`) is now installable from this marketplace:
  `claude plugin install app-creation@claude-cribl-core-plugins`. It is linked,
  not copied — the source stays in
  [claude-cribl-app-plugins](https://github.com/Cribl-Community/claude-cribl-app-plugins)
  and tracks its `main` branch.

## [1.0.0] — 2026-10-16

First public release of the `cribl-core` plugin.

### Added

- `cribl-product-skills` — answers Cribl product questions from the live official
  documentation index (`docs.cribl.io/llms.txt`), with a one-week local cache
  (`fetch_doc.py`), a Cribl Search KQL quick reference, and production gotchas.
- `cribl-dashboard-builder` — builds, tests, and deploys Cribl Search dashboards
  (native and Viz-Lab schemas), and migrates dashboards in from Splunk,
  Sumo Logic, Elastic/Kibana, and Grafana — including Splunk SimpleXML
  tokens, drilldowns, `depends` gating and geo maps
  (`references/splunk-xml-advanced.md`).
- `cribl-stream-packs` — authors and modifies Cribl Stream Packs, with helper
  scripts for offline validation (`pack-validate.py`), `.crbl` packaging
  (`pack-build.sh`), and JSON⇄YAML conversion.
- `cribl-search-packs` — authors and modifies Cribl Search Packs, including
  Dispensary publication standards.
- `cribl-rest-collector-builder` — generates Cribl Stream REST collector and
  event-breaker configs from vendor API documentation.

### Notes

This plugin's skills were developed and used internally before being packaged
for public release; `1.0.0` marks the start of this repository's version
lineage rather than the skills' first version.
