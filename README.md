# notigram

Turn HTTP POST requests into Telegram messages. A single FastAPI process that
forwards a `title` + `body` to the Telegram Bot API, formatted as markdown.

## Run with Docker Compose

1. Copy `.env.example` to `.env` and fill in the values.
2. `docker compose up --build`

## Send a message

```bash
curl -X POST http://localhost:8080/send \
  -H "X-API-Key: $API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"title": "Deploy finished", "body": "Service **released** to prod."}'
```

The `title` is rendered as a bold label with its casing preserved — `*Deploy
finished*` in `Markdown` and `MarkdownV2`, `<b>Deploy finished</b>` in `HTML` —
followed by a blank line and the `body` unchanged, using `parse_mode` from
`PARSE_MODE` (default legacy `Markdown`). Telegram has no headings, so `#` is
never emitted. `chat_id` may be passed in the body to override
`TELEGRAM_CHAT_ID`.

Callers own body escaping: with `MarkdownV2`, reserved characters such as
`_ * [ ] ( ) ~ > # + - = | { } . !`, the backtick, and `\` must be escaped
with a preceding `\` (for example `\# Hey`); with `HTML`, escape `&`, `<` and `>`.

## Run locally (dev)

Requires [uv](https://docs.astral.sh/uv/) and Python 3.14 (pinned in
`.python-version`).

```bash
uv sync
uv run uvicorn main:app --app-dir src --reload --port 8080
```

Run the tests with `uv run pytest`.

## Endpoints

| Method | Path      | Auth        | Purpose                     |
|--------|-----------|-------------|-----------------------------|
| POST   | `/send`   | `X-API-Key` | Send a Telegram message     |
| GET    | `/health` | none        | Liveness check              |
| GET    | `/`       | none        | Service info                |

## Configuration (`.env`)

| Variable             | Required | Default      | Purpose                              |
|----------------------|----------|--------------|--------------------------------------|
| `TELEGRAM_BOT_TOKEN` | yes      | —            | Bot token from @BotFather            |
| `TELEGRAM_CHAT_ID`   | no       | —            | Default destination chat             |
| `PARSE_MODE`         | no       | `Markdown`   | Telegram parse mode                  |
| `API_KEY`            | yes      | —            | Value expected in `X-API-Key` header (≥16 chars, non-placeholder) |
| `API_PORT`           | no       | `8080`       | Host port exposed by docker-compose  |