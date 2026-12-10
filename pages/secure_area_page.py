"""Secure Area page (/secure) that is shown after a successful login."""

from playwright.sync_api import Page

from framework.ui.elements.button import Button
from framework.ui.elements.label import Label
from framework.ui.pages.base_page import BasePage
from pages.components.flash_message import FlashMessage


class SecureAreaPage(BasePage):
    """Page available only to a logged in user."""

    def __init__(self, page: Page):
        heading = Label(page, page.get_by_role("heading", name="Secure Area", level=2), "Secure area heading")
        super().__init__(page, heading, "Secure Area Page")
        self._logout_button = Button(page, page.get_by_role("link", name="Logout"), "Logout button")
        self.flash_message = FlashMessage(page)

    def is_logout_button_displayed(self) -> bool:
        """Return True when the Logout button is visible."""
        return self._logout_button.state.is_displayed()

    def click_logout_button(self) -> None:
        """Log out of the secure area."""
        self._logout_button.click()
