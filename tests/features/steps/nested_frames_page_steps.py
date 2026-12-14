"""Steps for the Nested Frames page."""

from behave import then

from pages.nested_frames_page import NestedFramesPage


@then('the middle frame text is "{expected_text}"')
def step_check_middle_frame_text(context, expected_text):
    actual_text = context.page_factory.get_page(NestedFramesPage).get_middle_frame_text()
    assert actual_text == expected_text, f"Expected middle frame text '{expected_text}', but got '{actual_text}'"


@then('the bottom frame text is "{expected_text}"')
def step_check_bottom_frame_text(context, expected_text):
    actual_text = context.page_factory.get_page(NestedFramesPage).get_bottom_frame_text()
    assert actual_text == expected_text, f"Expected bottom frame text '{expected_text}', but got '{actual_text}'"
