"""Nested Frames page (/nested_frames)."""

from playwright.sync_api import Page

from framework.ui.elements.label import Label
from framework.ui.pages.base_page import BasePage

TOP_FRAME = 'frame[name="frame-top"]'
MIDDLE_FRAME = 'frame[name="frame-middle"]'
BOTTOM_FRAME = 'frame[name="frame-bottom"]'


class NestedFramesPage(BasePage):
    """Page built from frames: the middle frame is inside the top frame, the bottom frame is separate."""

    PATH = "/nested_frames"

    def __init__(self, page: Page):
        top_frame = Label(page, page.locator(TOP_FRAME), "Top frame")
        super().__init__(page, top_frame, "Nested Frames Page")
        middle_frame_body = page.frame_locator(TOP_FRAME).frame_locator(MIDDLE_FRAME).locator("body")
        bottom_frame_body = page.frame_locator(BOTTOM_FRAME).locator("body")
        self._middle_frame_text = Label(page, middle_frame_body, "Middle frame text")
        self._bottom_frame_text = Label(page, bottom_frame_body, "Bottom frame text")

    def get_middle_frame_text(self) -> str:
        """Return the text of the middle frame."""
        return self._middle_frame_text.get_text().strip()

    def get_bottom_frame_text(self) -> str:
        """Return the text of the bottom frame."""
        return self._bottom_frame_text.get_text().strip()
