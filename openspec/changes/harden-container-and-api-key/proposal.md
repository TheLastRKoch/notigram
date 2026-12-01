# Proposal

## Why

A security assessment of notigram found two low-severity issues: (1) the container runs as root with no `USER` directive, so any future RCE escalates to root inside the container; and (2) the shipped `.env.example` uses a placeholder `API_KEY=change-me` with no startup validation, allowing a trivially guessable key to protect the `/send` endpoint. Both are cheap to fix and materially reduce risk without changing the API surface.

## What Changes

- Replace the single-stage `Dockerfile` with a two-stage (multi-stage) build: a builder stage installs Python dependencies, and a minimal runtime stage copies only the installed packages and runs the app.
- Run the FastAPI/uvicorn process as a dedicated non-root user (UID != 0) in the runtime image.
- Add startup validation in `src/config.py` so the service fails fast when `API_KEY` is missing, a known placeholder (e.g. `change-me`), or too weak (below a minimum length/entropy).
- Keep the HTTP API, endpoints, and `.env` variable names unchanged. No dependency or API changes.

## Capabilities

### New Capabilities

- `container-hardening`: The deployed container image must run the application as a non-root user and use a multi-stage build so build-time tooling and intermediate layers are excluded from the runtime image.
- `api-key-validation`: The service must fail to start (fail fast) when the configured API key is missing or too weak, so a placeholder or easily guessed key cannot protect the `/send` endpoint.

### Modified Capabilities

<!-- none -->

## Impact

- `Dockerfile` — replaced with a two-stage build plus a non-root `USER`.
- `src/config.py` — add API key strength validation at startup.
- `.env.example` — document the minimum API key strength requirement.
- `tests/` — add tests for the new validation; existing container/build behavior must still pass.
