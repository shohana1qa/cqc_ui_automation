"""Steps for the Hovers page."""

from behave import step, then, when

from pages.hovers_page import HoversPage


@step("the caption of avatar {number:d} is not displayed")
def step_check_caption_hidden(context, number):
    hovers_page = context.page_factory.get_page(HoversPage)
    assert not hovers_page.is_caption_displayed(number), f"Caption of avatar {number} is displayed before hovering"


@when("I hover over avatar {number:d}")
def step_hover_over_avatar(context, number):
    context.page_factory.get_page(HoversPage).hover_over_avatar(number)


@then('the caption of avatar {number:d} is "{expected_text}"')
def step_check_caption_name(context, number, expected_text):
    actual_text = context.page_factory.get_page(HoversPage).get_caption_name(number)
    assert actual_text == expected_text, f"Expected caption '{expected_text}', but got '{actual_text}'"


@then("the View profile link of avatar {number:d} is displayed")
def step_check_view_profile_link(context, number):
    hovers_page = context.page_factory.get_page(HoversPage)
    assert hovers_page.is_view_profile_link_displayed(number), f"View profile link of avatar {number} is not displayed"
