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

The message is sent as `# {title}` followed by the `body`, with `parse_mode`
from `PARSE_MODE` (default legacy `Markdown`). `chat_id` may be passed in the
body to override `TELEGRAM_CHAT_ID`.

## Run locally (dev)

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements-dev.txt
uvicorn main:app --app-dir src --reload --port 8080
```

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