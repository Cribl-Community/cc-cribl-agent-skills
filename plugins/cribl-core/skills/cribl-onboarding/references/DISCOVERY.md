# Discovery — understand the newcomer before recommending anything

## The four intake questions

Ask them together, in one message, and accept one-line answers or "skip".

1. **Role** — security / SOC, observability / SRE / platform, IT ops / NetOps, data engineering, developer, manager / buyer, student or career-changer, partner.
2. **Goal** — what outcome would make this worth their time? Offer examples from the goal map below so they can point at one.
3. **Today's stack** — what collects, stores and analyses data now?
4. **Starting point and constraints** — never touched Cribl / tried a Sandbox / have a Cloud org / running it already. Any air-gap, FedRAMP, data-residency or "data must stay in our cloud account" rule?

### Good follow-ups (only if the answer is vague)

- "If this works, what number changes? GB/day into your SIEM, days of retention, time to answer an incident question, or the number of tools?"
- "Which data source hurts most today — firewall, Windows events, cloud logs, Kubernetes, endpoint?"
- "Is there a deadline — a license renewal, a migration, a compliance audit?"
- "Who else has to be convinced — security, finance, platform team?"

Stop asking once you can pick a row in the goal map. Discovery is a means, not the deliverable.

---

## Persona shortcuts

| Persona | Lead with | First Sandbox | First University step |
|---|---|---|---|
| Security engineer / SOC | SIEM cost, keeping full-fidelity data, OCSF normalisation, investigations | Cribl Stream | Cribl Certified User |
| Observability / SRE / platform | Tool sprawl, OTel, routing to many backends, metrics cost | Cribl Stream | Cribl Certified User |
| IT ops / NetOps | Syslog, SNMP, NetFlow, Windows events, one collection layer | Cribl Stream, then Edge demo | Cribl Certified User |
| Data engineer | Formats, Parquet in Lake, search-in-place on S3, APIs | Cribl Search | Cribl Certified User |
| Developer / app builder | App Platform, APIs, Cribl as Code, MCP server | Cribl Search, then Apps quickstart | Introduction to Cribl |
| Manager / buyer | Cost control, no lock-in, time to value, free tier | Interactive Demo Center (no hands-on needed) | Introduction to Cribl |
| Student / career-changer | Free certifications employers recognise | Cribl Stream | Cribl Certified User |
| Partner | Same as their customers' persona, plus partner accreditations | Cribl Stream | Partner accreditations (partner portal) |

---

## Goal → products → first steps

| Their goal | Products that matter | First hands-on step | What success looks like |
|---|---|---|---|
| **Cut SIEM / observability ingest cost** | Stream (reduce, route), Lake (cheap full-fidelity copy) | Stream Sandbox, then Datagen + Drop/Aggregate in the quickstart | GB/day reduced at the destination, with nothing they need lost |
| **Migrate SIEM or observability tool** (e.g. Splunk → Sentinel) | Stream (dual-write and translate during cutover), Packs | Stream Sandbox; Packs Dispensary for their sources | Both tools fed in parallel, cutover without re-instrumenting sources |
| **Keep more data for longer / compliance retention** | Lake (or their own S3/Blob/GCS), Stream, Replay, Search | Lake Sandbox; "Archiving to Object Storage" Sandbox tutorial | Months of retention at object-storage cost, replayable on demand |
| **Search data where it lives** (S3, Lake, APIs, other tools) | Search | Search Sandbox; `cribl_search_sample` in the quickstart | An investigation question answered without ingesting first |
| **A new way to SIEM / detections on data in motion** | Detect (Preview), Search, Lake, Stream | Detect overview video; Search Sandbox | Detections running on streaming data, investigations in one place |
| **Collect from endpoints, servers, Kubernetes** | Edge (agent and Fleets), Stream | Edge Sandbox | A Fleet managed centrally, data shaped at the source |
| **Normalise data (OCSF, CIM, ECS)** | Stream, Packs | Stream Sandbox; OCSF Packs on the Dispensary | Each source mapped once, every destination gets the schema it needs |
| **Pull data from SaaS / security APIs** | Stream REST Collector | "REST API Collector" Sandbox deep dive | One API source collected on a schedule with state tracking |
| **Govern and observe AI / LLM traffic** | StreamAI (AI gateway and model router), App for AI Observability | StreamAI product page and overview | AI calls routed through one gateway with cost and usage telemetry |
| **Build a custom UI or workflow on their telemetry** | App Platform, Marketplace, ADE | Apps quickstart in docs | An installed app their team uses instead of a spreadsheet or static dashboard |
| **Just learning / career growth** | Stream first, then Search and Edge | Stream Sandbox | Cribl Certified User badge |

---

## Default path (they said "skip" or "just show me")

1. Read **What is agentic telemetry?** (https://cribl.io/blog/what-is-agentic-telemetry/) and run the vision check in `VISION.md`.
2. Watch the CriblCon 2026 keynote or the platform overview, and step through one interactive demo.
3. Do the **Cribl Stream** Sandbox course.
4. Sign up for the free Cribl.Cloud tier and run the 10-minute quickstart.
5. Enrol in Cribl University and start **Cribl Certified User**, and watch *Cribl On Your Coffee Break* episodes 1–20 alongside.
6. Join the Cribl Community Slack.

---

## Signals worth flagging

Mention these gently — they change the recommendation:

- **Air-gapped or no-internet network** → self-hosted Stream/Edge; Search and Lake (Cloud-only) are off the table. See `ARCHITECTURE.md`.
- **US federal / FedRAMP** → point to Cribl.Cloud Government docs; don't assume commercial Cloud.
- **"Data can't leave our network"** → usually solved by **hybrid** (Cribl-managed Leader, their own Workers), not by going fully self-hosted. Explain the control plane vs data plane split.
- **Very high volume from day one** (multi-TB/day) → free tier is for learning; they'll want to talk to Cribl about an Enterprise plan and sizing.
- **They already run Cribl** → skip the intro; go to learning paths, Packs, and the specialist skills.
