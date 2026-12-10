"""Add/Remove Elements page (/add_remove_elements/)."""

from playwright.sync_api import Page

from framework.ui.elements.button import Button
from framework.ui.elements.label import Label
from framework.ui.pages.base_page import BasePage


class AddRemoveElementsPage(BasePage):
    """Page where Delete buttons can be added and removed."""

    PATH = "/add_remove_elements/"

    def __init__(self, page: Page):
        heading = Label(page, page.get_by_role("heading", name="Add/Remove Elements"), "Add/Remove heading")
        super().__init__(page, heading, "Add/Remove Elements Page")
        self._add_button = Button(page, page.get_by_role("button", name="Add Element"), "Add Element button")
        self._delete_buttons = page.locator("#elements").get_by_role("button", name="Delete")

    def add_elements(self, count: int) -> None:
        """Click the Add Element button the given number of times."""
        for _ in range(count):
            self._add_button.click()

    def delete_elements(self, count: int) -> None:
        """Remove the given number of added elements, always the first one in the list."""
        for _ in range(count):
            Button(self.page, self._delete_buttons.first, "First Delete button").click()

    def get_delete_buttons_count(self) -> int:
        """Return how many Delete buttons are on the page."""
        return self._delete_buttons.count()
