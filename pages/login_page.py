"""Form Authentication page (/login)."""

from playwright.sync_api import Page

from framework.ui.elements.button import Button
from framework.ui.elements.input import Input
from framework.ui.elements.label import Label
from framework.ui.pages.base_page import BasePage
from pages.components.flash_message import FlashMessage


class LoginPage(BasePage):
    """Page with the username and password form."""

    def __init__(self, page: Page):
        heading = Label(page, page.get_by_role("heading", name="Login Page"), "Login page heading")
        super().__init__(page, heading, "Login Page")
        self._username_input = Input(page, page.get_by_label("Username"), "Username input")
        self._password_input = Input(page, page.get_by_label("Password"), "Password input")
        self._login_button = Button(page, page.get_by_role("button", name="Login"), "Login button")
        self.flash_message = FlashMessage(page)

    def login(self, username: str, password: str) -> None:
        """Clear both fields, enter the credentials and submit the form."""
        self._username_input.type_text_with_clear(username)
        self._password_input.type_secret_with_clear(password)
        self._login_button.click()
