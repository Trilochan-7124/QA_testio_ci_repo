from __future__ import annotations

import pytest

from src.core.ui.pages.home_page import HomePage


SOLUTIONS_FEATURES = [
    "Human Experience Testing",
    "Managed Testing Services",
    "Professional Crowdtesting",
    "Localization & Testing",
]


@pytest.mark.ui
def test_solutions_features(page, settings) -> None:
    home_page = HomePage(page)
    home_page.open_home(str(settings["base_url"]))
    home_page.assert_home_page_loaded(str(settings["base_url"]))
    home_page.assert_navigation_items("SOLUTIONS", SOLUTIONS_FEATURES)
