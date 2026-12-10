"""Steps for the Checkboxes page."""

from behave import step, when

from framework.ui.constants.elements import CheckboxState
from pages.checkboxes_page import CheckboxesPage


@step("checkbox {number:d} is {state}")
def step_check_checkbox_state(context, number, state):
    checkboxes_page = context.page_factory.get_page(CheckboxesPage)
    expected_checked = state == CheckboxState.CHECKED.value
    actual_checked = checkboxes_page.is_checkbox_checked(number)
    assert actual_checked == expected_checked, f"Checkbox {number} is expected to be {state}"


@when("I click each checkbox")
def step_click_each_checkbox(context):
    checkboxes_page = context.page_factory.get_page(CheckboxesPage)
    for number in range(1, checkboxes_page.get_checkboxes_count() + 1):
        checkboxes_page.click_checkbox(number)
