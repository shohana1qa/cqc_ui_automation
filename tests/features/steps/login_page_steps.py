"""Steps for the Form Authentication page."""

from behave import step, then

from framework.utils.env_provider import EnvProvider
from pages.login_page import LoginPage


def _login(context, username: str, password: str) -> None:
    """Wait for the login page and submit the given credentials."""
    login_page = context.page_factory.get_page(LoginPage)
    login_page.wait_for_page_to_load()
    login_page.login(username, password)


@step('I log in with username "{username}" and password "{password}"')
def step_login_with_credentials(context, username, password):
    _login(context, username, password)


@step("I log in with valid credentials")
def step_login_with_valid_credentials(context):
    _login(context, EnvProvider.test_user(), EnvProvider.test_password())


@then('a red message containing "{expected_text}" is displayed')
def step_check_error_message(context, expected_text):
    flash_message = context.page_factory.get_page(LoginPage).flash_message
    message_text = flash_message.get_text()
    assert flash_message.is_error(), "The message is not displayed as an error (red)"
    assert expected_text in message_text, f"Message '{message_text}' does not contain '{expected_text}'"


@then('the message "{expected_text}" is displayed on the login page')
def step_check_login_page_message(context, expected_text):
    login_page = context.page_factory.get_page(LoginPage)
    login_page.wait_for_page_to_load()
    message_text = login_page.flash_message.get_text()
    assert message_text == expected_text, f"Expected message '{expected_text}', but got '{message_text}'"
