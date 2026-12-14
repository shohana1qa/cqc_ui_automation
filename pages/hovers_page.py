"""Hovers page (/hovers)."""

from playwright.sync_api import Locator, Page

from framework.ui.elements.label import Label
from framework.ui.pages.base_page import BasePage


class HoversPage(BasePage):
    """Page with user avatars that show a caption on mouse hover."""

    PATH = "/hovers"

    def __init__(self, page: Page):
        heading = Label(page, page.get_by_role("heading", name="Hovers"), "Hovers heading")
        super().__init__(page, heading, "Hovers Page")
        self._figures = page.locator(".figure")

    def hover_over_avatar(self, number: int) -> None:
        """Move the mouse over the avatar with the given number (starting from 1)."""
        Label(self.page, self._get_figure(number).locator("img"), f"Avatar {number}").move_to()

    def is_caption_displayed(self, number: int) -> bool:
        """Return True when the caption of the avatar is visible."""
        return self._get_caption(number).state.is_displayed()

    def get_caption_name(self, number: int) -> str:
        """Wait for the caption of the avatar and return the user name line."""
        caption_name = Label(self.page, self._get_figure(number).locator(".figcaption h5"), f"Caption name {number}")
        caption_name.state.wait_for_displayed()
        return caption_name.get_text()

    def is_view_profile_link_displayed(self, number: int) -> bool:
        """Return True when the View profile link of the avatar is visible."""
        link = self._get_figure(number).get_by_role("link", name="View profile")
        return Label(self.page, link, f"View profile link {number}").state.is_displayed()

    def _get_figure(self, number: int) -> Locator:
        """Return the block of the avatar with the given number."""
        return self._figures.nth(number - 1)

    def _get_caption(self, number: int) -> Label:
        """Return the caption block of the avatar with the given number."""
        return Label(self.page, self._get_figure(number).locator(".figcaption"), f"Caption {number}")
