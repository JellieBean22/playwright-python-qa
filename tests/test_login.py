import pytest

def test_example_title(page):
    page.goto("https://example.com")
    assert "Example Domain" in page.title()