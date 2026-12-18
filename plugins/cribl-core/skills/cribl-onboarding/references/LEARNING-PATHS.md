# Learning paths — from first click to certified

## Cribl University in one paragraph

Cribl University (https://university.cribl.io/) is **free**: self-paced courses, hands-on labs and certifications, with 60+ hours of content and 20K+ registered learners. It also runs **LIVE! Learning** instructor-led workshops (virtual and in person) and **Continuing Education** tracks: *Introduction to Cribl*, *Criblets* (short topic videos), *Advanced Troubleshooting* and *Cribl 101s*. The **Cribl U YouTube channel** has bite-sized how-tos.

## The certification ladder

| Level | Certification | Length (self-study) | Prerequisite | Who it's for |
|---|---|---|---|---|
| 1 | **Cribl Certified User** | ~4–7 hours | none | Everyone. Covers deployment options, Stream/Edge/Search/Lake basics, queries, pipelines |
| 2 | **Cribl Certified Admin – Stream** | ~16–22 hours | CC User | Whoever will run Stream |
| 2 | **Cribl Certified Admin – Edge** | ~10–12 hours | CC User | Whoever will run Edge Fleets |
| 3 | **Cribl Certified Engineer** | ~10 hours | all Admin certs | Architects designing Cribl solutions |
| — | **CCSC** (Certified Service Consultant) | ~17–21 hours | all of the above | Partners only |

Durations are Cribl University's published estimates; check the site for current curricula.

---

## 30-day paths

Each path assumes about 30 minutes a day. Adjust to the person.

### Security engineer / SOC

| Week | Do |
|---|---|
| 1 | Platform overview video → Stream Sandbox → free Cloud org → 10-minute quickstart (focus on the Mask and Drop steps) |
| 2 | Start **CC User**. Install a Pack for their noisiest source (firewall, Windows events, EDR) from packs.cribl.io and measure the reduction on its sample data |
| 3 | Search Sandbox + "Search Operators" deep dive. Watch the Detect overview and the security-investigation Search demo |
| 4 | "Archiving to Object Storage" tutorial: design a "full copy to Lake, slim copy to SIEM" route. Finish **CC User** |

### Observability / SRE / platform

| Week | Do |
|---|---|
| 1 | Overview video → Stream Sandbox → free Cloud org → quickstart |
| 2 | Start **CC User**. Read the OpenTelemetry Source and Destination docs; route one signal to two backends |
| 3 | Edge Sandbox: plan one Fleet for a host group or Kubernetes cluster. "Data Tiering" deep dive |
| 4 | Build a Search dashboard over `default_metrics` or their own data. Finish **CC User**, then plan **Admin – Stream** or **Admin – Edge** |

### IT ops / NetOps

| Week | Do |
|---|---|
| 1 | Overview video → Stream Sandbox → free Cloud org → quickstart using a syslog Datagen sample |
| 2 | Start **CC User**. Send real syslog to one of the pre-enabled Cloud Sources |
| 3 | Edge Sandbox, for Windows and Linux host collection |
| 4 | Lake Sandbox, retention design. Finish **CC User** |

### Data engineer / developer

| Week | Do |
|---|---|
| 1 | Search Sandbox → free Cloud org → quickstart Stage 2 (`cribl_search_sample`) → the rest of the quickstart |
| 2 | "REST API Collector" deep dive; Cribl as Code / API docs (https://docs.cribl.io/cribl-as-code/) |
| 3 | Apps quickstart: build one read-only app in the ADE or locally (see `APPS.md`) |
| 4 | Connect an AI assistant through the Cribl MCP server (docs under Cribl AI). Finish **CC User** |

### Manager / buyer

| Week | Do |
|---|---|
| 1 | Platform overview video, two interactive demos at https://cribl.io/demo/center/ that match the team's goal, and the pricing page |
| 2 | Ask the team to run the 10-minute quickstart and report one number: GB in vs out |
| 3 | Read the Cloud vs self-hosted page and one reference architecture; list constraints (residency, FedRAMP, air-gap) |
| 4 | Book a call with Cribl for sizing and a guided evaluation with their own data |

### Student / career-changer

Stream Sandbox → **CC User** → free Cloud org as a personal lab → **Admin – Stream** → share a small Pack or App with the community. Certifications are free, so the badge costs only time.

---

## Habits that speed people up

- **Use the free Cloud org as a permanent lab.** Sandboxes are temporary; the free org stays.
- **Capture before you build.** Always capture sample data in the pipeline pane and work against the live preview.
- **Commit & Deploy** after every change on Cloud.
- **Start from a Pack** for any common source; don't hand-write what the Dispensary already has.
- **Ask early** in the Community Slack: Cribl engineers answer there.
- **Keep a feed:** follow the Cribl blog (https://cribl.io/blog/) and subscribe to the Cribl YouTube channel (https://www.youtube.com/@Cribl). The "On Release Days We Wear Teal" playlist covers each release.
