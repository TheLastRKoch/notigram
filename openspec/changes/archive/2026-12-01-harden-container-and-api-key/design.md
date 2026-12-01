# Design

## Context

notigram runs as a single FastAPI/uvicorn process in a `python:3.12-slim` container. Today the `Dockerfile` is single-stage (`pip install` then `CMD uvicorn`), has no `USER` directive (runs as root), and `src/config.py` loads `API_KEY` via `pydantic-settings` with no strength validation. See proposal.md for motivation.

## Goals / Non-Goals

**Goals:**
- Run the app as a non-root user in a smaller runtime image built in two stages.
- Fail fast at startup when `API_KEY` is missing, a placeholder, or too short.
- Keep the HTTP API and `.env` variable names unchanged.

**Non-Goals:**
- Request throttling / rate limiting is out of scope; brute-force resistance is achieved by enforcing a strong key, not by throttling.
- Read-only filesystem and dropped Linux capabilities are deferred to a future change.

## Decisions

### Decision 1 — Two-stage (multi-stage) Dockerfile
Use two `FROM python:3.12-slim` stages:

1. **Builder stage** installs dependencies into an isolated prefix: `pip install --prefix=/install -r requirements.txt`.
2. **Runtime stage** copies only `/install` into the runtime (`COPY --from=builder /install /usr/local`), copies `src/`, and runs uvicorn.

- *Rationale:* separates build tooling and pip cache from the runtime image, producing a smaller, cleaner image with fewer components an attacker could exploit.
- *Alternative considered:* keep the single-stage build and just add `USER`. Rejected — it leaves pip/compiler artifacts in the runtime image, and the user explicitly asked for a two-step Dockerfile.
- *Alternative considered:* a distroless or non-Python base. Rejected — the Python runtime is required and `python:3.12-slim` is already minimal and well-maintained.

### Decision 2 — Non-root user baked into the image
Create a dedicated user (`appuser`) in the runtime stage and set `USER appuser` before `CMD`.

- *Rationale:* enforced at build time and portable across runtimes; process runs with no root privileges.
- *Alternative considered:* `user:` in `docker-compose.yml`. Rejected — image-level `USER` applies everywhere the image runs and cannot be forgotten.

### Decision 3 — Validate `API_KEY` in `src/config.py`
Add a `pydantic` field validator on `api_key` (or an equivalent check immediately after `Settings()` is constructed) that rejects: empty/missing values, known placeholders (`change-me`, `changeme`, `your-api-key`, etc.), and values shorter than 16 characters.

- *Rationale:* `config.py` is the single source of truth for configuration; validating during `Settings()` construction fails before uvicorn binds the port.
- *Alternative considered:* validate in `main.py` before creating the app. Rejected — fails later and spreads config concerns across files.

### Decision 4 — Minimum key length of 16 characters
Reject `API_KEY` shorter than 16 characters.

- *Rationale:* long enough to make online brute-forcing infeasible while staying operator-friendly; Telegram bot tokens and typical API keys exceed this.

## Risks / Trade-offs

- **Operators with an existing weak `API_KEY` will see the container crash-loop at startup.** → Mitigation: clear error message stating the minimum length and that placeholders are rejected; update `.env.example` to document the requirement.
- **`uvicorn[standard]` extras (uvloop, httptools) install compiled wheels.** → Mitigation: these ship as pre-built wheels for `python:3.12-slim`, so the builder stage needs no compiler; if a source build is ever needed, `gcc` stays confined to the builder stage.
- **Non-root user may not be able to bind port 8080.** → Mitigation: 8080 is an unprivileged port (>1024), so a non-root user can bind it.

## Migration Plan

1. Rebuild the image: `docker compose up --build`.
2. Operators must set a strong `API_KEY` (≥16 characters, non-placeholder) in `.env` before starting; otherwise the container exits at startup.
3. Rollback: revert the `Dockerfile`/`src/config.py` changes and redeploy the previous image.

## Open Questions

None.
