# The Cribl products, explained for a newcomer

Cribl calls itself **the AI Platform for Telemetry**: one vendor-neutral layer to collect, shape, route, store, search and act on IT, security and AI telemetry, without locking the data into any single analytics tool.

The mental model that helps newcomers most:

```
   sources ──►  EDGE (collect at the source)  ──►  STREAM (shape and route in flight)  ──►  any destination
                                                         │                                   (SIEM, APM, S3…)
                                                         ▼
                                                    LAKE (cheap, open storage)
                                                         │
                               SEARCH (query data where it lives: Lake, S3, APIs, other tools)
                                                         │
                            DETECT (security detections)   ·   APPS (your own UI and workflows)

   STREAMAI: the same idea applied to AI traffic, an AI gateway that routes every model call and records it as telemetry
```

Everything is managed from one place in **Cribl.Cloud** (or a self-hosted Leader for Stream and Edge).

---

## Cribl Stream

**What it is:** a telemetry pipeline that sits between data sources and destinations. It receives data (syslog, Splunk forwarders, HTTP, Kafka, cloud services, OTel and many more), transforms it with Pipelines of Functions, and routes it to one or many destinations.

**Problems it solves:** paying to index noise, being locked into one tool's agents and formats, needing the same data in several tools, redacting PII before it leaves, migrating tools without touching every source.

**Key ideas to learn first:** Sources → Routes → Pipelines → Destinations; Functions (Parser, Eval, Mask, Drop, Aggregate, Lookup); Packs (shareable bundles of pipelines); Replay (send stored data back through Stream later).

**Runs:** Cribl.Cloud (Cribl-managed or hybrid Workers) or self-hosted.
**Start with:** the Cribl Stream Sandbox course.

## Cribl Edge

**What it is:** a lightweight agent for Linux, Windows, macOS and Kubernetes that collects logs, metrics and system state at the source, managed centrally as **Fleets**.

**Problems it solves:** too many vendor agents, no central control over what endpoints send, wanting to filter and shape data before it crosses the network.

**Runs:** Edge Nodes on their hosts, managed from Cribl.Cloud or a self-hosted Leader. The free plan allows one Fleet.
**Start with:** the Edge Sandbox from the Try Cribl page.

## Cribl Search

**What it is:** an investigation and analytics engine that queries data **where it lives**: Cribl Lake, object stores such as S3, APIs, and other tools. It uses a KQL-style query language, and adds dashboards, notebooks, alerts and AI-assisted investigations. Its lakehouse engine adds fast, ingested datasets for frequently searched data.

**Problems it solves:** having to ingest everything into an expensive tool before you can ask a question; data spread across many stores.

**Runs:** Cribl.Cloud only.
**Start with:** the Cribl Search Sandbox course, or `dataset="cribl_search_sample"` in a free Cloud org.

## Cribl Lake

**What it is:** an open, managed data lake for long-term, full-fidelity storage, in open formats (including Parquet), searchable with Cribl Search. You can also bring your own storage location.

**Problems it solves:** retention that is too expensive in the SIEM, compliance holds, "we dropped that data and now we need it".

**Runs:** Cribl.Cloud only. Default Datasets include `default_logs`, `default_metrics`, `default_events` and `default_spans`. The free plan includes 50 GB of Lake capacity.
**Start with:** the Cribl Lake Sandbox course.

## Cribl Detect

**What it is:** Cribl's "new way to SIEM": security detections that run on data **as it streams** (single-event detections, before storage) and correlation detections in Cribl Search, plus detection templates, a Detection Lab, findings and investigations.

**Problems it solves:** SIEM cost forcing teams to drop data they need for detection, slow investigations across scattered data.

**Runs:** Cribl.Cloud. It is a **Preview** feature, so access depends on enablement, and it is not recommended for production yet. Say this plainly.
**Start with:** the Cribl Detect product page and overview video; register interest from the Try Cribl page (a Detect Sandbox is announced as coming soon).

## Cribl StreamAI

**What it is:** an enterprise **AI gateway and model router**. Applications send their model calls through StreamAI, which routes each prompt to an appropriate model, applies budget and access controls, and produces normalised, audit-ready AI telemetry that flows into the rest of Cribl.

**Problems it solves:** runaway AI spend, no visibility into who calls which model with what, AI activity kept separate from the rest of the security and IT telemetry.

**Start with:** the StreamAI product page and the StreamAI docs. Pair it with the **Cribl App for AI Observability** for reporting.

## Cribl Apps, Marketplace and ADE

**What it is:** an app framework that runs custom applications **inside** Cribl.Cloud, on the data Cribl already manages, plus the **Cribl Marketplace** to install apps from Cribl, partners and the community, and the **ADE** (Agentic Development Environment) to build apps and agents by describing them in plain language.

See `APPS.md`.

## Cribl AI (Copilot)

**What it is:** AI assistance built into the products: write pipelines, expressions and queries in natural language, AI-assisted investigations in Search, and the **Cribl MCP server**, which lets AI assistants work with a Cribl deployment. There is a Copilot Sandbox course.

## Cribl Guard and Cribl Insights

- **Guard** finds and protects sensitive data (credit cards, national ID numbers and similar) as it flows through Stream.
- **Insights** gives visibility and analytics across a Cribl deployment.

Mention them only when the goal calls for them (PII or compliance → Guard; operating Cribl at scale → Insights).

---

## Free tier at a glance (Cribl.Cloud Free)

As published on the pricing page and in the docs; always point to cribl.io/pricing for the current table.

- Up to **1 TB/day** of data throughput, no credit card, no license, nothing to install
- **1** Worker Group (Stream), **1** Fleet (Edge), up to **100** Edge Nodes
- **50 GB** Lake capacity, **10** Search executors
- One active free Organization per user
- Hybrid (customer-managed) Workers, multiple Worker Groups, SSO (OIDC/SAML) and KMS need an **Enterprise** plan

Self-hosted software is also free to download, for Stream up to 1 TB/day and Edge up to 100 nodes.
