from __future__ import annotations

import re
from collections.abc import Iterable
from pathlib import Path

from playwright.sync_api import Page, expect

from src.core.ui.pages.base_page import BasePage


class HomePage(BasePage):
    def __init__(self, page: Page) -> None:
        super().__init__(page)

    def open_home(self, base_url: str) -> None:
        self.open(base_url)

    def assert_home_page_loaded(self, expected_url: str) -> None:
        normalized_url = expected_url.rstrip("/")
        expect(self.page).to_have_url(re.compile(rf"^{re.escape(normalized_url)}/?$"))
        expect(self.page).to_have_title("Home | Test IO")
        expect(self.page.locator("text=Next-Gen QA").first).to_be_visible()
        expect(self.page.locator("text=Humans + AI").first).to_be_visible()
        expect(self.page.locator("text=GET A DEMO").first).to_be_visible()

    def assert_login_feature(self) -> None:
        sign_in_link = self.page.locator("a[href*='app.test.io']").filter(has_text="Sign In").last
        sign_in_link.scroll_into_view_if_needed()
        expect(sign_in_link).to_be_visible()
        href = sign_in_link.get_attribute("href")
        assert href is not None
        assert "app.test.io" in href

    def scroll_to_section(self, section_name: str) -> None:
        section = self.page.get_by_text(section_name, exact=True).last
        section.scroll_into_view_if_needed()
        expect(section).to_be_visible()

    def assert_page_contains(self, expected_texts: Iterable[str]) -> None:
        page_text = self.page.locator("body").inner_text()
        for text in expected_texts:
            assert text in page_text

    def hover_navigation_menu(self, menu_label: str) -> None:
        self.page.evaluate("window.scrollTo(0, 0)")
        menu = self.page.locator("a:visible, button:visible").filter(has_text=menu_label).first
        expect(menu).to_be_visible()
        menu.hover()
        self.page.wait_for_timeout(500)

    def assert_navigation_items(self, menu_label: str, items: Iterable[str]) -> None:
        self.hover_navigation_menu(menu_label)
        for item in items:
            visible_item = self.page.locator("text=\"%s\"" % item).last
            expect(visible_item).to_be_visible()

    def assert_hover_item_visible(self, menu_label: str, item_label: str) -> None:
        self.hover_navigation_menu(menu_label)
        visible_item = self.page.locator("text=\"%s\"" % item_label).last
        expect(visible_item).to_be_visible()

    def open_hover_navigation_item(self, menu_label: str, item_label: str) -> None:
        self.hover_navigation_menu(menu_label)
        target_item = self.page.get_by_text(item_label, exact=True).last
        expect(target_item).to_be_visible()
        target_item.click()
        self.page.wait_for_load_state("domcontentloaded")

    def click_action(self, action_text: str) -> None:
        action = self.page.get_by_text(action_text, exact=True).first
        expect(action).to_be_visible()
        action.click()

    def click_first_available_action(self, action_texts: Iterable[str]) -> str:
        for action_text in action_texts:
            action = self.page.get_by_text(action_text, exact=True)
            for index in range(action.count()):
                candidate = action.nth(index)
                if candidate.is_visible():
                    candidate.click()
                    return action_text
        raise AssertionError(f"None of the actions were visible: {list(action_texts)}")

    def wait_for_seconds(self, seconds: int) -> None:
        self.page.wait_for_timeout(seconds * 1000)

    def assert_text_visible(self, text: str) -> None:
        target = self.page.get_by_text(text, exact=True).last
        target.scroll_into_view_if_needed()
        expect(target).to_be_visible()

    def assert_top_menu_visible(self, menu_label: str) -> None:
        menu = self.page.locator("a:visible, button:visible").filter(has_text=menu_label).first
        expect(menu).to_be_visible()

    def assert_page_title(self, expected_title: str) -> None:
        expect(self.page).to_have_title(expected_title)

    def take_section_screenshot(self, screenshot_name: str) -> Path:
        screenshot_path = Path("reports/screenshots") / screenshot_name
        self.screenshot(str(screenshot_path))
        return screenshot_path
