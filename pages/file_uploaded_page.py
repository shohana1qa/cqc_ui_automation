"""Page that is shown after a file is uploaded (/upload, after submit)."""

from playwright.sync_api import Page

from framework.ui.elements.label import Label
from framework.ui.pages.base_page import BasePage


class FileUploadedPage(BasePage):
    """Result page with the name of the uploaded file."""

    def __init__(self, page: Page):
        heading = Label(page, page.get_by_role("heading", name="File Uploaded!"), "File Uploaded heading")
        super().__init__(page, heading, "File Uploaded Page")
        self._heading = heading
        self._uploaded_file_name = Label(page, page.locator("#uploaded-files"), "Uploaded file name")

    def get_heading_text(self) -> str:
        """Return the page heading."""
        return self._heading.get_text()

    def get_uploaded_file_name(self) -> str:
        """Return the name of the uploaded file."""
        return self._uploaded_file_name.get_text().strip()
