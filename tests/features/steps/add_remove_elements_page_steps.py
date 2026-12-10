"""Steps for the Add/Remove Elements page."""

from behave import step, then, when

from pages.add_remove_elements_page import AddRemoveElementsPage


@step("I add {count:d} elements")
def step_add_elements(context, count):
    context.page_factory.get_page(AddRemoveElementsPage).add_elements(count)


@when("I delete {count:d} elements")
def step_delete_elements(context, count):
    context.page_factory.get_page(AddRemoveElementsPage).delete_elements(count)


@then("{expected_count:d} Delete buttons are displayed")
def step_check_delete_buttons_count(context, expected_count):
    actual_count = context.page_factory.get_page(AddRemoveElementsPage).get_delete_buttons_count()
    assert actual_count == expected_count, f"Expected {expected_count} Delete buttons, but found {actual_count}"
