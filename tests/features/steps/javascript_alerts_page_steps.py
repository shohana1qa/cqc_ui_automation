"""Steps for the JavaScript Alerts page."""

from behave import then, when

from framework.ui.browser.dialog import DialogHandler
from pages.javascript_alerts_page import JavaScriptAlertsPage

DIALOG_ACTIONS = {
    "accept": DialogHandler.accept,
    "cancel": DialogHandler.dismiss,
}


@when('I click "{button_text}" and {action} the dialog')
def step_click_and_handle_dialog(context, button_text, action):
    alerts_page = context.page_factory.get_page(JavaScriptAlertsPage)
    context.dialog_text = context.browser.dialog.handle_next_dialog(
        trigger=lambda: alerts_page.click_button(button_text),
        action_func=DIALOG_ACTIONS[action],
    )


@when('I click "{button_text}", enter "{text}" and confirm')
def step_click_and_fill_prompt(context, button_text, text):
    alerts_page = context.page_factory.get_page(JavaScriptAlertsPage)
    context.dialog_text = context.browser.dialog.handle_next_dialog(
        trigger=lambda: alerts_page.click_button(button_text),
        action_func=DialogHandler.type_and_accept,
        prompt_text=text,
    )


@then('the dialog text is "{expected_text}"')
def step_check_dialog_text(context, expected_text):
    actual_text = context.dialog_text
    assert actual_text == expected_text, f"Expected dialog text '{expected_text}', but got '{actual_text}'"


@then('the result is "{expected_text}"')
def step_check_result(context, expected_text):
    actual_text = context.page_factory.get_page(JavaScriptAlertsPage).get_result_text()
    assert actual_text == expected_text, f"Expected result '{expected_text}', but got '{actual_text}'"
