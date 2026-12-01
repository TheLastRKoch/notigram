# Tasks

## 1. Render titles per parse mode

- [x] 1.1 Replace the `# {title}` prefix in `src/telegram.py` with a title renderer that uppercases the title and wraps it in `*...*` for `Markdown` and `MarkdownV2`, `<b>...</b>` for `HTML`, and emits plain uppercase text for any other mode. Verify with unit tests asserting the exact title line for each mode.
- [x] 1.2 Escape title characters per parse mode: `\`, `*`, `_`, `` ` ``, `[` for legacy `Markdown`; all MarkdownV2 reserved characters for `MarkdownV2`; `&`, `<`, `>` for `HTML`. Verify with unit tests using titles that contain reserved characters.
- [x] 1.3 Keep the message layout as rendered title, one blank line, then the body unchanged. Verify with unit tests for a normal body and an empty body.

## 2. Cover the behavior with tests

- [x] 2.1 Update `tests/test_telegram.py` so expectations match the new output (`*DEPLOY*\n\ndone`, `*HI*\n\n`) and no longer assert a `#` heading. Verify with `python -m pytest -q`.
- [x] 2.2 Add tests for each scenario in `specs/telegram-message-formatting/spec.md`: legacy Markdown, MarkdownV2 with reserved characters, HTML with special characters, unrecognized parse mode, body preserved verbatim, and layout. Verify with `python -m pytest -q`.

## 3. Document the contract

- [x] 3.1 Update `README.md` to describe the bold uppercase title, remove the `# {title}` wording, and document that `MarkdownV2` bodies must escape reserved characters such as `#`, `-`, `.`, `(`, `)` themselves. Verify by re-reading the rendered README message-format section.
- [x] 3.2 Update the `.env.example` comment for `PARSE_MODE` to list the supported values and the escaping responsibility for `MarkdownV2`. Verify against `src/config.py` defaults.

## 4. Validate the change

- [x] 4.1 Run the full suite with `python -m pytest -q` and confirm every test passes.
- [x] 4.2 Run `openspec validate telegram-title-formatting --strict` and confirm the change validates.
