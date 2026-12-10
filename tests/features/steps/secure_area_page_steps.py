"""Steps for the Secure Area page."""

from behave import then, when

from pages.secure_area_page import SecureAreaPage


@then('a green message "{expected_text}" is displayed')
def step_check_success_message(context, expected_text):
    secure_area_page = context.page_factory.get_page(SecureAreaPage)
    secure_area_page.wait_for_page_to_load()
    flash_message = secure_area_page.flash_message
    message_text = flash_message.get_text()
    assert flash_message.is_success(), "The message is not displayed as a success (green)"
    assert message_text == expected_text, f"Expected message '{expected_text}', but got '{message_text}'"


@then("the Logout button is visible")
def step_check_logout_button(context):
    secure_area_page = context.page_factory.get_page(SecureAreaPage)
    assert secure_area_page.is_logout_button_displayed(), "The Logout button is not visible"


@when("I click the Logout button")
def step_click_logout(context):
    secure_area_page = context.page_factory.get_page(SecureAreaPage)
    secure_area_page.wait_for_page_to_load()
    secure_area_page.click_logout_button()
