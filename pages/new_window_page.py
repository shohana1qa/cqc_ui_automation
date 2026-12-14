"""Page that is opened in a new tab from the Multiple Windows page (/windows/new)."""

from playwright.sync_api import Page

from framework.ui.elements.label import Label
from framework.ui.pages.base_page import BasePage


class NewWindowPage(BasePage):
    """Simple page with the heading "New Window"."""

    def __init__(self, page: Page):
        heading = Label(page, page.get_by_role("heading", name="New Window"), "New Window heading")
        super().__init__(page, heading, "New Window Page")
        self._heading = heading

    def get_heading_text(self) -> str:
        """Return the page heading."""
        return self._heading.get_text()
