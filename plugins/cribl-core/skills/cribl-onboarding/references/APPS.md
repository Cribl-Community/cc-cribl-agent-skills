# Cribl Apps — install them, or build your own UI on your telemetry

## The pitch, in plain words

Most data tools make you work the vendor's way: their dashboards, their screens, their workflow. **Cribl Apps** flips that. An App is a custom web application that runs **inside Cribl.Cloud**, on the data Cribl already collects, stores and searches. It inherits Cribl's sign-in, RBAC and governance, so you don't stand up a server, copy data into another database or build an auth layer.

That means a team can have the exact screen it needs, such as an on-call triage view, a cost report for finance, a lookup-file editor or a compliance evidence page, in an afternoon instead of a quarter.

Two ways in:

1. **Install** an app from the **Cribl Marketplace**: apps from Cribl, partners and the community. Certified apps are reviewed by Cribl for compatibility, performance, reliability, security and ongoing support, and certification status shows in the Marketplace. More than 150 apps have been built so far by Cribl, partners and customers.
2. **Build** your own: describe it in plain language in the **ADE**, or scaffold it locally and build it with an AI coding assistant.

Apps can use any modern front-end framework, call the Cribl API, query data through Cribl Search wherever it lives, and, with backend functions, run server-side logic on a schedule.

---

## Requirements (be precise)

- **Cribl.Cloud only.** Apps and the ADE are not available in self-hosted deployments.
- **Installing and sharing** apps is an Owner/Admin task. Users only see installed apps they have been granted **App user** access to.
- **Building in the ADE** needs Owner or Admin on the Organization or Workspace, with Apps and Cribl AI enabled for the Organization.
- **Building locally** needs Workspace Administrator access, Node.js 22.22.2 or later, a terminal, and ideally an AI coding assistant. Live Preview works in Chrome, Edge or Firefox; Safari blocks it.

---

## Fastest path to a first app

### Option A — no code, in the ADE (≈10 minutes)

1. In any Cribl product, open **Apps**, or open the ADE.
2. Set **Project type** to **App** and describe it, e.g. *"Show my most queried datasets and who queries them."*
3. The builder scaffolds the project, asks any questions it needs in one message, then proposes a **plan**: pages, data sources, API calls and permissions. Read the permissions before you **Approve**.
4. Watch the **Live Preview** while it builds. It runs build, lint and test checks before it reports done.
5. Install it in your Workspace and share it with **App user** access.

Docs: https://docs.cribl.io/ade/build-an-app/

### Option B — local scaffold with an AI coding assistant

1. Follow https://docs.cribl.io/apps/quickstart/. It scaffolds with `npx @cribl/apps@latest create <app-id>`.
2. Use Live Preview against your Cribl.Cloud org while you build.
3. Package and install, then optionally publish it: https://docs.cribl.io/apps/publish-to-marketplace/

For Claude Code there are public app-authoring skills that walk you through defining the problem, writing the brief, implementing and validating: the `app-creation` plugin in the `Cribl-Community/claude-cribl-app-plugins` marketplace.

---

## Good first app ideas (match them to the newcomer's goal)

| Goal | App idea |
|---|---|
| Cost control | "Top 10 sources by volume this week, and what each pipeline saved" |
| SOC | A triage page for one alert type, with pre-built pivots into Search |
| Platform team | Self-service page where app teams see their own data flow health |
| Compliance | Evidence page: retention per dataset, who accessed what |
| Ops hygiene | A lookup-file manager so analysts edit enrichment tables without touching pipelines |

Start with something **read-only**. Apps that write back need explicit permissions in the plan, and an admin will want to review them.

---

## Read more

- Apps overview and Marketplace: https://cribl.io/products/apps/
- User guide: https://docs.cribl.io/apps/user-guide/
- Admin guide (enable, install, govern): https://docs.cribl.io/apps/admin-guide/
- Builder guide: https://docs.cribl.io/apps/builder-guide/
- Runtime, architecture and security (for security reviews): https://docs.cribl.io/apps/runtime-and-security/
- Certified apps: https://docs.cribl.io/apps/certified-apps/
