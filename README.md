# CQC UI Automation

Automated UI test case for https://the-internet.herokuapp.com built with Behave and Playwright.

## Setup

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
playwright install
copy .env.example .env   # then fill in TEST_USER and TEST_PASSWORD
```

## Run

```bash
behave                                   # all scenarios
behave -D browser=firefox -D headless=true
allure serve allure-results              # open the report
```

## Structure

- `framework/` core wrappers: browser, elements, BasePage, logger
- `pages/` page objects of the application (`components/` holds shared blocks)
- `tests/features/` feature files and Behave hooks (`environment.py`)
- `tests/features/steps/` step definitions with assertions
