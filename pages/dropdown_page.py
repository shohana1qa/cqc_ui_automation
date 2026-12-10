"""Dropdown List page (/dropdown)."""

from playwright.sync_api import Page

from framework.ui.elements.dropdown import Dropdown
from framework.ui.elements.label import Label
from framework.ui.pages.base_page import BasePage


class DropdownPage(BasePage):
    """Page with a single select element."""

    PATH = "/dropdown"

    def __init__(self, page: Page):
        heading = Label(page, page.get_by_role("heading", name="Dropdown List"), "Dropdown heading")
        super().__init__(page, heading, "Dropdown Page")
        self._dropdown = Dropdown(page, page.locator("#dropdown"), "Dropdown")

    def select_option(self, option_text: str) -> None:
        """Select the option with the given visible text."""
        self._dropdown.select_option(option_text)

    def get_selected_option_text(self) -> str:
        """Return the visible text of the selected option."""
        return self._dropdown.find_child_locator("option:checked").inner_text()

    def get_selected_option_value(self) -> str:
        """Return the value attribute of the selected option."""
        return self._dropdown.locator.input_value()

    def is_option_disabled(self, option_text: str) -> bool:
        """Return True when the option with the given text can not be selected."""
        option = self._dropdown.find_child_locator("option").filter(has_text=option_text)
        return option.is_disabled()
