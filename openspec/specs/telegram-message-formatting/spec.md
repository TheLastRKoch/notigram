# telegram-message-formatting Specification

## Purpose

Define how a notification's `title` and `body` become the `text` sent to
Telegram, so titles render as visually prominent text instead of unsupported
Markdown headings, and so delivery does not fail on unescaped characters.

## Requirements

### Requirement: Title is a bold, uppercase label

The service MUST uppercase the title using Unicode uppercase mapping and render
it with bold formatting appropriate to the active parse mode. It MUST NOT emit
Markdown or HTML heading syntax.

#### Scenario: Legacy Markdown title

- **WHEN** `PARSE_MODE` is `Markdown` and the title is `Deploy finished`
- **THEN** the title line is `*DEPLOY FINISHED*` and the message contains no `#` heading prefix

#### Scenario: Non-ASCII title

- **WHEN** `PARSE_MODE` is `Markdown` and the title is `Grüße`
- **THEN** the title line is `*GRÜSSE*`

### Requirement: Title markup follows the configured parse mode

When `PARSE_MODE` is:

- `Markdown` (legacy), the title line MUST be `*TITLE*`.
- `MarkdownV2`, the title line MUST be `*TITLE*` with MarkdownV2 reserved
  characters escaped.
- `HTML`, the title line MUST be `<b>TITLE</b>` with HTML special characters
  escaped.
- any other value, including empty, the title line MUST be the plain uppercase
  title with no markup.

#### Scenario: MarkdownV2 title with reserved characters

- **WHEN** `PARSE_MODE` is `MarkdownV2` and the title is `Release v1.0.1`
- **THEN** the title line is `*RELEASE V1\.0\.1*`

#### Scenario: HTML title with special characters

- **WHEN** `PARSE_MODE` is `HTML` and the title is `Use <tag> & more`
- **THEN** the title line is `<b>USE &lt;TAG&gt; &amp; MORE</b>`

#### Scenario: Unrecognized parse mode

- **WHEN** `PARSE_MODE` is `PlainText` and the title is `Deploy finished`
- **THEN** the title line is `DEPLOY FINISHED` with no markup characters

### Requirement: Title escaping prevents formatting failures

Characters that would be interpreted as formatting by the active parse mode
MUST be escaped inside the title so that the bold wrapper remains valid and the
send succeeds.

#### Scenario: Legacy Markdown escapes emphasis characters

- **WHEN** `PARSE_MODE` is `Markdown` and the title is `Cost *increase*`
- **THEN** the title line is `*COST \*INCREASE\**`

#### Scenario: MarkdownV2 escapes all reserved characters

- **WHEN** `PARSE_MODE` is `MarkdownV2` and the title is `Build #7 (ok)`
- **THEN** every reserved character in the title (for example `#`, `(`, `)`) is prefixed with `\`

### Requirement: Body content is preserved verbatim

The service MUST NOT modify, escape, or interpret the body. Callers are
responsible for escaping characters that Telegram requires for the chosen parse
mode.

#### Scenario: Body with heading-like text

- **WHEN** the body is `### Hey` and `PARSE_MODE` is `MarkdownV2`
- **THEN** the body appears in the message exactly as `### Hey`

#### Scenario: Body with formatting characters

- **WHEN** the body is `Service **released**` and `PARSE_MODE` is `Markdown`
- **THEN** the body appears exactly as `Service **released**`

### Requirement: Message layout

The message text MUST place the rendered title on its own line, followed by one
blank line, followed by the body as given. An empty body MUST still produce the
title line and the separating blank line.

#### Scenario: Standard message

- **WHEN** the title is `Deploy` and the body is `done` with `PARSE_MODE` `Markdown`
- **THEN** the message text is `*DEPLOY*\n\ndone`

#### Scenario: Empty body

- **WHEN** the title is `Hi` and the body is empty with `PARSE_MODE` `Markdown`
- **THEN** the message text is `*HI*\n\n`
