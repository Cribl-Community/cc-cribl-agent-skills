# Cribl Agent Skills

Claude Code plugins that give Claude working expertise in the [Cribl](https://cribl.io) product suite — Stream, Edge, Search, Lake — plus the authoring workflows that go with it: dashboards, Stream and Search Packs, and REST collector configs.

Answers come from the **live official docs** (`docs.cribl.io`), not from model memory, so guidance tracks the current product rather than a training cutoff.

## Installation

> **Installed before 1.0.5?** This repo was renamed from `claude-cribl-core-plugins` to `cc-cribl-agent-skills`, and so was the marketplace. The old marketplace entry no longer updates. Remove it and add the new one (run these in a terminal, or drop the `claude ` prefix inside Claude Code):
>
> ```bash
> claude plugin marketplace remove claude-cribl-core-plugins
> claude plugin marketplace add Cribl-Community/cc-cribl-agent-skills
> claude plugin install cribl-core@cc-cribl-agent-skills
> claude plugin install app-creation@cc-cribl-agent-skills   # only if you used it
> ```

Inside Claude Code, run:

```
/plugin marketplace add Cribl-Community/cc-cribl-agent-skills
/plugin install cribl-core@cc-cribl-agent-skills
/plugin install app-creation@cc-cribl-agent-skills
```

Then `/reload-plugins` (or restart Claude Code). That's it — the skills below are available. Install only the plugins you need: `app-creation` is for authoring Cribl Apps.

Or from a terminal:

```bash
claude plugin marketplace add Cribl-Community/cc-cribl-agent-skills
claude plugin install cribl-core@cc-cribl-agent-skills
claude plugin install app-creation@cc-cribl-agent-skills
```

Prefer the menus? Run `/plugin` → **Marketplaces** → **Add Marketplace**, paste `https://github.com/Cribl-Community/cc-cribl-agent-skills`, then install `cribl-core` and/or `app-creation`.

> **Already installed `app-creation` from `claude-cribl-app-plugins`?** It is the same plugin. Keep one copy, or every app skill shows up twice — e.g. `claude plugin uninstall app-creation@claude-cribl-app-plugins` before installing it from here.

### Updating

```bash
claude plugin marketplace update cc-cribl-agent-skills
claude plugin update cribl-core@cc-cribl-agent-skills
claude plugin update app-creation@cc-cribl-agent-skills
```

Releases are listed in [CHANGELOG.md](./CHANGELOG.md). For more on plugin management, see the [Claude Code documentation](https://docs.claude.com/en/docs/claude-code/plugins).

## Plugins

| Plugin | Description |
|--------|-------------|
| **[cribl-core](./plugins/cribl-core/README.md)** | Cribl product expertise and authoring workflows. Answers product questions from live Cribl docs, builds and migrates Cribl Search dashboards, authors Stream and Search Packs, generates REST collector configs from API documentation, troubleshoots Cribl deployments from logs and metrics, and onboards Cribl newcomers. |
| **[app-creation](https://github.com/Cribl-Community/claude-cribl-app-plugins/tree/main/plugins/app-creation)** | Author Cribl Apps: `app-questions` → `app-brief` → `app-validate` → `app-implement`. Maintained in [claude-cribl-app-plugins](https://github.com/Cribl-Community/claude-cribl-app-plugins) and linked into this marketplace, so you get the latest from that repo — file issues and PRs there. |

## Skills

Installing `cribl-core` gives you six skills:

| Skill | Use it to |
|-------|-----------|
| `cribl-product-skills` | Ask anything about Stream, Edge, Search, Lake, or the APIs. Reads the current docs via the Cribl AI-agent index (`llms.txt`) with a one-week local cache. |
| `cribl-dashboard-builder` | Build, test, and deploy Cribl Search dashboards — including native and Viz-Lab schemas — and migrate dashboards in from Splunk, Sumo Logic, Kibana, or Grafana. |
| `cribl-stream-packs` | Author and modify Cribl Stream Packs: pipeline YAML, routes, sources/destinations, OCSF/CIM/CSL normalization, `vars.yml`, packaging, and API deploy. |
| `cribl-search-packs` | Author and modify Cribl Search Packs: dashboards, saved searches, Datatypes, macros, lookups, `pack(…)` references, and `.crbl` packaging. |
| `cribl-rest-collector-builder` | Turn a vendor's API docs into ready-to-import `collector.json` and `breaker.json` for a Cribl Stream REST collector. |
| `cribl-troubleshoot` | Diagnose Stream, Edge, Search and Lake problems from logs, metrics, config and diag bundles: six phases of evidence-first triage, symptom playbooks, and a lookup for Cribl log lines, metrics and error strings. |
| `cribl-onboarding` | Get a newcomer started with Cribl: asks what they want to achieve, explains what Cribl can do for them with a cribl.io video per capability, and builds a personal path — Sandboxes, the free Cribl.Cloud tier, Cribl University, a 10-minute setup on sample data, Cloud vs hybrid vs self-hosted, and the App Marketplace. |

Skills activate automatically when your request matches, or you can invoke one directly — `/cribl-stream-packs`, `/cribl-dashboard-builder`, and so on.

## Requirements

- **Claude Code** (any recent version with plugin support)
- **Python 3** — for the docs cache helper and the Pack validation/conversion scripts
- **GNU tar** (`gtar`) — only if you package Packs on macOS: `brew install gnu-tar`. The OS-default BSD `tar` silently produces `.crbl` archives that Cribl refuses to install.
- **A Cribl deployment** — needed only for the steps that deploy or test against a live org. Authoring works offline.

Nothing here requires credentials to be stored. Deploy steps prompt for, or read, your own Cribl Cloud OAuth client credentials at the time you run them.

## Quick Links

- **[Cribl Docs](https://docs.cribl.io)** — official product documentation
- **[Cribl Packs Dispensary](https://packs.cribl.io/)** — published Packs
- **[criblpacks](https://github.com/criblpacks)** — Pack source examples
- **[Cribl Community](https://github.com/Cribl-Community)** — community-maintained tooling
- **[claude-cribl-app-plugins](https://github.com/Cribl-Community/claude-cribl-app-plugins)** — companion plugins for authoring Cribl **Apps**

## Contributing

See [CONTRIBUTING.md](./CONTRIBUTING.md). Pull requests should keep `claude plugin validate . --strict` green.

## License

[Apache 2.0](./LICENSE)

---

For more detail on a plugin, see its own README.
