# Certchain-v2

Issue and verify event certificates. `apps/web` (Next.js), `apps/api` (FastAPI), `supabase` (database).

## Who does what
- **J1, frontend:** `apps/web`. Plan: `docs/plan/05_JUNIOR_1/`
- **J2, backend:** `apps/api`, `supabase`. Plan: `docs/plan/06_JUNIOR_2/`

## Install
| Tool | Get it |
|---|---|
| Git | https://git-scm.com/downloads |
| Node.js 22 LTS | https://nodejs.org |
| pnpm | https://pnpm.io/installation |
| uv (installs Python) | https://docs.astral.sh/uv/getting-started/installation/ |
| Docker Desktop | https://www.docker.com/products/docker-desktop/ |
| Supabase CLI | https://supabase.com/docs/guides/local-development/cli/getting-started |
| Claude Code or Antigravity | https://docs.claude.com/en/docs/claude-code/overview , https://antigravity.google |

## Run it
Start from `dev`, not `main`:

    git switch dev && git pull

    supabase start                  # local database, needs Docker
    supabase db reset               # applies supabase/migrations

    cp .env.example apps/api/.env
    cd apps/api && uv sync && uv run uvicorn certchain.main:app --reload    # http://127.0.0.1:8000/healthz

    cd apps/web && cp .env.example .env.local && pnpm install && pnpm dev   # http://localhost:3000

Windows: run these in Git Bash. If `uvicorn.exe` is blocked, use `uv run python -m uvicorn certchain.main:app --reload`. If pnpm 9 reports "packages field missing", use `npx pnpm@10`.

## Already in this repo
- Database tables, security rules, storage buckets and an isolation test
- API with a health check, request/response models, smoke test
- Empty Next.js app with TypeScript and Tailwind
- CI: API tests, database test, web build, secret scan

## Progress
Date = the day the pull request was merged into `dev`.

| Phase | Who | Status | Completed | PR |
|---|---|---|---|---|
| 00 Setup and three experiments | J2 | Done | Dec 27 | #1, #2 |
| 00 Setup check on second laptop | J1 | Done | Dec 29 | #3 |
| 01 Frontend foundation | J1 | In progress, due Jan 1 | - | - |
| 02 Database and backend foundation | J2 | In progress, due Jan 1 | - | - |

Still open: senior review of the decision log (`docs/plan/04_MASTER_EXECUTION_PLAN/MASTER_TASK_TRACKER.md`).

## Schedule
| Dates | J1 | J2 |
|---|---|---|
| Dec 25-27 | 00 | 00 |
| Dec 28 - Jan 1 | 01 | 02 |
| Jan 4-10 | 04 | 03, 05 |
| Jan 11-17 | 06 | 07 |
| Jan 18-24 | 08, 10 | 09 |
| Jan 25-27 | 12 | 11 |
| Jan 28-31 | 14 | 14 |

J1 builds on fake data while the backend is unfinished, and connects each part once it is approved.
Left out for January: Phase 13 (AI summaries), e-mail, webhooks, reissue, bulk export.

## Rules
Branch from `dev` for each phase, pull request into `dev`, green CI, one review. `main` holds only the working product. Never commit `.env`.
Phase done: write `docs/handoffs/PHASE_XX.md` and post the PR link in the group.
Phase reading links: the "Learn first" section of each phase file, and `docs/plan/09_PROJECT_SETUP/OFFICIAL_RESOURCES.md`.


## Tested versions (Phase 00, Windows 11)

| Tool | Version |
|---|---|
| Git | 2.53.0 |
| Node.js | 24.16.0 (CI uses 22) |
| pnpm | 10.28.0 |
| uv | 0.11.8 |
| Python | 3.12.10 |
| Docker | 29.10.2 |
| Supabase CLI | 3.7.0 |
