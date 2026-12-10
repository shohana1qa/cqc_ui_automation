"""Steps for the Dynamic Controls page."""

from behave import then, when

from pages.dynamic_controls_page import DynamicControlsPage


@when("I remove the checkbox")
def step_remove_checkbox(context):
    dynamic_controls_page = context.page_factory.get_page(DynamicControlsPage)
    dynamic_controls_page.click_remove_button()
    dynamic_controls_page.wait_for_checkbox_to_disappear()


@then("the checkbox is not displayed")
def step_check_checkbox_removed(context):
    dynamic_controls_page = context.page_factory.get_page(DynamicControlsPage)
    assert not dynamic_controls_page.is_checkbox_displayed(), "The checkbox is still displayed"


@then('the message "{expected_text}" is displayed in the checkbox section')
def step_check_checkbox_section_message(context, expected_text):
    actual_text = context.page_factory.get_page(DynamicControlsPage).get_checkbox_section_message()
    assert actual_text == expected_text, f"Expected message '{expected_text}', but got '{actual_text}'"


@when("I enable the input field")
def step_enable_input_field(context):
    dynamic_controls_page = context.page_factory.get_page(DynamicControlsPage)
    dynamic_controls_page.click_enable_button()
    dynamic_controls_page.wait_for_input_field_to_be_enabled()


@when('I type "{text}" into the input field')
def step_type_into_input_field(context, text):
    context.page_factory.get_page(DynamicControlsPage).type_into_input_field(text)


@then("the input field is enabled")
def step_check_input_field_enabled(context):
    dynamic_controls_page = context.page_factory.get_page(DynamicControlsPage)
    assert dynamic_controls_page.is_input_field_enabled(), "The input field is not enabled"


@then('the message "{expected_text}" is displayed in the input section')
def step_check_input_section_message(context, expected_text):
    actual_text = context.page_factory.get_page(DynamicControlsPage).get_input_section_message()
    assert actual_text == expected_text, f"Expected message '{expected_text}', but got '{actual_text}'"


@then('the input field value is "{expected_value}"')
def step_check_input_field_value(context, expected_value):
    actual_value = context.page_factory.get_page(DynamicControlsPage).get_input_field_value()
    assert actual_value == expected_value, f"Expected value '{expected_value}', but got '{actual_value}'"
