"""Steps for the Broken Images page."""

from behave import then, when

from configs.settings import SCREENSHOTS_DIR
from pages.broken_images_page import BrokenImagesPage

SCREENSHOT_EXTENSION = ".png"


@then("there are {expected_count:d} images on the page")
def step_check_images_count(context, expected_count):
    actual_count = context.page_factory.get_page(BrokenImagesPage).get_images_count()
    assert actual_count == expected_count, f"Expected {expected_count} images, but found {actual_count}"


@then("{expected_count:d} of them are broken")
def step_check_broken_images_count(context, expected_count):
    actual_count = context.page_factory.get_page(BrokenImagesPage).get_broken_images_count()
    assert actual_count == expected_count, f"Expected {expected_count} broken images, but found {actual_count}"


@when('I take a screenshot named "{file_name}"')
def step_take_screenshot(context, file_name):
    screenshot_path = SCREENSHOTS_DIR / f"{file_name}{SCREENSHOT_EXTENSION}"
    screenshot_path.unlink(missing_ok=True)
    context.browser.page.screenshot(path=screenshot_path, full_page=True)
    context.screenshot_path = screenshot_path


@then("the screenshot file is saved")
def step_check_screenshot_saved(context):
    assert context.screenshot_path.is_file(), f"Screenshot was not saved: {context.screenshot_path}"
