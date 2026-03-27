from __future__ import annotations

from playwright.sync_api import Page


class BasePage:
    def __init__(self, page: Page) -> None:
        self.page = page

    def open(self, url: str) -> None:
        self.page.goto(url, wait_until="domcontentloaded")

    def click(self, selector: str) -> None:
        self.page.locator(selector).click()

    def fill(self, selector: str, value: str) -> None:
        self.page.locator(selector).fill(value)

    def text_of(self, selector: str) -> str:
        return self.page.locator(selector).inner_text()

    def screenshot(self, path: str) -> None:
        self.page.screenshot(path=path, full_page=True)
