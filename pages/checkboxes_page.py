"""Checkboxes page (/checkboxes)."""

from playwright.sync_api import Page

from framework.ui.elements.checkbox import Checkbox
from framework.ui.elements.label import Label
from framework.ui.pages.base_page import BasePage


class CheckboxesPage(BasePage):
    """Page with two checkboxes in a form."""

    PATH = "/checkboxes"

    def __init__(self, page: Page):
        heading = Label(page, page.get_by_role("heading", name="Checkboxes"), "Checkboxes heading")
        super().__init__(page, heading, "Checkboxes Page")
        self._checkboxes = page.locator("#checkboxes input[type='checkbox']")

    def is_checkbox_checked(self, number: int) -> bool:
        """Return True when the checkbox with the given number (starting from 1) is checked."""
        return self._get_checkbox(number).is_checked()

    def click_checkbox(self, number: int) -> None:
        """Click the checkbox with the given number (starting from 1)."""
        self._get_checkbox(number).click()

    def get_checkboxes_count(self) -> int:
        """Return how many checkboxes are on the page."""
        return self._checkboxes.count()

    def _get_checkbox(self, number: int) -> Checkbox:
        """Return the checkbox element by its position on the page."""
        return Checkbox(self.page, self._checkboxes.nth(number - 1), f"Checkbox {number}")
