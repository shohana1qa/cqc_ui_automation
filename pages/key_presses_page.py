"""Key Presses page (/key_presses)."""

from playwright.sync_api import Page

from framework.ui.constants.keyboard import Keys
from framework.ui.elements.input import Input
from framework.ui.elements.label import Label
from framework.ui.pages.base_page import BasePage


class KeyPressesPage(BasePage):
    """Page that shows the last key pressed in its input field."""

    PATH = "/key_presses"

    def __init__(self, page: Page):
        heading = Label(page, page.get_by_role("heading", name="Key Presses"), "Key Presses heading")
        super().__init__(page, heading, "Key Presses Page")
        self._input_field = Input(page, page.locator("#target"), "Key input field")
        self._result = Label(page, page.locator("#result"), "Key press result")

    def focus_input_field(self) -> None:
        """Put the cursor into the input field."""
        self._input_field.click()

    def press_key(self, key: Keys) -> None:
        """Press the given key on the keyboard."""
        self.page.keyboard.press(key.value)

    def get_result_text(self) -> str:
        """Wait for the result and return its text."""
        self._result.state.wait_for_displayed()
        return self._result.get_text()
