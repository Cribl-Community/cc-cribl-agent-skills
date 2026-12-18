# What Cribl can do for you, with a video for each

Use this file to explain Cribl in plain language and to give the newcomer **a short video for each point**. Pick the 3–5 rows that match their goal. Never paste the whole file.

Every link below is a public page on cribl.io. All were checked and loading on 2026-12-18. If one 404s, send them to the video hub (https://cribl.io/resources/videos/) instead of guessing a new URL.

---

## Start here: the big picture

| Watch | Why |
|---|---|
| [Cribl platform overview](https://cribl.io/platform/) (overview video on the page) | What Cribl is, in a few minutes: one vendor-neutral layer for all telemetry |
| [Why customers love Cribl](https://cribl.io/resources/vd/why-customers-love-cribl/) | Customers explain the value in their own words |
| [CriblCon 26 keynote](https://cribl.io/resources/vd/criblcon-26-keynote/) | The full vision and the latest launches (Detect, StreamAI, Apps), for people with an hour |
| [Video hub](https://cribl.io/resources/videos/) | Every concept, demo and customer video in one place |

### The one-paragraph explanation

> Your security and IT teams generate huge volumes of logs, metrics, traces and events, and today every tool wants its own agent, its own format and its own expensive storage. Cribl sits in the middle as **one control point you own**. It collects data once, shapes it (drops the noise, masks the PII, fixes the format), sends each tool exactly what it needs, keeps a cheap full copy, and lets you search data where it lives. You choose the tools; the data stays yours.

---

## Capability by capability

Explain each in one or two sentences of *their* outcome, then give the video.

| Cribl can… | What that means for you | Watch |
|---|---|---|
| **Collect from anywhere** | Pull data from APIs, object stores and databases on a schedule, or re-ingest archived data whenever you need it | [Concept: Collect](https://cribl.io/resources/vd/cribl-concept-collect/) |
| **Receive any format** | Accept syslog, Splunk forwarders, HTTP, Kafka, cloud feeds and OTel without replacing what sends it | [Concept: Receive](https://cribl.io/resources/vd/cribl-concept-receive/) |
| **Reduce data before you pay for it** | Drop, sample, deduplicate and aggregate in flight, so the SIEM or APM indexes only what's useful | [Concept: Data Reduction](https://cribl.io/resources/vd/cribl-concept-data-reduction/) · [use case page](https://cribl.io/solutions/use-cases/reduce-size-of-data/) |
| **Shape and enrich** | Fix formats, flatten nested JSON, mask PII, and add context such as asset owner or threat intel | [Concept: Pipelines](https://cribl.io/resources/vd/cribl-concept-pipelines/) · [Concept: Lookups](https://cribl.io/resources/vd/cribl-concept-lookups/) |
| **Route anything anywhere** | Send the same data to several tools, each in the format it wants; change tools without touching sources | [Concept: Route](https://cribl.io/resources/vd/cribl-concept-routing/) |
| **Reuse proven content** | Install Packs, which are pre-built pipelines and samples for common sources, instead of starting from scratch | [Concept: Packs](https://cribl.io/resources/vd/cribl-concepts-packs/) |
| **Give each team its own space** | Stream Projects let teams subscribe to the data they need without stepping on each other | [Concept: Stream Projects](https://cribl.io/resources/vd/cribl-concept-stream-projects/) |
| **Collect at the source** | One lightweight agent, managed centrally as Fleets, instead of one agent per vendor | [Concept: Edge](https://cribl.io/resources/vd/cribl-concept-edge/) · [Search the Edge](https://cribl.io/resources/vd/cribl-concept-search-the-edge/) |
| **Search data where it lives** | Ask questions of Lake, S3, APIs and other tools without ingesting first | [Concept: Search](https://cribl.io/resources/vd/cribl-concept-search/) · [Meet the new Cribl Search](https://cribl.io/resources/vd/meet-the-new-cribl-search-faster-investigations-with-ai/) |
| **Investigate faster** | Notebooks and AI-assisted investigations bring queries, context and notes into one place | [Search demo: security investigation](https://cribl.io/resources/vd/cribl-search-demo-security-investigation/) · [Notebooks demo](https://cribl.io/resources/vd/cribl-notebooks-demo-powered-by-lakehouse/) |
| **Get data into Search fast** | Ingest into the lakehouse engine for the data you query most | [Search demo: getting data in](https://cribl.io/resources/vd/cribl-search-demo-getting-data-in/) |
| **Keep everything, cheaply** | Full-fidelity retention in open formats, searchable and replayable on demand | [Concept: Cribl Lake](https://cribl.io/resources/vd/cribl-concept-cribl-lake/) · [Lake lightboard](https://cribl.io/resources/vd/cribl-lake-lightboard-video/) |
| **Tier your data** | Hot data in the expensive tool, the rest in cheap storage, replayed when needed | [Interactive demo: data tiering](https://cribl.io/demo/data-tiering/) |
| **Detect threats on data in motion** | A new way to SIEM: detections on streaming data, with investigations built in (Preview) | [Cribl Detect: a new way to SIEM](https://cribl.io/resources/vd/cribl-detect-a-new-way-to-siem/) |
| **Govern AI traffic** | One AI gateway and model router with cost control and audit-ready AI telemetry | [StreamAI solution brief](https://cribl.io/resources/sb/cribl-streamai/) · [AI observability](https://cribl.io/solutions/initiatives/ai-observability/) |
| **Build your own UI** | Custom apps on your telemetry, inside Cribl, plus a Marketplace of ready-made apps | [Webinar: building apps on Cribl](https://cribl.io/resources/wbn/app-building-overview/) |
| **Run it without running it** | Cribl.Cloud manages the control plane, upgrades and scaling | [Concept: Cribl.Cloud](https://cribl.io/resources/vd/cribl-concept-cribl-cloud/) · [Distributed deployment architecture](https://cribl.io/resources/vd/distributed-deployment-architecture/) |
| **See how Cribl itself is doing** | Health, data flow and alerting across your Cribl deployment | [Cribl Insights demo](https://cribl.io/resources/vd/cribl-insights-demo/) |
| **Stay in control** | Role-based access and config managed as code with Git | [Concept: RBAC](https://cribl.io/resources/vd/cribl-concept-role-based-access-control/) · [Concept: GitOps](https://cribl.io/resources/vd/cribl-concept-gitops/) |

---

## By business outcome (for managers and buyers)

Lead with the outcome, then one concept video and one customer proof. Don't promise their numbers: results depend on their data.

| Business outcome | Explain it as | Concept video | Proof |
|---|---|---|---|
| **Lower SIEM and observability cost** | "Stop paying premium prices to store noise. Send the tool what it needs; keep the rest cheaply." | [Data Reduction](https://cribl.io/resources/vd/cribl-concept-data-reduction/) | [ServiceNow on cutting storage and licensing cost](https://cribl.io/resources/vd/service-now-customer-video-scott-burger/) |
| **Migrate tools without a big-bang project** | "Feed old and new tools in parallel, translate formats in flight, cut over when ready." | [Route](https://cribl.io/resources/vd/cribl-concept-routing/) | [SIEM migration in 68 days](https://cribl.io/resources/vd/siem-migration-in-68-days/) |
| **Get the most from the tools you have** | "Cleaner, smaller, enriched data makes every downstream tool faster and cheaper." | [Tool Optimization](https://cribl.io/resources/vd/cribl-concept-tool-optimization/) | [Why customers love Cribl](https://cribl.io/resources/vd/why-customers-love-cribl/) |
| **Evaluate new tools freely** | "Try a new analytics tool on real data by routing a copy, with no re-instrumentation." | [Tool Evaluation](https://cribl.io/resources/vd/cribl-concepts-tool-evaluation/) | [Interactive Demo Center](https://cribl.io/demo/center/) |
| **Meet retention and compliance rules** | "Keep years of full-fidelity data at object-storage cost, and mask sensitive fields before they leave." | [Compliance](https://cribl.io/resources/vd/cribl-concept-compliance/) | [Lake lightboard](https://cribl.io/resources/vd/cribl-lake-lightboard-video/) |
| **Faster security investigations** | "Search across every store from one place, without moving data first." | [Search](https://cribl.io/resources/vd/cribl-concept-search/) | [Security investigation demo](https://cribl.io/resources/vd/cribl-search-demo-security-investigation/) |
| **A modern SIEM without lock-in** | "Detect on data in motion and keep analysis separate from storage." | [Detect: a new way to SIEM](https://cribl.io/resources/vd/cribl-detect-a-new-way-to-siem/) | [Detect product page](https://cribl.io/products/detect/) |
| **Control AI cost and risk** | "Route every model call through one gateway that tracks cost and records what happened." | [StreamAI solution brief](https://cribl.io/resources/sb/cribl-streamai/) | [AI observability](https://cribl.io/solutions/initiatives/ai-observability/) |

---

## How to present it

```
## What Cribl can do for you — <their goal>

<one-paragraph explanation, adapted to their stack>

| Cribl can… | For you, that means… | Watch (≈2–5 min) |
|---|---|---|
| <capability> | <their outcome, using their tool names> | <video link> |
| … (3–5 rows) |

**Seen it working elsewhere:** <one customer video from the outcome table>
**Want the full picture?** <platform overview or keynote>
```

Keep it to 3–5 rows. Put the most relevant capability first, and use their own tool names ("before it reaches Splunk", "next to your Datadog agents").
