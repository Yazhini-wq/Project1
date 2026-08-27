"""
Common ancestor for all Page Objects.

Every page class wraps a Playwright ``Page`` instance and exposes
high-level, intention-revealing methods instead of raw locators in
the test files. This keeps tests readable and makes the suite easy
to maintain when the UI changes.
"""
from __future__ import annotations

from playwright.sync_api import Page


class BasePage:
    """Base class holding the Playwright page and shared helpers."""

    path: str = "/"

    def __init__(self, page: Page) -> None:
        self.page = page

    def open(self) -> "BasePage":
        """Navigate to this page's path (relative to --base-url)."""
        self.page.goto(self.path)
        return self

    def title(self) -> str:
        return self.page.title()
