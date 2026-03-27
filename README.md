# Python Test Automation Framework

Starter framework for ETL, API, and UI automation with:

- `pytest` as the test runner
- `requests` for API validation
- `playwright` for UI automation
- `pytest-html` for HTML reports
- config-driven execution through YAML
- schema validation and auth-ready API helpers
- reusable ETL pipeline components
- CI artifact publishing for reports

## Setup

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python -m playwright install chrome
```

## Run tests locally

Run the full suite:

```bash
python -m pytest
```

Run only UI tests:

```bash
python -m pytest tests/ui
```

Run a single test file:

```bash
python -m pytest tests/ui/test_Capabilities.py
```

Run one test case:

```bash
python -m pytest tests/ui/test_Capabilities.py -k test_payments_testing
```

## Default environments

Configuration is stored in [settings.yaml](d:/AI_projects/codex_project/config/settings.yaml).

`qa` defaults:
- `base_url: https://test.io/`
- `browser: chrome`
- `headless: false`

`ci` defaults:
- `base_url: https://test.io/`
- `browser: chromium`
- `headless: true`

Environment variable overrides are still supported by [config.py](d:/AI_projects/codex_project/src/core/config.py), but they are optional.

## CI

GitHub Actions workflow in [test-automation.yml](d:/AI_projects/codex_project/.github/workflows/test-automation.yml) now runs automatically on push and pull request.

CI flow:
1. Checks out the repo.
2. Installs Python dependencies.
3. Installs Playwright Chromium.
4. Uses `TEST_ENV=ci`.
5. Runs `python -m pytest`.
6. Uploads `reports/` as an artifact.

## Reports

The HTML report is generated at [report.html](d:/AI_projects/codex_project/reports/report.html).
Screenshots are saved in [screenshots](d:/AI_projects/codex_project/reports/screenshots).
