"""Steps for the Drag and Drop page."""

from behave import then, when

from pages.drag_and_drop_page import DragAndDropPage


@when('I drag block "{source_text}" onto block "{target_text}"')
def step_drag_block(context, source_text, target_text):
    context.page_factory.get_page(DragAndDropPage).drag_block_onto_block(source_text, target_text)


@then('block {position:d} is "{expected_text}"')
def step_check_block_text(context, position, expected_text):
    actual_text = context.page_factory.get_page(DragAndDropPage).get_block_text(position)
    assert actual_text == expected_text, f"Expected block {position} to be '{expected_text}', but got '{actual_text}'"
