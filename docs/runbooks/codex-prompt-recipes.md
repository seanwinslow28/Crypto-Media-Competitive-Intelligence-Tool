# Prompt recipes — Codex

## Bootstrap (local)
“Audit the repository and report missing scripts, tests, and env vars. Propose exact commands and files to add. Wait for approval, then implement changes as a small PR.”

## Parallel cloud tasks
“Create three cloud tasks: (1) feeds ingestion module with ETag caching, (2) topic rollups, (3) dashboard scaffolding. Work on separate branches and open PRs when tests pass.”

## Refactor with tests
“Add unit tests for `analytics.rollups` (edge windows, empty data). Then refactor to reduce runtime by 50% while preserving behavior. Show benchmark before/after.”

## UI from image
“Implement the attached dashboard wireframe as Next.js server components with Tailwind v4 and Recharts. Provide screenshots of the rendered page.”
