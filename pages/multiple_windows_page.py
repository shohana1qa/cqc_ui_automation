"""Multiple Windows page (/windows)."""

from playwright.sync_api import Page

from framework.ui.elements.label import Label
from framework.ui.pages.base_page import BasePage


class MultipleWindowsPage(BasePage):
    """Page with a link that opens a new tab."""

    PATH = "/windows"

    def __init__(self, page: Page):
        heading = Label(page, page.get_by_role("heading", name="Opening a new window"), "Multiple Windows heading")
        super().__init__(page, heading, "Multiple Windows Page")
        self._heading = heading
        self._click_here_link = Label(page, page.get_by_role("link", name="Click Here"), "Click Here link")

    def click_here_link(self) -> None:
        """Click the link that opens a new tab."""
        self._click_here_link.click()

    def get_heading_text(self) -> str:
        """Return the page heading."""
        return self._heading.get_text()
