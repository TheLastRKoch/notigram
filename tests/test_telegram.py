from telegram import format_message


def test_markdown_title_is_bold_and_uppercase():
    assert format_message("Deploy", "done", "Markdown") == "*DEPLOY*\n\ndone"


def test_markdown_is_the_default_parse_mode():
    assert format_message("Deploy", "done") == "*DEPLOY*\n\ndone"


def test_empty_body_keeps_the_separator():
    assert format_message("Hi", "", "Markdown") == "*HI*\n\n"


def test_non_ascii_title_uses_unicode_uppercase():
    assert format_message("Grüße", "", "Markdown") == "*GRÜSSE*\n\n"


def test_legacy_markdown_title_escapes_emphasis_characters():
    assert format_message("Cost *increase*", "b", "Markdown") == "*COST \\*INCREASE\\**\n\nb"


def test_markdownv2_title_escapes_reserved_characters():
    assert format_message("Release v1.0.1", "b", "MarkdownV2") == "*RELEASE V1\\.0\\.1*\n\nb"


def test_markdownv2_title_escapes_hash_and_parentheses():
    assert (
        format_message("Build #7 (ok)", "b", "MarkdownV2")
        == "*BUILD \\#7 \\(OK\\)*\n\nb"
    )


def test_html_title_escapes_special_characters():
    assert (
        format_message("Use <tag> & more", "b", "HTML")
        == "<b>USE &lt;TAG&gt; &amp; MORE</b>\n\nb"
    )


def test_unknown_parse_mode_renders_plain_title():
    assert format_message("Deploy finished", "b", "PlainText") == "DEPLOY FINISHED\n\nb"


def test_body_is_preserved_verbatim_in_markdownv2():
    assert format_message("Title", "### Hey", "MarkdownV2") == "*TITLE*\n\n### Hey"


def test_body_is_preserved_verbatim_in_markdown():
    assert (
        format_message("Title", "Service **released**", "Markdown")
        == "*TITLE*\n\nService **released**"
    )


def test_body_is_preserved_verbatim_in_html():
    assert format_message("Title", "<raw> & stuff", "HTML") == "<b>TITLE</b>\n\n<raw> & stuff"
