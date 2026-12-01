# Proposal

## Why

Titles are currently uppercased (`*DEPLOY FINISHED*`). Authors want the title to
stay exactly as submitted (`*Deploy finished*`) while still using bold emphasis
instead of unsupported Markdown headings, so messages keep their intended
casing.

## What Changes

- **BREAKING** (relative to current output) — render the title with its original
  casing instead of converting it to uppercase, keeping the same per-mode bold
  markup:
  - `Markdown` (legacy): `*Deploy finished*`
  - `MarkdownV2`: `*Deploy finished*`, with reserved characters escaped
  - `HTML`: `<b>Deploy finished</b>`, with HTML special characters escaped
  - unrecognized mode: `Deploy finished`, plain text with no markup
- Rename the `telegram-message-formatting` requirement "Title is a bold,
  uppercase label" to "Title is a bold label".
- Keep escaping, body handling, and message layout exactly as they are.
- Update the test expectations and the README/`.env.example` wording.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

- `telegram-message-formatting`: the title keeps its original casing; markup,
  escaping, body handling, and layout are unchanged.

## Impact

- `src/telegram.py` — `render_title` no longer uppercases the title.
- `tests/test_telegram.py` — expectations change to original-case titles.
- `README.md`, `.env.example` — drop the "uppercase" wording.
