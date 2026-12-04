# Design

## Context

See proposal.md — Why. Today `pip install -r requirements.txt` feeds a
multi-stage image (`python:3.12-slim`, `pip --prefix=/install`), while
`requirements-dev.txt` adds pytest and `pytest.ini` holds the test config. Local
development already runs Python 3.14 with the dependencies installed in `.venv`,
so the image lags the environment the app is actually tested on.

## Goals / Non-Goals

**Goals:**

- One dependency source (`pyproject.toml`) with a committed `uv.lock`.
- Identical dependency resolution locally and in the container, on Python 3.14.
- Keep the container's non-root runtime and the flat `src/` layout.

**Non-Goals:**

- Publishing `notigram` as an installable package or introducing a build backend.
- Adding CI (the repository has none today).
- Changing application behavior, endpoints, or configuration.

## Decisions

1. **Single `pyproject.toml` + `uv.lock`; delete the requirements files.**
   Duplicated pins are the problem being solved. Alternatives: keep
   `requirements.txt` as an export from uv (extra drift surface) or make
   `requirements.txt` the source and use uv only for resolution (leaves two
   sources of truth) — rejected.
2. **Do not package the project.** Set `[tool.uv] package = false`; the app is
   imported from the copied `src/` directory, so `uv sync --frozen --no-dev`
   only installs dependencies. Alternatives: a `hatchling`/`uv_build` backend
   with a `src/` layout (more moving parts for no benefit) — rejected.
3. **Copy the uv binary from the official distroless image in the builder stage.**
   Pin an explicit `ghcr.io/astral-sh/uv:<version>` tag: the plain tag is the
   distroless image whose statically linked `uv` and `uvx` live at `/`, so it is
   the only variant usable as a `COPY --from` source. The `-alpine`/`-debian`
   suffixed tags are full OS images that place the binaries in
   `/usr/local/bin`, so `COPY --from=...:0.13.10-alpine /uv /uvx /bin/` fails
   with `"/uv": not found`. Set `UV_COMPILE_BYTECODE=1`, `UV_LINK_MODE=copy`,
   and `UV_PYTHON_DOWNLOADS=0` so the container always uses the base image
   interpreter. Alternative: `pip install uv` — rejected because it bootstraps
   through pip and is slower and less reproducible.
4. **Move pytest configuration into `[tool.pytest.ini_options]`** and delete
   `pytest.ini`, so all tooling config lives in `pyproject.toml`. The values
   (`pythonpath = ["src"]`, `testpaths = ["tests"]`) are preserved.
5. **Target Python 3.14 on Alpine everywhere.** `requires-python = ">=3.14"`,
   `.python-version` = `3.14`, and `python:3.14-alpine` in both Docker stages.
   Checked on PyPI: `pydantic-core` 2.50.5, `uvloop` 0.23.0, `httptools` 0.9.0,
   and `websockets` 17.4 ship cp314 musllinux wheels, and `watchfiles` 1.3.0
   ships an abi3 musllinux wheel, so `uvicorn[standard]` resolves without source
   builds or apk build dependencies.
6. **Keep the runtime image shape.** Venv at `/app/.venv`, `PATH` prefixed with
   `/app/.venv/bin`, app code copied to `/app`, uid `10001`, port `8080`. The
   venv is built on Alpine in the builder stage and copied into an Alpine
   runtime stage, so musl compatibility is preserved. The non-root user is
   created with Alpine's BusyBox `adduser -D -u 10001 appuser` (Alpine has no
   `useradd`), and `docker-compose.yml` stays untouched.

## Risks / Trade-offs

- [`uvicorn[standard]` extra has no cp314 wheel] → Checked against PyPI for
  uvloop/watchfiles/httptools; `uv lock` is the gate. If a future pin regresses,
  drop `[standard]` or pin the offending package rather than building from
  source in the image.
- [A dependency lacks a musllinux wheel on Alpine] → Verified musllinux cp314
  wheels for pydantic-core, uvloop, httptools, and websockets, and an abi3
  musllinux wheel for watchfiles. A future pin without one makes `uv sync
  --frozen` fail in the builder; add `build-base`/`cargo` there, or revert the
  base image to `python:3.14-slim`.
- [Contributors without uv cannot run the project the old way] → README lists uv
  as a prerequisite and `.python-version` pins the interpreter; `uv export`
  can still produce a requirements file for one-off tooling.
- [Lockfile drift if `uv sync` is run without `--frozen`] → Docker uses
  `--frozen`; the documented developer command is `uv sync` (updates the lock
  intentionally) and validation runs `uv lock --check`.
- [Larger image diff from a venv copy] → Same dependency set as before and the
  builder is discarded; size impact is limited to the venv tree already present
  in the current image.

## Migration Plan

1. Add `pyproject.toml`, `.python-version`, and `uv.lock`; verify `uv sync
   --frozen` and tests on Python 3.14.
2. Rewrite the Dockerfile and `.dockerignore`; build the image and smoke-test
   `/health`.
3. Remove `requirements.txt`, `requirements-dev.txt`, and `pytest.ini` in the
   same change so no stale install path remains.
4. Rollback is a revert of the change commit; the requirements files and old
   Dockerfile come back together.
