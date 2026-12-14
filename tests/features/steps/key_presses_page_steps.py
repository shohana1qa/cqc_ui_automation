"""Steps for the Key Presses page."""

from behave import then, when

from framework.ui.constants.keyboard import Keys
from pages.key_presses_page import KeyPressesPage


@when("I focus the input field and press {key_name}")
def step_press_key(context, key_name):
    key_presses_page = context.page_factory.get_page(KeyPressesPage)
    key_presses_page.focus_input_field()
    key_presses_page.press_key(Keys[key_name])


@then('the key press result is "{expected_text}"')
def step_check_key_press_result(context, expected_text):
    actual_text = context.page_factory.get_page(KeyPressesPage).get_result_text()
    assert actual_text == expected_text, f"Expected result '{expected_text}', but got '{actual_text}'"
