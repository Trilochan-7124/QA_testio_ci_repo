from __future__ import annotations

import pytest

from src.core.ui.pages.home_page import HomePage


@pytest.mark.ui
def test_home_page_url_and_login_feature(page, settings) -> None:
    home_page = HomePage(page)
    home_page.open_home(str(settings["base_url"]))
    home_page.assert_home_page_loaded(str(settings["base_url"]))
    home_page.assert_login_feature()
