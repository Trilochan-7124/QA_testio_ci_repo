from __future__ import annotations

import pytest

from src.core.ui.pages.home_page import HomePage


AI_IN_QA_FEATURES = [
    "Agentic QA",
    "AI Infused Application Testing",
]


@pytest.mark.ui
def test_ai_in_qa_features(page, settings) -> None:
    home_page = HomePage(page)
    home_page.open_home(str(settings["base_url"]))
    home_page.assert_home_page_loaded(str(settings["base_url"]))
    home_page.assert_navigation_items("AI IN QA", AI_IN_QA_FEATURES)
