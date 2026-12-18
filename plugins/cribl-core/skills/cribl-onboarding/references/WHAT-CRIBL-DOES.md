# What Cribl can do for you, with a recent video for each

Use this file to explain Cribl in plain language and to give the newcomer **a short, recent video for each point**. Pick the 3–5 rows that match their goal. Never paste the whole file.

**Freshness rule:** only recommend videos **published in the last 12 months**. Older videos show old UIs and features. Every video below was published between 2026-01 and 2026-12 (dates from YouTube and cribl.io, checked 2026-12-18). When this file is more than a year old, check dates before using a row, and look for newer videos on https://www.youtube.com/@Cribl/videos. Product pages (cribl.io/products/…) are living pages and are exempt from the rule.

Start with the vision in `VISION.md`; this file is the "how".

---

## The big picture

| Watch / read | Why |
|---|---|
| **[What is agentic telemetry?](https://cribl.io/blog/what-is-agentic-telemetry/)** (blog, see `VISION.md`) | Why Cribl exists. If they agree with it, Cribl is what they need |
| [CriblCon 2026 Keynote: The AI Platform for Telemetry](https://www.youtube.com/watch?v=WnVfUH7xGm4) (2026-09) | The full vision and the latest launches: Detect, StreamAI, Apps |
| [Platform-first telemetry that solves problems out of the box](https://www.youtube.com/watch?v=wPoJiqnwSIk) (2026-12) | Short: the platform idea |
| [Your telemetry is a durable asset. Your data is yours forever.](https://www.youtube.com/watch?v=m3idI4tuVzE) (2026-12) | Short: no lock-in |
| [Cribl platform overview](https://cribl.io/platform/) (living page) | Products and architecture on one page |

### The one-paragraph explanation

> Your security and IT teams generate huge volumes of logs, metrics, traces and events. Today every tool wants its own agent, its own format, its own expensive storage, and now its own AI copilot. Cribl sits in the middle as **one open control point you own**. It collects data once, shapes it (drops the noise, masks the PII, fixes the format), sends each tool exactly what it needs, keeps a cheap full-fidelity copy, and lets people *and* AI agents search it where it lives. You choose the tools; the data stays yours.

---

## Capability by capability

| Cribl can… | What that means for you | Watch (recent) |
|---|---|---|
| **Collect from endpoints and hosts** | One agent (Edge), managed centrally, instead of one per vendor | [Coffee Break Ep 1: Installing and getting data in with Edge](https://www.youtube.com/watch?v=mOALOitbTBU) (2026-08) |
| **Receive what you already send** | Syslog, Prometheus and more, without replacing the senders | [Ep 2: Setting up Syslog](https://www.youtube.com/watch?v=IPNH9ewwYfc) · [Ep 3: Prometheus Remote-Write](https://www.youtube.com/watch?v=EyaKHT8AZe0) (2026-09) |
| **Pull data from APIs** | Collect from SaaS and security APIs on a schedule | [Ep 4: Gathering REST data](https://www.youtube.com/watch?v=kG4AgRrqQ3o) (2026-09) |
| **Shape data in flight** | Add and remove fields, parse, drop noise, sample | [Ep 7: EVAL](https://www.youtube.com/watch?v=84EPMmoEtmw) · [Ep 8: DROP and PARSE](https://www.youtube.com/watch?v=lvHTDm0M9Cs) · [Ep 9: SAMPLE](https://www.youtube.com/watch?v=sTWBgys41TY) (2026-09) |
| **Reduce cost before you pay for it** | Send the expensive tool only what it needs | [Is your budget growing at the same rate as your data?](https://www.youtube.com/watch?v=Xz56hUZiux4) (2026-12) · [Ep 8: DROP and PARSE](https://www.youtube.com/watch?v=lvHTDm0M9Cs) |
| **Enrich with context** | Add asset owner, threat intel and the like with lookups | [Ep 10: Enriching data with LOOKUP](https://www.youtube.com/watch?v=_OrpVrgs-qw) (2026-09) |
| **Route anything anywhere** | Send the same data to many tools, or many sources to one | [Ep 12: Routes intro](https://www.youtube.com/watch?v=1balTWYiHTQ) · [Ep 13: Many-to-one](https://www.youtube.com/watch?v=goifMQtKlaI) · [Ep 14: One-to-many](https://www.youtube.com/watch?v=G2HB-CMmX6A) (2026-09) |
| **Deliver to any destination** | Splunk, Sentinel, Datadog, S3, Lake… | [Ep 6: Getting started with Destinations](https://www.youtube.com/watch?v=B7sgZoYNBc8) · [Ep 11: Destinations deep dive](https://www.youtube.com/watch?v=GKiTofZSNHI) (2026-09) |
| **Reuse proven content** | Packs: pre-built pipelines, samples and dashboards | [Ep 15: Routes part 4 and Cribl Packs](https://www.youtube.com/watch?v=ifL58wqWmiA) (2026-09) · [Search Pack for Windows](https://www.youtube.com/watch?v=VTgtfb6op1Y) (2026-01) |
| **Search data where it lives** | Ask questions of Lake, S3 and other tools without ingesting first | [Ep 5: Exploring Cribl Search](https://www.youtube.com/watch?v=z8I3hddMWJs) (2026-09) · [How Cribl Search uses AI to speed up log investigations](https://www.youtube.com/watch?v=ovTztiPOr4M) (2026-03) |
| **Investigate faster** | Notebooks and AI-assisted investigations | [How to investigate faster with Notebooks and Lakehouse](https://www.youtube.com/watch?v=CH7xcHAaDCA) (2026-01) · [Ep 17: Notebooks](https://www.youtube.com/watch?v=bqhmyne3BUY) (2026-09) · [Investigating incidents with Search, Copilot and Claude](https://www.youtube.com/watch?v=BneNcQPy93Q) (2026-03) |
| **Get data into Search fast** | The lakehouse engine for data you query most | [How to get data into the Cribl Search Lakehouse engine](https://www.youtube.com/watch?v=PUk0Qh4sGkU) (2026-05) |
| **Dashboards** | Visualise anything you can search | [Ep 16: Dashboards](https://www.youtube.com/watch?v=mZrpxIAHPro) (2026-09) |
| **Keep everything, cheaply** | Full-fidelity retention in open formats, on Cribl's or your own storage | [Inside Cribl Search and Lake (CriblCon 26)](https://www.youtube.com/watch?v=lkrhX_sZU04) (2026-10) · [Search Azure Blob in place with BYOS for Lake](https://www.youtube.com/watch?v=EeDTZCrM2l8) (2026-05) |
| **Detect threats on data in motion** | A new way to SIEM: detections on streaming data with investigations built in (Preview) | [Cribl Detect: A new way to SIEM](https://www.youtube.com/watch?v=gWYwgD2tpF8) (2026-10) · [Detection Workflows in Cribl Detect](https://www.youtube.com/watch?v=J1kVdy10srM) (2026-11) |
| **Detect on data at rest** | Sigma rules over S3, Azure Blob and GCS; spot missing logs | [Sigma detections with Search Packs](https://www.youtube.com/watch?v=FYHOTq0dCfg) · [Missing Logs Pack demo](https://www.youtube.com/watch?v=5fqYv0tJMqM) (2026-01) |
| **Govern and observe AI** | AI gateway, cost control and audit-ready AI telemetry | [The Cribl App for AI Observability](https://www.youtube.com/watch?v=xJgx054Dzko) (2026-12) · [Bridging observability gaps in the AI world](https://www.youtube.com/watch?v=iioT6AS7W3s) (2026-12) · [StreamAI solution brief](https://cribl.io/resources/sb/cribl-streamai/) |
| **Build your own UI** | Apps on your telemetry, inside Cribl, plus a Marketplace | [Speak apps into existence with the Cribl App Framework](https://www.youtube.com/watch?v=kRKcDf0RzBM) (2026-12) · [Building Apps on the Cribl Platform (CriblCon 26)](https://www.youtube.com/watch?v=sdffB0gZMUI) (2026-10) |
| **Run Cribl as code** | Terraform, APIs, GitOps instead of click-ops | [Telemetry as Code with the Cribl Terraform Provider](https://www.youtube.com/watch?v=tOPYqIMZg8I) (2026-11) |
| **See how Cribl itself is doing** | Health, data flows and alerts across your deployment | [Cribl Insights demo](https://www.youtube.com/watch?v=aFcgnYJ1zqM) (2026-01) |
| **Operate at enterprise scale** | Run Cribl as a shared platform | [The Blueprint for Sustainable Scale (CriblCon 26)](https://www.youtube.com/watch?v=kxsKjxs_DMY) (2026-10) |
| **Stay current** | What changed in each release | [What's new in Cribl 4.21](https://www.youtube.com/watch?v=pWLlszkjmQs) (2026-11) |

---

## By business outcome (for managers and buyers)

Lead with the outcome, then one video and one customer proof. Don't promise their numbers: results depend on their data.

| Business outcome | Explain it as | Watch | Customer proof (recent) |
|---|---|---|---|
| **Lower SIEM and observability cost** | "Stop paying premium prices to store noise. Send the tool what it needs; keep the rest cheaply." | [Is your budget growing at the same rate as your data?](https://www.youtube.com/watch?v=Xz56hUZiux4) | [Velera: from vendor lock-in to data freedom](https://www.youtube.com/watch?v=_oA1fZJiEEk) (2026-11) |
| **A modern SIEM without lock-in** | "Detect on data in motion, keep analysis separate from storage." | [The Problem with Legacy SIEMs... and a New Way Forward](https://www.youtube.com/watch?v=1EHLmZnXkfI) (2026-10) | [Copart: "Seconds, not hours"](https://www.youtube.com/watch?v=GyIU0YwuiCM) (2026-11) |
| **Modernise collection** | "One collection layer for logs, metrics and traces, with fewer agents." | [Hyper-scale data collection with Cribl Edge](https://www.youtube.com/watch?v=dU_K6Ngtwao) (2026-11) | [How UWM modernized log, metrics and traces ingestion](https://www.youtube.com/watch?v=2ClS2srj5Fs) · [PNNL: eliminating agents](https://www.youtube.com/watch?v=dnloN7cbT78) (2026-11) |
| **Get AI-ready** | "Your AI agents are only as good as the data they can reach." | [AI agents are only as smart as your data](https://www.youtube.com/watch?v=fArSQyT1Cgs) (2026-12) | [StoneX: an AI-ready telemetry foundation](https://www.youtube.com/watch?v=lvGQe-2QEow) (2026-10) |
| **Faster investigations and RCA** | "Search across every store from one place; let agents do the legwork with evidence." | [Enterprise Scale RCA with Cribl & AI](https://www.youtube.com/watch?v=UWPcUSYTvyM) (2026-10) | [Live-Fire Lessons: incident response with Search and Notebooks](https://www.youtube.com/watch?v=8-L19_AjN1U) (2026-10) |
| **Reuse data across teams** | "Collect once, use many: the same pipeline feeds security, IT and asset inventory." | [Ep 14: Routes one-to-many](https://www.youtube.com/watch?v=G2HB-CMmX6A) | [Collect once, use many: a 35,000-device CMDB](https://www.youtube.com/watch?v=bujf8qhzUIY) (2026-11) |
| **Control AI cost and risk** | "Route every model call through one gateway that tracks cost and records what happened." | [The Cribl App for AI Observability](https://www.youtube.com/watch?v=xJgx054Dzko) | [Building and governing AI workflows at scale](https://www.youtube.com/watch?v=T17FKX6oaQs) (2026-11) |

---

## How to present it

```
## What Cribl can do for you — <their goal>

<one-paragraph explanation, adapted to their stack>

| Cribl can… | For you, that means… | Watch (recent, ≈2–10 min) |
|---|---|---|
| <capability> | <their outcome, using their tool names> | <video link> |
| … (3–5 rows) |

**Seen it working elsewhere:** <one customer video from the outcome table>
**The why:** What is agentic telemetry? — https://cribl.io/blog/what-is-agentic-telemetry/
```

Keep it to 3–5 rows. Put the most relevant capability first, and use their own tool names ("before it reaches Splunk", "next to your Datadog agents"). For a newcomer who wants the basics in order, the **Cribl On Your Coffee Break** playlist (episodes 1–20, Sept 2026) is the best single recommendation: https://www.youtube.com/playlist?list=PLQemen2vk_As
