"""Steps for the Data Tables page."""

from behave import then, when

from pages.data_tables_page import DataTablesPage

LAST_NAME_COLUMN = "Last Name"
NAMES_SEPARATOR = ", "


@when('I find the row with last name "{last_name}" in the Example 1 table')
def step_find_row(context, last_name):
    rows = context.page_factory.get_page(DataTablesPage).get_example_1_rows()
    matching_rows = [row for row in rows if row[LAST_NAME_COLUMN] == last_name]
    assert matching_rows, f"No row with last name '{last_name}' was found"
    context.table_row = matching_rows[0]


@then('the "{column_name}" value of the row is "{expected_value}"')
def step_check_row_value(context, column_name, expected_value):
    actual_value = context.table_row[column_name]
    assert actual_value == expected_value, f"Expected {column_name} '{expected_value}', but got '{actual_value}'"


@when('I click the "{column_name}" column header in the Example 1 table')
def step_click_column_header(context, column_name):
    context.page_factory.get_page(DataTablesPage).click_example_1_column_header(column_name)


@then('the last names in the Example 1 table are "{expected_names}"')
def step_check_last_names_order(context, expected_names):
    rows = context.page_factory.get_page(DataTablesPage).get_example_1_rows()
    actual_names = [row[LAST_NAME_COLUMN] for row in rows]
    expected_list = expected_names.split(NAMES_SEPARATOR)
    assert actual_names == expected_list, f"Expected order {expected_list}, but got {actual_names}"
