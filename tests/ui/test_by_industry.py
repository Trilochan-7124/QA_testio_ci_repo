from __future__ import annotations

import pytest

from src.core.ui.pages.home_page import HomePage


BY_INDUSTRY_FEATURES = [
    "Retail & Ecommerce",
    "Insurance",
    "Financial Services",
    "Education",
    "Media/Entertainment/Telecom",
]


@pytest.mark.ui
def test_by_industry_features(page, settings) -> None:
    home_page = HomePage(page)
    home_page.open_home(str(settings["base_url"]))
    home_page.assert_home_page_loaded(str(settings["base_url"]))
    home_page.assert_navigation_items("BY INDUSTRY", BY_INDUSTRY_FEATURES)
