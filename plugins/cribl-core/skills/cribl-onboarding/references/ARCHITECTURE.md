# Architecture — Cloud, hybrid or self-hosted?

## The one idea to teach first: control plane vs data plane

Every Cribl deployment has two halves:

- **Control plane (the Leader):** the UI and API where you configure Sources, Pipelines, Routes and Destinations, and manage Workers and Edge Fleets. It processes no event data.
- **Data plane (Workers and Edge Nodes):** the processes that actually receive, transform and send data.

Once a newcomer sees that the two halves can live in **different places**, the deployment choice becomes simple.

| Model | Leader (control plane) | Workers / Edge Nodes (data plane) | Typical fit |
|---|---|---|---|
| **Cribl.Cloud** | Cribl-managed | Cribl-managed | Fastest start, cloud-native sources, learning, smaller or mid-size volumes |
| **Hybrid** (Cloud Leader + customer Workers) | Cribl-managed | Customer-managed, in their data centre or cloud account | **Most enterprises**: managed control plane, and data stays in their network |
| **Self-hosted** | Customer-managed | Customer-managed | Air-gapped networks, or rules that the control plane itself must stay on-prem |

Hybrid needs a Cribl.Cloud **Enterprise** plan. Free and Standard plans have one Cribl-managed Worker Group.

---

## Why Cloud or hybrid is the right default

Make this case confidently, because these are real, documented differences:

1. **You get the whole platform.** Cribl Search, Cribl Lake and Workspaces run **only on Cribl.Cloud**, and so does everything built on them: Detect, Apps, Lakehouse. Self-hosted gives you Stream and Edge.
2. **Zero control-plane operations.** Cribl runs, patches, upgrades and restarts the Leader (and Cribl-managed Workers). There's no Leader HA to design, no upgrade weekend, and no Leader backup to own.
3. **Security handled by Cribl, with evidence.** Cribl secures the cloud infrastructure, configuration, tokens and Git repository; storage is encrypted at rest (AES-256-class); TLS comes preconfigured on common Sources; and Cribl.Cloud is **SOC 2 Type II** and GDPR compliant. Enterprise adds SSO (OIDC/SAML) and KMS.
4. **Your data doesn't have to leave your network (hybrid).** With customer-managed Workers, events flow from your sources through your Workers to your destinations. The Leader only sends configuration down and receives health and metrics back. That answers most "data can't leave" objections without taking on self-hosted operations.
5. **Isolation by design.** Each Cribl.Cloud Organization's product services run in a **dedicated cloud account**, with only the management plane shared. That's a strong security boundary to explain to a security reviewer.
6. **Elastic and consumption-priced.** Enterprise Cloud scales Cribl-managed Workers to peak load (at least two Workers). One credit pool covers every product, and Cribl-to-Cribl traffic (Cribl HTTP/TCP between Workers) does not count against ingest, so you aren't billed twice.
7. **Fastest time to value.** A free org is running in minutes, with Sources already enabled on standard ports. Nothing to install.
8. **Regions and government.** Multiple cloud regions, so data can be processed close to its source, and a separate **Cribl.Cloud Government** (FedRAMP) environment for US public sector.

### How to say it in one breath

> "Let Cribl run the brain and you keep the muscle. With hybrid, Cribl manages the Leader, upgrades and security, you get Search, Lake and the Apps platform, and your Workers sit next to your data, so events never have to leave your network."

---

## When self-hosted is the right call (say so)

- **Air-gapped or no outbound internet**: the Leader must be reachable by Workers, so a cloud Leader is not an option.
- A **hard policy that configuration and the control plane stay on-prem**, beyond what hybrid satisfies.
- They need features that exist only on self-hosted or customer-managed Workers, such as running shell **Scripts** on the Leader, or the Exec Source, Script Collector, File System Collector and Filesystem Destination, which need customer-managed Workers. Hybrid Workers cover most of these.

Be honest about the trade-off: self-hosted means no Search, no Lake, no Apps, and the team owns Leader HA, upgrades, patching, Git and licensing.

---

## Things newcomers trip over

- **Cloud persistent queues** need an Enterprise plan. On Cribl-managed Workers each Source and Destination queue gets up to 1 GB of disk per Worker Process; customer-managed (hybrid) Workers can size PQ to their own disk.
- **Commit & Deploy**: on Cloud, nothing goes live until you commit and deploy. Git is preconfigured locally; remote Git repos are not supported on Cloud.
- **Ports on Cloud**: several Sources come pre-enabled, plus TCP ports 20000–20010 for your own, and 443 maps to 10443 for TCP-based services.
- **Edge heartbeats** are slower than Stream Worker heartbeats, so don't reuse Stream's down-detection thresholds for Edge.

---

## Where to read more

- Cribl.Cloud vs self-hosted: https://docs.cribl.io/stream/cloud-vs-self-hosted/
- Cribl.Cloud architecture overview: https://docs.cribl.io/reference-architectures/arch-cloud-overview/
- Hybrid deployment planning: https://docs.cribl.io/reference-architectures/arch-hybrid-planning/
- Standard production blueprint (Cloud/hybrid): https://docs.cribl.io/reference-architectures/cva-blueprint-standard-prod/
- Securing on-prem and hybrid: https://docs.cribl.io/reference-architectures/arch-onprem-security/
