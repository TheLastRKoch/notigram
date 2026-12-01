# Proposal

## Why

Dependencies are hand-maintained across `requirements.txt` and
`requirements-dev.txt`, with no lockfile, and the container installs them with
`pip`. Moving to uv gives one source of truth (`pyproject.toml`), a reproducible
`uv.lock`, faster and cached installs, and a container that resolves exactly what
developers run — on the Python 3.14 the project already uses locally.

## What Changes

- Add `pyproject.toml` with project metadata, `requires-python = ">=3.14"`, the
  runtime dependencies (`fastapi`, `uvicorn[standard]`, `httpx`,
  `pydantic-settings`), a `dev` dependency group (`pytest`), and the pytest
  configuration moved from `pytest.ini`.
- Add `uv.lock` and `.python-version` (`3.14`).
- Remove `requirements.txt`, `requirements-dev.txt`, and `pytest.ini`.
- Rewrite the `Dockerfile` around uv: `python:3.14-alpine` for both stages, the
  uv binary copied from the official Alpine (`-alpine`) image, `uv sync
  --frozen --no-dev` into a venv in the builder stage, the venv copied into the
  runtime stage, and the existing non-root user preserved (created with
  `adduser`, since Alpine has no `useradd`).
- Update `.dockerignore` so `pyproject.toml`/`uv.lock` are part of the build
  context and uv caches are not.
- Update `README.md` run/test instructions to use `uv sync`, `uv run
  uvicorn`, and `uv run pytest` instead of `python -m venv`/`pip`.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

None. This is dependency/build tooling only; no API, formatting, or delivery
behavior changes. The change sets `skip_specs: true` because there is no
spec-level behavior to describe.

## Impact

- Build/test workflow: `requirements.txt`, `requirements-dev.txt`, `pytest.ini`,
  `Dockerfile`, `.dockerignore`.
- New files: `pyproject.toml`, `uv.lock`, `.python-version`.
- Developer and runtime Python version moves from 3.12 (image) to 3.14
  (`requires-python`, `.python-version`, both Docker stages).
- Container base image moves from Debian `-slim` to Alpine (musl); the non-root
  user is created with `adduser` instead of `useradd`.
- `docker-compose.yml` is unchanged; it still builds the same context/port.
- No runtime API behavior changes.
