from telegram import format_message


def test_format_message_renders_title_as_heading():
    assert format_message("Deploy", "Body **bold**") == "# Deploy\n\nBody **bold**"


def test_format_message_empty_body():
    assert format_message("Hi", "") == "# Hi\n\n"
