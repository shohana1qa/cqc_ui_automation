"""Steps for the main page."""

from behave import given, step, then

from configs.settings import BASE_URL
from pages.main_page import MainPage


@given("the main page is open")
def step_open_main_page(context):
    context.browser.open_url(BASE_URL)
    main_page = context.page_factory.get_page(MainPage)
    main_page.wait_for_page_to_load()


@then('the page title is "{expected_title}"')
def step_check_page_title(context, expected_title):
    main_page = context.page_factory.get_page(MainPage)
    actual_title = main_page.get_title()
    assert actual_title == expected_title, f"Expected title '{expected_title}', but got '{actual_title}'"


@then('the main heading contains "{expected_text}"')
def step_check_main_heading(context, expected_text):
    main_page = context.page_factory.get_page(MainPage)
    heading = main_page.get_heading_text()
    assert expected_text in heading, f"Heading '{heading}' does not contain '{expected_text}'"


@then("the list of example links is not empty")
def step_check_example_links(context):
    main_page = context.page_factory.get_page(MainPage)
    assert main_page.get_example_links_count() > 0, "The list of example links is empty"


@step('I follow the "{link_text}" link')
def step_follow_link(context, link_text):
    main_page = context.page_factory.get_page(MainPage)
    main_page.click_example_link(link_text)
