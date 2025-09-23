# CLAUDE OPERATING RULES — Crypto Media Competitive Intelligence Tool

**Charter:** build the MVP that ingests competitor content, classifies topics, computes SOV, renders dashboards, and ships weekly PDF + Slack/Notion updates.

**Guardrails**
- Obey robots/TOS; prefer RSS/sitemaps; throttle requests and use ETags.
- LLM providers pluggable; do not hard‑code credentials; use env vars.
- Logging: structured (JSON), no PII; redact secrets.
- Tests required for new logic; docs updated with each change.

**Tech baseline**
- Web: Next.js 15 (App Router), Tailwind v4, shadcn/ui, Recharts.
- API: FastAPI, SQLAlchemy 2, Pydantic v2, Alembic, httpx, feedparser, Playwright.
- DB: Postgres 16+; jobs: APScheduler + GH Actions.

**Definition of Done** (MVP)
1) Feeds/sitemaps ingestion with caching/retries
2) Normalized schema + rollups
3) Dashboard: Frequency, SOV, Topic leaderboard
4) Weekly PDF report with insights
5) Scheduler + Slack/Notion delivery
6) Tests + docs + one‑click local launch

**Sub‑agent roster (create via “Generate with Claude”)**
- **Main Orchestrator (PM/SWE Lead)** → plan, issues, PR templates, risks
- **Solution Architect** → monorepo, infra, diagrams, docker‑compose
- **Ingestion Engineer** → feeds/sitemaps + Playwright fallback
- **Parser & Enrichment** → readability/lxml; topic rules; extractors
- **Data Modeling & Storage** → SQLAlchemy 2 + Alembic; indices
- **Metrics & Analysis** → pandas rollups, endpoints
- **API Engineer** → FastAPI routes, DI, pagination, OpenAPI
- **Frontend Engineer** → pages, charts, A11y, MDX docs
- **Report/PDF Engineer** → Jinja2 + WeasyPrint/Puppeteer; Slack/Notion
- **Scheduler & Ops** → APScheduler, healthchecks, GH Actions
- **DevEx & CI/CD** → ruff/pytest/pre‑commit; pipelines
- **Compliance & Risk** → /docs/compliance.md; toggles; takedown flow
- **Docs & Demo** → README, demo checklist, screen‑cap script

**Kickoff instruction for Claude Code**
“Load this file and `docs/context/SOURCES.md`. Confirm guardrails. Then scaffold monorepo (Next.js + FastAPI + Postgres + Turbo/pnpm), add DB models + Alembic, implement feed ingestion with ETags/Last‑Modified and fixtures, create Overview dashboard chart, set CI and nightly cron, and open a PR with tests and docs.”
