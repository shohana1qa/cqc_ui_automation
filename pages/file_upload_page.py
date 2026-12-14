"""File Uploader page (/upload)."""

from pathlib import Path

from playwright.sync_api import Page

from framework.ui.elements.button import Button
from framework.ui.elements.file_uploader import FileUploader
from framework.ui.elements.label import Label
from framework.ui.pages.base_page import BasePage


class FileUploadPage(BasePage):
    """Page with a file input and an Upload button."""

    PATH = "/upload"

    def __init__(self, page: Page):
        heading = Label(page, page.get_by_role("heading", name="File Uploader"), "File Uploader heading")
        super().__init__(page, heading, "File Upload Page")
        self._file_input = FileUploader(page, page.locator("#file-upload"), "File input")
        self._upload_button = Button(page, page.locator("#file-submit"), "Upload button")

    def upload_file(self, file_path: Path) -> None:
        """Select the file and submit the form."""
        self._file_input.upload_files(file_path)
        self._upload_button.click()
