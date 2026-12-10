"""Steps for the Dynamic Loading page."""

from behave import then, when

from pages.dynamic_loading_page import DynamicLoadingPage


@when("I click the Start button")
def step_click_start(context):
    context.page_factory.get_page(DynamicLoadingPage).click_start_button()


@then("the loading indicator appears and then disappears")
def step_check_loading_indicator(context):
    dynamic_loading_page = context.page_factory.get_page(DynamicLoadingPage)
    dynamic_loading_page.wait_for_loading_indicator_to_appear()
    dynamic_loading_page.wait_for_loading_indicator_to_disappear()


@then('the text "{expected_text}" is displayed')
def step_check_result_text(context, expected_text):
    actual_text = context.page_factory.get_page(DynamicLoadingPage).get_result_text()
    assert actual_text == expected_text, f"Expected text '{expected_text}', but got '{actual_text}'"
