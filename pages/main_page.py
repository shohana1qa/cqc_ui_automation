"""Main page of the-internet application with the list of examples."""

from playwright.sync_api import Page

from framework.ui.elements.label import Label
from framework.ui.pages.base_page import BasePage


class MainPage(BasePage):
    """Start page that links to every example of the application."""

    PATH = "/"

    def __init__(self, page: Page):
        heading = Label(page, page.get_by_role("heading", level=1), "Main page heading")
        super().__init__(page, heading, "Main Page")
        self._heading = heading
        self._example_links = Label(page, page.locator("#content ul li a"), "Example links")

    def get_heading_text(self) -> str:
        """Return the text of the main heading."""
        return self._heading.get_text()

    def get_example_links_count(self) -> int:
        """Return how many example links are shown on the page."""
        return self._example_links.count()

    def click_example_link(self, link_text: str) -> None:
        """Open the example with the given link text."""
        link = Label(self.page, self.page.get_by_role("link", name=link_text, exact=True), f"Link '{link_text}'")
        link.click()
