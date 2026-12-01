"""notigram — turn HTTP POST requests into Telegram messages."""

import secrets

import httpx
from fastapi import Depends, FastAPI, Header, HTTPException, status
from pydantic import BaseModel

from config import settings
from telegram import format_message, send_message

app = FastAPI(title="notigram")


async def require_api_key(x_api_key: str | None = Header(default=None)) -> None:
    if not x_api_key or not secrets.compare_digest(x_api_key, settings.api_key):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="invalid or missing X-API-Key",
        )


class Message(BaseModel):
    title: str
    body: str
    chat_id: str | None = None


@app.get("/")
async def root() -> dict:
    return {"service": "notigram", "send": "POST /send", "health": "GET /health"}


@app.get("/health")
async def health() -> dict:
    return {"status": "ok"}


@app.post("/send", dependencies=[Depends(require_api_key)])
async def send(message: Message) -> dict:
    chat_id = message.chat_id or settings.telegram_chat_id
    if not chat_id:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="chat_id is required (set TELEGRAM_CHAT_ID or pass chat_id in the body)",
        )

    text = format_message(message.title, message.body, settings.parse_mode)
    try:
        payload = await send_message(
            settings.telegram_bot_token, chat_id, text, settings.parse_mode
        )
    except httpx.HTTPError as exc:
        raise HTTPException(
            status_code=status.HTTP_502_BAD_GATEWAY,
            detail=f"failed to reach Telegram: {exc}",
        ) from exc

    if not payload.get("ok"):
        raise HTTPException(
            status_code=status.HTTP_502_BAD_GATEWAY,
            detail=payload,
        )

    return {"ok": True, "message_id": payload["result"]["message_id"]}
