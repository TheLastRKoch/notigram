"""Telegram delivery helpers."""

import html

import httpx

TELEGRAM_API_BASE = "https://api.telegram.org"

MARKDOWN_V2_RESERVED = r"_*[]()~`>#+-=|{}.!"
LEGACY_MARKDOWN_RESERVED = r"\*_`["


def _escape(text: str, characters: str) -> str:
    for character in characters:
        text = text.replace(character, f"\\{character}")
    return text


def render_title(title: str, parse_mode: str) -> str:
    """Render the title as a bold, uppercase label for the given parse mode."""
    label = title.upper()
    if parse_mode == "HTML":
        return f"<b>{html.escape(label, quote=False)}</b>"
    if parse_mode == "MarkdownV2":
        return f"*{_escape(label, '\\' + MARKDOWN_V2_RESERVED)}*"
    if parse_mode == "Markdown":
        return f"*{_escape(label, LEGACY_MARKDOWN_RESERVED)}*"
    return label


def format_message(title: str, body: str, parse_mode: str = "Markdown") -> str:
    """Render a bold uppercase title, a blank line, then the body unchanged."""
    return f"{render_title(title, parse_mode)}\n\n{body}"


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
