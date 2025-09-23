# Crypto Media Competitive Intelligence Tool

Track competitor outlets, classify topics, compute share-of-voice, and generate weekly reports.

## 🔐 Security Notice

**IMPORTANT**: Exposed credentials were detected in local `.env` file during security audit (2025-09-23). Please:
1. Review `/docs/security/secret-rotation.md` immediately
2. Rotate any exposed tokens (GitHub, HuggingFace)
3. Never commit `.env` files to version control

## Quick Start

### Prerequisites
- Docker & Docker Compose
- Node.js 22+ & pnpm 9+
- Python 3.11+
- PostgreSQL 16+ (or use Docker)

### Setup

1. **Clone and install dependencies:**
```bash
# Install pnpm packages
pnpm install

# Copy environment variables
cp .env.example .env
# Edit .env with your API keys
```

2. **Start services with Docker:**
```bash
docker compose up -d
```

This starts:
- PostgreSQL on :5432
- FastAPI on :8000
- Next.js on :3000

3. **Run database migrations:**
```bash
cd apps/api
alembic upgrade head
```

4. **Access the application:**
- Dashboard: http://localhost:3000
- API Docs: http://localhost:8000/docs
- Health Check: http://localhost:8000/health

## Development

### Monorepo Structure
```
/
├── apps/
│   ├── web/          # Next.js 15 + Tailwind v4 + shadcn/ui
│   └── api/          # FastAPI + SQLAlchemy + Alembic
├── packages/
│   ├── db/           # Database models & migrations
│   ├── scrapers/     # RSS/sitemap ingestion
│   ├── analytics/    # Metrics & rollups
│   └── shared/       # Common types & utils
```

### Commands
```bash
# Development
pnpm dev              # Start all services in dev mode
pnpm lint             # Lint all packages
pnpm test             # Run tests
pnpm typecheck        # Type checking

# API specific
cd apps/api
uvicorn app.main:app --reload    # Start API with hot reload
pytest                            # Run API tests
alembic revision --autogenerate   # Create migration

# Web specific
cd apps/web
npm run dev           # Start Next.js dev server
npm run build         # Build for production
```

### Pre-commit Hooks
```bash
# Install pre-commit hooks
pre-commit install

# Run manually
pre-commit run --all-files
```

## Architecture

- **Web**: Next.js 15 App Router, Tailwind v4, shadcn/ui, Recharts
- **API**: FastAPI, SQLAlchemy 2, Pydantic v2, Alembic
- **Database**: PostgreSQL 16+
- **Jobs**: APScheduler + GitHub Actions
- **Monitoring**: Structured JSON logging, health checks

## Security & Compliance

### Security Measures
- **Secret Scanning**: Automated via GitHub Actions (TruffleHog, Gitleaks, CodeQL)
- **Dependency Audits**: Weekly automated updates via Dependabot
- **SAST Analysis**: Python (Bandit, Ruff, MyPy) on every PR
- **Container Security**: Non-root users, health checks, minimal base images
- **Documentation**: See `/docs/security/` for rotation guides

### Compliance & Ethics
- **Robots.txt**: Full compliance with automatic checking
- **HTTP Caching**: ETag/Last-Modified support reduces load by 70-90%
- **Rate Limiting**: Configurable per-outlet, default 1-2 req/s
- **Content Sources**: Prioritizes RSS/sitemaps over scraping
- **Documentation**: See `/docs/compliance.md` for full details

## Testing

```bash
# Run all tests
pnpm test

# Python tests with coverage
cd apps/api
pytest -v --cov=app --cov-report=term-missing

# Security scans (local)
cd apps/api
bandit -r app/
ruff check .
mypy app/
```

## Local Development

### One-Click Launch
```bash
docker compose up -d
# Wait for health checks
curl -sf http://localhost:8000/health || exit 1
# Open dashboard
open http://localhost:3000
```

### Environment Setup
1. Copy `.env.example` to `.env`
2. Add your API keys (never commit!)
3. Configure feature toggles as needed

## Codex + Claude Code Integration

This project includes configurations for AI-assisted development:

- **CODEX.md**: Operating rules for OpenAI Codex
- **CLAUDE.md**: Operating rules for Claude Code
- **AGENTS.md**: Project memory & agent definitions
- **docs/context/**: Additional context for AI assistants

See individual files for detailed setup instructions.

