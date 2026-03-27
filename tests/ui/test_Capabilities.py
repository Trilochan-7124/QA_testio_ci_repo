from __future__ import annotations

from pathlib import Path

import pytest

from src.core.ui.pages.home_page import HomePage


def validate_capability_hover(page, settings, capability_name: str, screenshot_name: str) -> None:
    home_page = HomePage(page)
    home_page.assert_home_page_loaded(str(settings["base_url"]))
    home_page.assert_hover_item_visible("CAPABILITIES", capability_name)

    screenshot_path = home_page.take_section_screenshot(screenshot_name)
    assert Path(screenshot_path).exists()


@pytest.mark.ui
def test_payments_testing(page, settings) -> None:
    home_page = HomePage(page)
    home_page.assert_home_page_loaded(str(settings["base_url"]))
    home_page.open_hover_navigation_item("CAPABILITIES", "Payments Testing")
    home_page.wait_for_seconds(2)
    home_page.click_action("REQUEST QUOTE")
    home_page.wait_for_seconds(2)
    home_page.assert_text_visible("On-demand payments testing is just a click away.")
    home_page.click_first_available_action(["OK", "ACCEPT ALL"])

    screenshot_path = home_page.take_section_screenshot("capabilities-payments-testing.png")
    assert Path(screenshot_path).exists()


@pytest.mark.ui
def test_exploratory_testing(page, settings) -> None:
    validate_capability_hover(page, settings, "Exploratory Testing", "capabilities-exploratory-testing.png")


@pytest.mark.ui
def test_test_automation(page, settings) -> None:
    validate_capability_hover(page, settings, "Test Automation", "capabilities-test-automation.png")


@pytest.mark.ui
def test_streaming_and_ott_testing(page, settings) -> None:
    validate_capability_hover(page, settings, "Streaming & OTT Testing", "capabilities-streaming-and-ott-testing.png")


@pytest.mark.ui
def test_accessibility_testing(page, settings) -> None:
    validate_capability_hover(page, settings, "Accessibility Testing", "capabilities-accessibility-testing.png")


@pytest.mark.ui
def test_iot_connected_device_testing(page, settings) -> None:
    validate_capability_hover(page, settings, "IoT Connected Device Testing", "capabilities-iot-connected-device-testing.png")


@pytest.mark.ui
def test_load_and_performance_testing(page, settings) -> None:
    validate_capability_hover(page, settings, "Load & Performance Testing", "capabilities-load-and-performance-testing.png")


@pytest.mark.ui
def test_web_application_testing(page, settings) -> None:
    validate_capability_hover(page, settings, "Web Application Testing", "capabilities-web-application-testing.png")


@pytest.mark.ui
def test_mobile_testing(page, settings) -> None:
    validate_capability_hover(page, settings, "Mobile Testing", "capabilities-mobile-testing.png")


@pytest.mark.ui
def test_rapid_testing(page, settings) -> None:
    validate_capability_hover(page, settings, "Rapid Testing", "capabilities-rapid-testing.png")


@pytest.mark.ui
def test_regression_testing(page, settings) -> None:
    validate_capability_hover(page, settings, "Regression Testing", "capabilities-regression-testing.png")
