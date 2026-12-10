"""Dynamic Controls page (/dynamic_controls)."""

from playwright.sync_api import Page

from framework.ui.constants.timeouts import Timeouts
from framework.ui.elements.button import Button
from framework.ui.elements.checkbox import Checkbox
from framework.ui.elements.input import Input
from framework.ui.elements.label import Label
from framework.ui.pages.base_page import BasePage


class DynamicControlsPage(BasePage):
    """Page with a checkbox that can be removed and an input that can be enabled."""

    PATH = "/dynamic_controls"

    def __init__(self, page: Page):
        heading = Label(page, page.get_by_role("heading", name="Dynamic Controls"), "Dynamic Controls heading")
        super().__init__(page, heading, "Dynamic Controls Page")
        checkbox_section = page.locator("#checkbox-example")
        input_section = page.locator("#input-example")

        self._checkbox = Checkbox(page, checkbox_section.locator("#checkbox"), "Checkbox")
        self._remove_button = Button(page, checkbox_section.get_by_role("button", name="Remove"), "Remove button")
        self._checkbox_message = Label(page, checkbox_section.locator("#message"), "Checkbox section message")

        self._input_field = Input(page, input_section.get_by_role("textbox"), "Input field")
        self._enable_button = Button(page, input_section.get_by_role("button", name="Enable"), "Enable button")
        self._input_message = Label(page, input_section.locator("#message"), "Input section message")

    def click_remove_button(self) -> None:
        """Start removing the checkbox."""
        self._remove_button.click()

    def wait_for_checkbox_to_disappear(self) -> None:
        """Wait until the checkbox is removed from the page."""
        self._checkbox.state.wait_for_displayed(timeout=Timeouts.WAIT_LOADER_DISAPPEAR, expected=False)

    def is_checkbox_displayed(self) -> bool:
        """Return True when the checkbox is visible."""
        return self._checkbox.state.is_displayed()

    def get_checkbox_section_message(self) -> str:
        """Wait for the message of the checkbox section and return its text."""
        self._checkbox_message.state.wait_for_displayed()
        return self._checkbox_message.get_text()

    def click_enable_button(self) -> None:
        """Start enabling the input field."""
        self._enable_button.click()

    def wait_for_input_field_to_be_enabled(self) -> None:
        """Wait until the input field can be used."""
        self._input_field.state.wait_for_enabled(timeout=Timeouts.WAIT_LOADER_DISAPPEAR)

    def is_input_field_enabled(self) -> bool:
        """Return True when the input field is enabled."""
        return self._input_field.state.is_enabled()

    def type_into_input_field(self, text: str) -> None:
        """Type the given text into the input field."""
        self._input_field.type_text(text)

    def get_input_field_value(self) -> str:
        """Return the current value of the input field."""
        return self._input_field.get_value()

    def get_input_section_message(self) -> str:
        """Wait for the message of the input section and return its text."""
        self._input_message.state.wait_for_displayed()
        return self._input_message.get_text()
