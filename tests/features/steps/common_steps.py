"""Steps that are not bound to a specific page."""

from behave import then


@then('the current URL ends with "{path}"')
def step_check_current_url(context, path):
    current_url = context.browser.get_current_url()
    assert current_url.endswith(path), f"Expected URL to end with '{path}', but it was '{current_url}'"
