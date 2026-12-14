"""Data Tables page (/tables)."""

from playwright.sync_api import Page

from framework.ui.elements.label import Label
from framework.ui.elements.table import Table
from framework.ui.pages.base_page import BasePage


class DataTablesPage(BasePage):
    """Page with the Example 1 table that can be sorted by clicking a column header."""

    PATH = "/tables"

    def __init__(self, page: Page):
        heading = Label(page, page.get_by_role("heading", name="Data Tables"), "Data Tables heading")
        super().__init__(page, heading, "Data Tables Page")
        self._example_1_table = Table(page, page.locator("#table1"), "Example 1 table")

    def get_example_1_rows(self) -> list[dict[str, str]]:
        """Return all rows of the Example 1 table as dictionaries: column name to cell text."""
        self._example_1_table.state.wait_for_displayed()
        return self._example_1_table.parse_table_content()

    def click_example_1_column_header(self, column_name: str) -> None:
        """Click the header of the given column in the Example 1 table to sort it."""
        header = self._example_1_table.locator.locator("thead th").filter(has_text=column_name)
        Label(self.page, header, f"Column header '{column_name}'").click()
