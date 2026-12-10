"""Flash message shown at the top of the login and secure area pages."""

from playwright.sync_api import Page

from framework.ui.elements.label import Label

ERROR_CLASS = "error"
SUCCESS_CLASS = "success"


class FlashMessage:
    """Notification block that is red for errors and green for success."""

    def __init__(self, page: Page):
        self._message = Label(page, page.locator("#flash"), "Flash message")

    def get_text(self) -> str:
        """Return the message text without the close sign."""
        self._message.state.wait_for_displayed()
        return self._message.get_text().replace("×", "").strip()

    def is_error(self) -> bool:
        """Return True when the message is styled as an error (red)."""
        return ERROR_CLASS in self._get_classes()

    def is_success(self) -> bool:
        """Return True when the message is styled as a success (green)."""
        return SUCCESS_CLASS in self._get_classes()

    def _get_classes(self) -> list[str]:
        """Return the CSS classes of the message block."""
        return self._message.get_attribute("class").split()
