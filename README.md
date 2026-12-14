# CQC UI Automation

This project automates the UI test case from the CQC assignment.
The tests run on https://the-internet.herokuapp.com and cover all 20 steps of the test case.

I used Python, Playwright and Behave. Allure is used for the report.

## How to set up

Create a virtual environment and install the packages:

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
playwright install
```

## Which file has which steps

* `form_authentication.feature`: steps 1 to 4 (main page, login, logout)
* `form_elements.feature`: steps 5 to 7 (checkboxes, dropdown, add and remove elements)
* `dynamic_content.feature`: steps 8 and 9 (dynamic loading and dynamic controls)
* `javascript_alerts.feature`: steps 10 to 12 (alert, confirm and prompt)
* `frames_and_windows.feature`: steps 13 and 14 (nested frames and new tab)
* `mouse_and_keyboard.feature`: steps 15 to 17 (hover, drag and drop, key presses)
* `tables_and_files.feature`: steps 18 to 20 (table, file upload, broken images)

## Project structure

* `configs/` base URL and folder paths
* `framework/` browser, elements, BasePage and logger
* `pages/` page objects for each page of the site
* `tests/features/` feature files and `environment.py`
* `tests/features/steps/` step definitions with the checks
* `tests/resources/` the file for the upload test
