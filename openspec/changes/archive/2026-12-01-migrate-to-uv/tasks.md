# Tasks

## 1. Dependency source and lockfile

- [x] 1.1 Create `pyproject.toml` with project metadata, `requires-python = ">=3.14"`, runtime dependencies (`fastapi==0.115.6`, `uvicorn[standard]==0.34.0`, `httpx==0.28.1`, `pydantic-settings==2.7.1`), a `dev` dependency group (`pytest==8.3.4`), `[tool.pytest.ini_options]` with `pythonpath = ["src"]` and `testpaths = ["tests"]`, and `[tool.uv] package = false`. Verify with `uv tree --depth 1` listing the four runtime dependencies and no TOML errors.
- [x] 1.2 Add `.python-version` containing `3.14` and generate `uv.lock` with `uv lock`. Verify with `uv lock --check` (exits 0) and `uv export --no-dev --no-emit-project` showing the four runtime dependencies.

## 2. Local environment and cleanup

- [x] 2.1 Rebuild the environment from the lock: `rm -rf .venv && uv sync --frozen`, then `uv run pytest -q`. Verify all tests pass (22 expected) and `uv run python --version` reports 3.14.
- [x] 2.2 Delete `requirements.txt`, `requirements-dev.txt`, and `pytest.ini`, then run `uv run pytest -q` from the repository root and `uv run pytest --collect-only -q | tail -1`. Verify the suite still collects and passes, proving `[tool.pytest.ini_options]` is in effect.

## 3. Container build

- [x] 3.1 Rewrite the `Dockerfile` around uv on Alpine: `python:3.14-alpine` for builder and runtime, uv binary copied from the pinned distroless `ghcr.io/astral-sh/uv:<version>` image (`/uv` and `/uvx`; the `-alpine` tag is a full OS image and does not expose those paths), `UV_COMPILE_BYTECODE=1`, `UV_LINK_MODE=copy`, `UV_PYTHON_DOWNLOADS=0`, `uv sync --frozen --no-dev`, venv copied to `/app/.venv`, `src/` copied to `/app`, non-root user created with `adduser -D -u 10001 appuser`, port `8080`, `uvicorn` on `PATH`. Verify with `docker build -t notigram:uv .` and a run where `curl -sf localhost:8080/health` returns 200 (requires Docker access).
- [x] 3.2 Update `.dockerignore` so `pyproject.toml`, `uv.lock`, and `.python-version` stay in the build context while `.venv`, uv caches, `.git`, `.pytest_cache`, `tests`, and `openspec` are excluded. Verify a clean `docker build` still succeeds and `grep -rn "requirements" Dockerfile .dockerignore` finds no stale references.

## 4. Documentation and validation

- [x] 4.1 Update `README.md`: list uv as a prerequisite, replace `python -m venv`/`pip install -r requirements-dev.txt` with `uv sync`, document `uv run uvicorn main:app --app-dir src --reload --port 8080` and `uv run pytest`, and remove references to the requirements files. Verify the documented commands run (`uv run pytest -q`, `uv run uvicorn --version`).
- [x] 4.2 Run `openspec validate migrate-to-uv --strict` and confirm it passes with `skip_specs` honored (no zero-delta error).
- [x] 4.3 Run the end-to-end check `uv lock --check && uv run pytest -q` and, where Docker access is available, rebuild the image and re-check `curl -sf localhost:8080/health`.
