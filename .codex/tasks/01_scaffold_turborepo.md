# Scaffold monorepo + infra

    Create a Turborepo: /apps/web (Next.js 15 + Tailwind v4 + shadcn/ui + Recharts),
    /apps/api (FastAPI), /packages/db, /packages/scrapers, /packages/analytics,
    /packages/shared. Add docker-compose for Postgres+API+Web.

    - pnpm workspaces; pre-commit (ruff/black) and pytest
    - Alembic init with baseline migration
    - Health endpoints + seeded outlets
    
