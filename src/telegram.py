"""Telegram delivery helpers."""

import httpx

TELEGRAM_API_BASE = "https://api.telegram.org"


def format_message(title: str, body: str) -> str:
    """Format a notification as markdown: title as a level-1 heading, then body."""
    return f"# {title}\n\n{body}"


async def send_message(bot_token: str, chat_id: str, text: str, parse_mode: str) -> dict:
    """Send a message through the Telegram Bot API and return the JSON payload."""
    url = f"{TELEGRAM_API_BASE}/bot{bot_token}/sendMessage"
    async with httpx.AsyncClient() as client:
        response = await client.post(
            url,
            json={
                "chat_id": chat_id,
                "text": text,
                "parse_mode": parse_mode,
            },
        )
        response.raise_for_status()
        return response.json()
