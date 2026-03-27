from __future__ import annotations

import pytest

from src.core.ui.pages.home_page import HomePage


@pytest.mark.ui
def test_our_customer_features(page, settings) -> None:
    home_page = HomePage(page)
    home_page.assert_home_page_loaded(str(settings["base_url"]))
    home_page.hover_navigation_menu("OUR CUSTOMERS")
    home_page.assert_top_menu_visible("OUR CUSTOMERS")
