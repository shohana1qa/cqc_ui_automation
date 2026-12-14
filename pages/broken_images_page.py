"""Broken Images page (/broken_images)."""

from playwright.sync_api import Page

from framework.ui.elements.label import Label
from framework.ui.pages.base_page import BasePage

IS_BROKEN_IMAGE_SCRIPT = "image => image.complete && image.naturalWidth === 0"


class BrokenImagesPage(BasePage):
    """Page with images where some of them can not be loaded."""

    PATH = "/broken_images"

    def __init__(self, page: Page):
        heading = Label(page, page.get_by_role("heading", name="Broken Images"), "Broken Images heading")
        super().__init__(page, heading, "Broken Images Page")
        self._images = page.locator("#content img")

    def get_images_count(self) -> int:
        """Return how many images are on the page."""
        return self._images.count()

    def get_broken_images_count(self) -> int:
        """Return how many images failed to load (a loaded image with zero natural width is broken)."""
        return sum(image.evaluate(IS_BROKEN_IMAGE_SCRIPT) for image in self._images.all())
