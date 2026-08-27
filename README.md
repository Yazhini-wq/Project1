# Playwright Test Automation Portfolio

A clean, production-style test automation project built with **pytest** +
**pytest-playwright**, demonstrating the **Page Object Model (POM)** pattern
across three real-world flows:

| Flow | Target | File |
|---|---|---|
| 1. Login | https://the-internet.herokuapp.com/login | `tests/test_login.py` |
| 2. API data fetching | https://jsonplaceholder.typicode.com | `tests/test_api.py` |
| 3. UI verification (checkboxes, dropdown) | https://the-internet.herokuapp.com | `tests/test_ui_verification.py` |

This repo is meant to serve as a portfolio piece / "business card" showing
practical, maintainable test-automation skills: POM structure, fixtures,
API testing, Dockerization, and CI via GitHub Actions.

## Project Structure

```
.
├── pages/                    # Page Object Model classes
│   ├── base_page.py
│   ├── login_page.py
│   ├── checkboxes_page.py
│   ├── dropdown_page.py
│   └── api_client.py
├── tests/                    # Test suite
│   ├── conftest.py
│   ├── test_login.py
│   ├── test_api.py
│   └── test_ui_verification.py
├── .github/workflows/
│   └── run-tests.yml         # CI pipeline
├── Dockerfile
├── pytest.ini
├── requirements.txt
└── README.md
```

## Prerequisites

- Python 3.9+
- pip
- (Optional) Docker, if you want to run the suite in a container

## 1. Install dependencies locally

```bash
# Create and activate a virtual environment (recommended)
python -m venv .venv
.venv\Scripts\activate        # Windows
# source .venv/bin/activate   # macOS/Linux

# Install Python dependencies
pip install -r requirements.txt

# Install the Playwright browser binaries (one-time setup)
playwright install
```

## 2. Run the tests locally

Run the full suite:

```bash
pytest
```

Run a single flow:

```bash
pytest tests/test_login.py
pytest tests/test_api.py
pytest tests/test_ui_verification.py
```

Run in headed mode (watch the browser) or on a different browser:

```bash
pytest --headed
pytest --browser firefox
```

The base URL for UI tests (`https://the-internet.herokuapp.com`) is
already configured in `pytest.ini` via `--base-url`, so Page Objects
navigate with relative paths (e.g. `LoginPage(page).open()`).

## 3. Build and run with Docker

Build the image:

```bash
docker build -t playwright-portfolio .
```

Run the full suite in the container:

```bash
docker run --rm playwright-portfolio
```

Run a specific test file in the container:

```bash
docker run --rm playwright-portfolio pytest tests/test_login.py
```

## 4. Continuous Integration

`.github/workflows/run-tests.yml` runs the entire suite automatically on
every push and pull request to `main`, installs Playwright's browser
binaries, executes `pytest`, and uploads traces/results as build
artifacts for debugging failures.

## Design Notes

- **Page Object Model**: every page under test is represented by a class
  in `pages/`, encapsulating locators and user actions. Tests only call
  high-level methods (`login()`, `toggle()`, `select_option()`), keeping
  them readable and resilient to markup changes.
- **API flow**: `pages/api_client.py` wraps Playwright's
  `APIRequestContext` to test a REST API (JSONPlaceholder) the same way
  UI flows are tested, showing both UI and API automation skills in one
  suite.
- **Fixtures**: `pytest-playwright` supplies the `page` and `browser`
  fixtures; `tests/conftest.py` adds an `api_request_context` fixture
  for the API flow.
