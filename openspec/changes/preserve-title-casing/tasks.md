# Tasks

## 1. Preserve title casing

- [x] 1.1 Stop uppercasing in `render_title` so the title is wrapped exactly as submitted (`*Deploy finished*`, `<b>Deploy finished</b>`), keeping the per-mode markup and the plain fallback for unrecognized modes. Verify with the unit tests asserting exact output for each mode.
- [x] 1.2 Confirm escaping still applies to the original-case title for every mode (`Cost *increase*` → `*Cost \*increase\**`, `Build #7 (ok)` → `*Build \#7 \(ok\)*`, HTML special characters escaped). Verify with unit tests using mixed-case titles containing reserved characters.

## 2. Update the tests

- [x] 2.1 Update `tests/test_telegram.py` expectations from uppercase to original casing across Markdown, MarkdownV2, HTML, unknown mode, escaping, and layout cases. Verify with `python -m pytest -q`.
- [x] 2.2 Add a regression test with a mixed-case title (for example `Deploy finished v1.2`) asserting the casing is preserved and no `#` heading prefix is emitted. Verify with `python -m pytest -q`.

## 3. Update the documentation

- [x] 3.1 Update `README.md` to describe a bold label that preserves the title's casing, with examples `*Deploy finished*` and `<b>Deploy finished</b>`. Verify by re-reading the rendered message-format section.
- [x] 3.2 Update the `.env.example` `PARSE_MODE` comment to say titles are bold labels with original casing. Verify it matches the behavior described in `README.md`.

## 4. Validate the change

- [x] 4.1 Run the full suite with `python -m pytest -q` and confirm every test passes.
- [x] 4.2 Run `openspec validate preserve-title-casing --strict` and confirm the change validates.
