"""Steps for the Multiple Windows page and the tab it opens."""

from behave import step, then, when

from pages.multiple_windows_page import MultipleWindowsPage
from pages.new_window_page import NewWindowPage


@step("I click the Click Here link and switch to the new tab")
def step_open_new_tab(context):
    windows_page = context.page_factory.get_page(MultipleWindowsPage)
    context.browser.open_in_new_tab(windows_page.click_here_link)


@when("I close the new tab and switch back to the original tab")
def step_close_new_tab(context):
    context.browser.window.close_current_window()
    context.browser.window.switch_to_first_window()


@then("{expected_count:d} tabs are open")
@then("{expected_count:d} tab is open")
def step_check_tabs_count(context, expected_count):
    actual_count = context.browser.window.get_windows_count()
    assert actual_count == expected_count, f"Expected {expected_count} tab(s), but found {actual_count}"


@then('the new tab heading is "{expected_text}"')
def step_check_new_tab_heading(context, expected_text):
    new_window_page = context.page_factory.get_page(NewWindowPage)
    new_window_page.wait_for_page_to_load()
    actual_text = new_window_page.get_heading_text()
    assert actual_text == expected_text, f"Expected heading '{expected_text}', but got '{actual_text}'"


@then('the original tab heading is "{expected_text}"')
def step_check_original_tab_heading(context, expected_text):
    windows_page = context.page_factory.get_page(MultipleWindowsPage)
    windows_page.wait_for_page_to_load()
    actual_text = windows_page.get_heading_text()
    assert actual_text == expected_text, f"Expected heading '{expected_text}', but got '{actual_text}'"
