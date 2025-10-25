import pytest
from playwright.sync_api import sync_playwright
from bots.sites import example_site

def test_example_bot():
    with sync_playwright() as p:
        # This is a basic test that can be expanded.
        # It currently doesn't assert anything.
        example_site.run(p)
