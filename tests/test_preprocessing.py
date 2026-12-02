import pytest

from src.preprocess import clean_text


@pytest.mark.parametrize(
    "text, expected",
    [
        (None, ""),
        ("", ""),
        ("   ", ""),
        ("  Sri Lanka   is beautiful.  ",
         "Sri Lanka is beautiful."),
        ("The hotel was not clean.",
         "The hotel was not clean."),
        ("Ａmazing experience",
         "Amazing experience"),
        ("Visit https://example.com",
         "Visit [URL]"),
        ("Email hello@example.com",
         "Email [EMAIL]"),
    ]
)
def test_clean_text(text, expected):

    assert clean_text(text) == expected