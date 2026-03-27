from __future__ import annotations

from datetime import datetime
from pathlib import Path
from typing import Any

import pytest
import requests
from playwright.sync_api import Browser, BrowserContext, Error, Page, Playwright, sync_playwright

from src.core.api.auth import BearerTokenAuth
from src.core.api.client import APIClient
from src.core.config import load_settings
from src.core.etl.pipeline import JsonFileSource, UsersTransformer


REPORTS_DIR = Path("reports")
SCREENSHOTS_DIR = REPORTS_DIR / "screenshots"
UI_TEST_ORDER = {
    "test_home_page.py": 1,
    "test_Capabilities.py": 2,
    "test_Ai_in_QA.py": 3,
    "test_by_industry.py": 4,
    "test_solutions.py": 5,
    "test_our_customer.py": 6,
}


def pytest_configure(config: pytest.Config) -> None:
    REPORTS_DIR.mkdir(exist_ok=True)
    SCREENSHOTS_DIR.mkdir(parents=True, exist_ok=True)
    config.addinivalue_line("markers", "api: mark API tests")
    config.addinivalue_line("markers", "ui: mark UI tests")
    config.addinivalue_line("markers", "etl: mark ETL tests")


def pytest_collection_modifyitems(items: list[pytest.Item]) -> None:
    original_order = {item.nodeid: index for index, item in enumerate(items)}

    def sort_key(item: pytest.Item) -> tuple[int, int]:
        if "ui" in item.keywords:
            file_name = Path(str(item.fspath)).name
            base_rank = UI_TEST_ORDER.get(file_name, 999)
            return (base_rank, original_order[item.nodeid])
        return (1000, original_order[item.nodeid])

    items.sort(key=sort_key)


def pytest_html_report_title(report) -> None:
    report.title = "Automation Test Execution Report"


@pytest.hookimpl(optionalhook=True)
def pytest_metadata(metadata: dict[str, str]) -> None:
    settings = load_settings()
    metadata["Environment"] = settings["environment"]
    metadata["Base URL"] = settings["base_url"]
    metadata["API URL"] = settings["api_base_url"]
    metadata["Executed At"] = datetime.now().isoformat(timespec="seconds")


@pytest.fixture(scope="session")
def settings() -> dict[str, object]:
    return load_settings()


@pytest.fixture(scope="session")
def api_session() -> requests.Session:
    session = requests.Session()
    yield session
    session.close()


@pytest.fixture(scope="session")
def api_client(settings: dict[str, object], api_session: requests.Session) -> APIClient:
    headers: dict[str, str] = {"Accept": "application/json"}
    token = BearerTokenAuth(token=str(settings.get("api_token", ""))).as_headers()
    headers.update(token)
    return APIClient(
        base_url=str(settings["api_base_url"]),
        session=api_session,
        default_headers=headers,
    )


@pytest.fixture(scope="session")
def playwright_instance() -> Playwright:
    with sync_playwright() as playwright:
        yield playwright


@pytest.fixture(scope="session")
def browser(playwright_instance: Playwright, settings: dict[str, object]) -> Browser:
    browser_name = str(settings["browser"]).lower()
    headless = bool(settings["headless"])

    if browser_name in {"chrome", "msedge"}:
        browser = playwright_instance.chromium.launch(headless=headless, channel=browser_name)
    else:
        launcher = getattr(playwright_instance, browser_name)
        browser = launcher.launch(headless=headless)

    yield browser
    browser.close()


@pytest.fixture(scope="session")
def context(browser: Browser, settings: dict[str, object]) -> BrowserContext:
    timeouts = settings["timeouts"]
    context = browser.new_context(ignore_https_errors=True)
    context.set_default_timeout(int(timeouts["action_ms"]))
    context.set_default_navigation_timeout(int(timeouts["page_load_ms"]))
    yield context
    context.close()


@pytest.fixture(scope="session")
def page(context: BrowserContext, settings: dict[str, object]) -> Page:
    shared_page = context.new_page()
    shared_page.goto(str(settings["base_url"]), wait_until="domcontentloaded")
    yield shared_page
    if not shared_page.is_closed():
        shared_page.close()


@pytest.fixture(autouse=True)
def ui_navigation_lifecycle(request: pytest.FixtureRequest, settings: dict[str, object]):
    if "ui" not in request.keywords:
        yield
        return

    shared_page = request.getfixturevalue("page")
    base_url = str(settings["base_url"])
    if not shared_page.is_closed():
        shared_page.goto(base_url, wait_until="domcontentloaded")
        shared_page.wait_for_timeout(500)
    yield
    if not shared_page.is_closed():
        shared_page.goto(base_url, wait_until="domcontentloaded")
        shared_page.wait_for_timeout(500)


@pytest.fixture(scope="session")
def etl_config(settings: dict[str, Any]) -> dict[str, str]:
    return dict(settings["etl"])


@pytest.fixture()
def users_pipeline(etl_config: dict[str, str]) -> UsersTransformer:
    source = JsonFileSource(Path(etl_config["source_path"]))
    return UsersTransformer(source=source)


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item: pytest.Item, call: pytest.CallInfo[object]):
    outcome = yield
    report = outcome.get_result()
    if report.when != "call" or report.passed or "page" not in item.fixturenames:
        return

    current_page = item.funcargs["page"]
    if current_page.is_closed():
        return

    screenshot_name = item.nodeid.replace("::", "_").replace("/", "_").replace("\\", "_")
    screenshot_path = SCREENSHOTS_DIR / f"{screenshot_name}.png"
    try:
        current_page.screenshot(path=str(screenshot_path), full_page=True)
    except Error:
        return
