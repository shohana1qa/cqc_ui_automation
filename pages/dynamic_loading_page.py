"""Dynamic Loading example 1 page (/dynamic_loading/1)."""

from playwright.sync_api import Page

from framework.ui.constants.timeouts import Timeouts
from framework.ui.elements.button import Button
from framework.ui.elements.label import Label
from framework.ui.pages.base_page import BasePage


class DynamicLoadingPage(BasePage):
    """Page where a hidden text is shown after a loading indicator."""

    PATH = "/dynamic_loading/1"

    def __init__(self, page: Page):
        heading = Label(page, page.get_by_role("heading", name="Example 1: Element on page that is hidden"),
                        "Dynamic loading example heading")
        super().__init__(page, heading, "Dynamic Loading Page")
        self._start_button = Button(page, page.get_by_role("button", name="Start"), "Start button")
        self._loading_indicator = Label(page, page.locator("#loading"), "Loading indicator")
        self._result_text = Label(page, page.locator("#finish"), "Result text")

    def click_start_button(self) -> None:
        """Start the loading."""
        self._start_button.click()

    def wait_for_loading_indicator_to_appear(self) -> None:
        """Wait until the loading indicator becomes visible."""
        self._loading_indicator.state.wait_for_displayed()

    def wait_for_loading_indicator_to_disappear(self) -> None:
        """Wait until the loading indicator is hidden again."""
        self._loading_indicator.state.wait_for_displayed(timeout=Timeouts.WAIT_LOADER_DISAPPEAR, expected=False)

    def get_result_text(self) -> str:
        """Wait for the result and return its text."""
        self._result_text.state.wait_for_displayed()
        return self._result_text.get_text()
