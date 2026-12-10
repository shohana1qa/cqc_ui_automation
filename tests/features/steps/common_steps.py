"""Steps that are not bound to a specific page."""

from behave import given, then

from configs.settings import BASE_URL
from pages.add_remove_elements_page import AddRemoveElementsPage
from pages.checkboxes_page import CheckboxesPage
from pages.dropdown_page import DropdownPage
from pages.dynamic_controls_page import DynamicControlsPage
from pages.dynamic_loading_page import DynamicLoadingPage
from pages.javascript_alerts_page import JavaScriptAlertsPage
from pages.main_page import MainPage

PAGES = {
    "main": MainPage,
    "Checkboxes": CheckboxesPage,
    "Dropdown": DropdownPage,
    "Add/Remove Elements": AddRemoveElementsPage,
    "Dynamic Loading": DynamicLoadingPage,
    "Dynamic Controls": DynamicControlsPage,
    "JavaScript Alerts": JavaScriptAlertsPage,
}


@given("the {page_name} page is open")
def step_open_page(context, page_name):
    page_class = PAGES[page_name]
    context.browser.open_url(f"{BASE_URL}{page_class.PATH}")
    context.page_factory.get_page(page_class).wait_for_page_to_load()


@then('the current URL ends with "{path}"')
def step_check_current_url(context, path):
    current_url = context.browser.get_current_url()
    assert current_url.endswith(path), f"Expected URL to end with '{path}', but it was '{current_url}'"
