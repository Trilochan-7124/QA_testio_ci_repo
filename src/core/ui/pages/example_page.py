from __future__ import annotations

from collections.abc import Iterable

from playwright.sync_api import expect

from src.core.ui.pages.base_page import BasePage


class ExamplePage(BasePage):
    def assert_loaded(self) -> None:
        expect(self.page).to_have_title("Home | Test IO")
        expect(self.page.locator("text=Next-Gen QA").first).to_be_visible()
        expect(self.page.locator("text=Humans + AI").first).to_be_visible()
        expect(self.page.locator("text=GET A DEMO").first).to_be_visible()

    def open_capabilities_section(self) -> None:
        self.page.locator("text=Capabilities").nth(1).scroll_into_view_if_needed()
        expect(self.page.locator("text=Capabilities").nth(1)).to_be_visible()

    def assert_capabilities_features(self, expected_features: Iterable[str]) -> None:
        page_text = self.page.locator("body").inner_text()
        for feature in expected_features:
            assert feature in page_text
