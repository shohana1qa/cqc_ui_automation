"""Drag and Drop page (/drag_and_drop)."""

from playwright.sync_api import Page

from framework.ui.elements.label import Label
from framework.ui.pages.base_page import BasePage


class DragAndDropPage(BasePage):
    """Page with two blocks, A and B, that can swap places."""

    PATH = "/drag_and_drop"

    def __init__(self, page: Page):
        heading = Label(page, page.get_by_role("heading", name="Drag and Drop"), "Drag and Drop heading")
        super().__init__(page, heading, "Drag and Drop Page")
        self._blocks = page.locator("#columns .column")

    def drag_block_onto_block(self, source_text: str, target_text: str) -> None:
        """Drag the block with the source text and drop it onto the block with the target text."""
        source_block = Label(self.page, self._blocks.filter(has_text=source_text), f"Block {source_text}")
        target_block = Label(self.page, self._blocks.filter(has_text=target_text), f"Block {target_text}")
        source_block.drag_and_drop_to_element(target_block)

    def get_block_text(self, position: int) -> str:
        """Return the header text of the block at the given position (starting from 1)."""
        return Label(self.page, self._blocks.nth(position - 1).locator("header"), f"Block {position}").get_text()
