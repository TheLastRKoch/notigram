# Proposal

## Why

Telegram has no concept of Markdown/HTML headings. The service currently renders
titles as `# {title}`, which shows up as a literal `#` in legacy `Markdown` and is
rejected outright by `MarkdownV2`, where `#` is a reserved character that must be
escaped. Notifications therefore either look broken or fail to send with a 400
from the Bot API.

## What Changes

- **BREAKING** — Replace the `# {title}` heading with a bold, uppercase title
  rendered for the active `PARSE_MODE`:
  - `Markdown` (legacy): `*TITLE*`
  - `MarkdownV2`: `*TITLE*`, with reserved characters escaped
  - `HTML`: `<b>TITLE</b>`, with HTML special characters escaped
  - unrecognized mode: `TITLE`, plain text with no markup
- Escape reserved characters in the title for the active parse mode so a title
  can never break delivery.
- Keep the body byte-for-byte unchanged; document that callers are responsible
  for escaping `MarkdownV2` reserved characters in `body`.
- Keep the existing layout: rendered title, one blank line, then the body.
- Update the test suite and the README message-format and parse-mode guidance.

## Capabilities

### New Capabilities

- `telegram-message-formatting`: how a notification `title` and `body` are
  rendered into Telegram message text for each supported parse mode.

### Modified Capabilities

None.

## Impact

- `src/telegram.py` — `format_message`, plus parse-mode-aware escaping helpers.
- `tests/test_telegram.py` — expectations for the new title rendering across modes.
- `README.md` — message format description and `MarkdownV2` escaping guidance.
- `src/main.py` — passes the configured `PARSE_MODE` to the renderer.
