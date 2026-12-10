"""JavaScript Alerts page (/javascript_alerts)."""

from playwright.sync_api import Page

from framework.ui.elements.button import Button
from framework.ui.elements.label import Label
from framework.ui.pages.base_page import BasePage


class JavaScriptAlertsPage(BasePage):
    """Page with buttons that open alert, confirm and prompt dialogs."""

    PATH = "/javascript_alerts"

    def __init__(self, page: Page):
        heading = Label(page, page.get_by_role("heading", name="JavaScript Alerts"), "JavaScript Alerts heading")
        super().__init__(page, heading, "JavaScript Alerts Page")
        self._result = Label(page, page.locator("#result"), "Result field")

    def click_button(self, button_text: str) -> None:
        """Click the button with the given text."""
        button = Button(self.page, self.page.get_by_role("button", name=button_text), f"Button '{button_text}'")
        button.click()

    def get_result_text(self) -> str:
        """Return the text of the Result field."""
        self._result.state.wait_for_displayed()
        return self._result.get_text()
