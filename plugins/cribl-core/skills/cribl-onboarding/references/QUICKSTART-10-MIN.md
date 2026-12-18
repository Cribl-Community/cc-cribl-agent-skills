# From zero to data in about 10 minutes

Everything here runs on a **free Cribl.Cloud** org with built-in sample data, so the newcomer needs no servers, no agents and no data of their own. Walk through it **one stage at a time**, and wait for them to confirm each stage.

UI labels change between releases. If what they see doesn't match, check the official tutorial at https://docs.cribl.io/stream/getting-started-guide/ and adapt. Don't invent menu paths.

---

## Stage 1 — Create the free org (≈2 min)

1. Go to https://cribl.cloud/signup/ and sign up. Step-by-step: https://docs.cribl.io/stream/cloud-initial-setup/
2. Name the Organization and pick a region close to you.
3. When the portal opens you'll see the products: Stream, Edge, Search and Lake.

> Free tier: up to 1 TB/day, nothing to install, no credit card. One active free Organization per user.

## Stage 2 — First search, zero setup (≈1 min)

This is the quickest "aha". Open **Search** and run:

```kusto
dataset="cribl_search_sample" | limit 100
```

Then try a summary:

```kusto
dataset="cribl_search_sample" | summarize count() by sourcetype
```

If `sourcetype` isn't a field in their sample, have them click a field in the results sidebar and summarise by that instead. The point is that they're querying data without ingesting anything first.

Cribl also stores its own Leader logs in the `cribl_logs` dataset for 30 days free of charge, which is a good second thing to search.

## Stage 3 — Generate data in Stream (≈2 min)

1. Open **Stream** and go into the default Worker Group.
2. Go to **Data → Sources**, pick **Datagen**, and **Add Source**.
3. Pick a built-in data generator file. The official tutorial uses `businessevent`, mock logs from a phone company with fake PII. Firewall, syslog, Apache and cloud samples are also there.
4. **Save**, then **Commit & Deploy**. On Cribl.Cloud nothing goes live until you commit and deploy, which is the most common first-day surprise.

> Tip: any sample, whether pasted, uploaded or captured live, can be turned into a custom Datagen file from the pipeline's Sample Data pane. The Packs Dispensary (packs.cribl.io) has Packs with realistic sample data for common sources.

## Stage 4 — Shape it with a pipeline (≈3 min)

1. Go to **Processing → Pipelines** and add a pipeline, e.g. `onboarding_demo`.
2. In the right-hand pane, **Capture** a sample from the Datagen source so you can preview every change live.
3. Add Functions one at a time and watch the **OUT** view:
   - **Mask**: hash or redact the fake social security numbers (the PII story).
   - **Parser**: turn the raw line into fields.
   - **Eval**: add a field (e.g. `env: 'demo'`) or remove fields you don't need.
   - **Drop**: drop a noisy event type.
4. Use the preview's statistics to show **events and bytes in vs out**. That number is the cost story for their SIEM.

## Stage 5 — Store it in Lake and search it (≈2 min)

1. Add a **Route** that sends the Datagen data through `onboarding_demo` to the **Cribl Lake** destination, using the `default_logs` dataset. If they only want to see the pipeline work, the **DevNull** destination discards events and is fine for testing.
2. **Commit & Deploy**.
3. After a minute or two, in **Search**:

```kusto
dataset="default_logs" | limit 50
```

They have now collected → shaped → routed → stored → searched data, the whole Cribl loop, in one sitting.

---

## Afterwards

- **Turn it off when done:** disable the Datagen source so it doesn't keep consuming the free daily allowance.
- **Next with real data:** send something real, such as a syslog feed, an S3 bucket, an OTel collector or a REST API. Free Cloud orgs come with Sources already enabled on standard ports, plus ports 20000–20010 for additional ones.
- **Next with content:** install a Pack for one of their real sources from packs.cribl.io.
- **Stuck?** Ask in the Cribl Community Slack, or use the troubleshooting skill.
