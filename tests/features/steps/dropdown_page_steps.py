"""Steps for the Dropdown List page."""

from behave import then, when

from pages.dropdown_page import DropdownPage


@when('I select "{option_text}" in the dropdown')
def step_select_option(context, option_text):
    context.page_factory.get_page(DropdownPage).select_option(option_text)


@then('the selected option is "{expected_text}" with value "{expected_value}"')
def step_check_selected_option(context, expected_text, expected_value):
    dropdown_page = context.page_factory.get_page(DropdownPage)
    actual_text = dropdown_page.get_selected_option_text()
    actual_value = dropdown_page.get_selected_option_value()
    assert actual_text == expected_text, f"Expected option '{expected_text}', but '{actual_text}' is selected"
    assert actual_value == expected_value, f"Expected value '{expected_value}', but got '{actual_value}'"


@then('the dropdown option "{option_text}" is disabled')
def step_check_option_disabled(context, option_text):
    dropdown_page = context.page_factory.get_page(DropdownPage)
    assert dropdown_page.is_option_disabled(option_text), f"Option '{option_text}' is not disabled"
