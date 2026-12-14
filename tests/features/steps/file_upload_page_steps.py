"""Steps for the File Uploader page and its result page."""

from behave import then, when

from configs.settings import RESOURCES_DIR
from pages.file_upload_page import FileUploadPage
from pages.file_uploaded_page import FileUploadedPage


@when('I upload the file "{file_name}"')
def step_upload_file(context, file_name):
    file_path = RESOURCES_DIR / file_name
    assert file_path.is_file(), f"File for upload not found: {file_path}"
    context.page_factory.get_page(FileUploadPage).upload_file(file_path)


@then('the heading "{expected_text}" is displayed')
def step_check_uploaded_heading(context, expected_text):
    uploaded_page = context.page_factory.get_page(FileUploadedPage)
    uploaded_page.wait_for_page_to_load()
    actual_text = uploaded_page.get_heading_text()
    assert actual_text == expected_text, f"Expected heading '{expected_text}', but got '{actual_text}'"


@then('the uploaded file name is "{expected_name}"')
def step_check_uploaded_file_name(context, expected_name):
    actual_name = context.page_factory.get_page(FileUploadedPage).get_uploaded_file_name()
    assert actual_name == expected_name, f"Expected file name '{expected_name}', but got '{actual_name}'"
