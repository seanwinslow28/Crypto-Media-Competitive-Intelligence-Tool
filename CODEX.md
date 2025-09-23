# CODEX.md — How to get the absolute best out of OpenAI Codex (GPT‑5‑Codex)

This is your **playbook** for Codex across CLI, IDE, and cloud tasks. It assumes you’re using **GPT‑5‑Codex** where available.

## 1) Installation & sign‑in
- CLI: `npm i -g @openai/codex` or `brew install codex`
- Run `codex` → choose **Sign in with ChatGPT** (Plus/Pro/Business/Edu/Enterprise).
- IDE: Install the **OpenAI Codex** VS Code/Cursor extension; sign in.
- Cloud: Enable **Codex cloud** and connect GitHub to your ChatGPT account.

(Refs: openai.com/codex, developers.openai.com/codex/*)

## 2) Gold standards for reliability
- Keep **AGENTS.md** accurate and close to the code. Codex reads it for tasks and style.
- Provide **clear build/test scripts**; Codex runs them to verify outputs.
- Maintain **fast tests** and **fixtures** so cloud tasks can iterate quickly.
- Use **ETag/If‑None‑Match** and **robots.txt** logic to avoid crawler issues in CI runs.

## 3) Power moves (advanced)
1. **Parallel tasks in cloud** — break work into independent tasks (ingestion, analytics, frontend) and let Codex run them in parallel sandboxes; review PRs as they complete.
2. **Approval modes** — choose read‑only ↔ auto ↔ full based on risk. Keep cloud net‑access **off by default**; allow only trusted domains when needed.
3. **Attach images** — for UI/UX, drop wireframes or screenshots so Codex can implement components and show progress screenshots in PRs.
4. **MCP connectors** — wire Codex CLI to Model Context Protocol servers (e.g., Notion/Slack) for richer context or automation.
5. **Non‑interactive mode** — run Codex in CI for scripted, repeatable chores (lint fixes, docs syncing); gate behind approvals.
6. **@codex PR reviews** — enable Code Review in the repo; tag `@codex review` and optionally scope (e.g., “for security”).
7. **Switch reasoning effort** — for small edits, choose snappier local runs; for refactors, let GPT‑5‑Codex think longer in cloud.
8. **Nested AGENTS.md** — place focused instructions in subdirectories (e.g., `/apps/web/AGENTS.md`) to bias context per app.
9. **Prompt as files** — keep canonical task prompts in `.codex/tasks/*.md`; link to them from issues to reduce drift.
10. **Diff‑first edits** — ask Codex for a small patch first; if it passes tests, follow with a larger refactor plan.

## 4) Prompt patterns
- **Spec → Plan → Execute**: “Plan the steps you’ll take; wait for approval; then implement and run tests.”
- **Negative prompting**: “Do not use Redux; prefer server components; use feedparser+httpx for feeds.”
- **Style examples**: point to files that exemplify patterns; Codex will mirror them.
- **Test‑driven**: “Write failing tests first, then implement, then make tests pass.”

## 5) Safety & observability
- Review diffs and logs before merging; require tests to pass in CI.
- Keep approvals tight for commands involving network/file system.
- Record cloud task logs & artifacts; link them in PRs.

## 6) Day‑1 tasks (see `.codex/tasks/`)
- 00_repo_audit.md — map modules, risks, missing scripts
- 01_scaffold_turborepo.md — monorepo + Docker + CI
- 02_ingest_feeds.md — feedparser/httpx + ETags + robots
- 03_playwright_fallback.md — respectful headless scraping
- 04_topics_classifier.md — LLM interface + tests
- 05_metrics_endpoints.md — rollups + API routes
- 06_frontend_dashboards.md — charts + tables
- 07_weekly_report_pdf.md — Jinja2 → PDF + Slack/Notion
- 08_scheduler_ops.md — APScheduler + GH Actions
- 09_code_review_enable.md — turn on @codex reviews

