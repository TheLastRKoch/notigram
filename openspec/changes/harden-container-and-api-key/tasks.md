# Tasks

## 1. Container hardening

- [x] 1.1 Rewrite `Dockerfile` as a two-stage build: a builder stage that installs dependencies with `pip install --prefix=/install -r requirements.txt`, and a runtime stage that copies them via `COPY --from=builder /install /usr/local`. Verify with `docker build -t notigram:test .` succeeding.
- [x] 1.2 Create a non-root user (`appuser`) in the runtime stage and run the app as it via `USER appuser`. Verify the container process runs with an effective UID that is not 0.
- [x] 1.3 Preserve `EXPOSE 8080` and the uvicorn `CMD`; verify `docker compose config` still resolves and the service binds to port 8080.

## 2. API key validation

- [x] 2.1 Add validation in `src/config.py` that rejects an empty/missing, placeholder (`change-me`, `changeme`, `your-api-key`), or fewer-than-16-character `API_KEY` with a clear error message. Verify the app fails to start for each invalid case and starts for a strong key.
- [x] 2.2 Update `.env.example` to document the ≥16-character, non-placeholder requirement. Verify the template no longer ships a value that passes validation.
- [x] 2.3 Update `tests/conftest.py` to use a strong (≥16-character) `API_KEY` so existing tests still pass. Verify `pytest` passes.
- [x] 2.4 Add config tests covering missing, placeholder, short, and strong `API_KEY` cases. Verify `pytest` passes.
- [x] 2.5 Update `README.md`'s configuration table to state the API key minimum strength. Verify the documented requirement matches the implementation.

## Workflow follow-up

- Archive the change after the project's review requirements are satisfied.
