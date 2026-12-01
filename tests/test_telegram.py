from telegram import format_message


def test_markdown_title_is_bold_and_keeps_casing():
    assert format_message("Deploy finished", "done", "Markdown") == "*Deploy finished*\n\ndone"


def test_markdown_is_the_default_parse_mode():
    assert format_message("Deploy finished", "done") == "*Deploy finished*\n\ndone"


def test_empty_body_keeps_the_separator():
    assert format_message("Hi", "", "Markdown") == "*Hi*\n\n"


def test_non_ascii_title_keeps_casing():
    assert format_message("Grüße", "", "Markdown") == "*Grüße*\n\n"


def test_legacy_markdown_title_escapes_emphasis_characters():
    assert format_message("Cost *increase*", "b", "Markdown") == "*Cost \\*increase\\**\n\nb"


def test_markdownv2_title_escapes_reserved_characters():
    assert format_message("Release v1.0.1", "b", "MarkdownV2") == "*Release v1\\.0\\.1*\n\nb"


def test_markdownv2_title_escapes_hash_and_parentheses():
    assert (
        format_message("Build #7 (ok)", "b", "MarkdownV2")
        == "*Build \\#7 \\(ok\\)*\n\nb"
    )


def test_html_title_escapes_special_characters():
    assert (
        format_message("Use <tag> & more", "b", "HTML")
        == "<b>Use &lt;tag&gt; &amp; more</b>\n\nb"
    )


def test_unknown_parse_mode_renders_plain_title():
    assert format_message("Deploy finished", "b", "PlainText") == "Deploy finished\n\nb"


def test_body_is_preserved_verbatim_in_markdownv2():
    assert format_message("Title", "### Hey", "MarkdownV2") == "*Title*\n\n### Hey"


def test_body_is_preserved_verbatim_in_markdown():
    assert (
        format_message("Title", "Service **released**", "Markdown")
        == "*Title*\n\nService **released**"
    )


def test_body_is_preserved_verbatim_in_html():
    assert format_message("Title", "<raw> & stuff", "HTML") == "<b>Title</b>\n\n<raw> & stuff"


def test_mixed_case_title_preserves_casing_and_emits_no_heading():
    text = format_message("Deploy finished v1.2", "", "Markdown")
    assert text == "*Deploy finished v1.2*\n\n"
    assert not text.startswith("# ")
