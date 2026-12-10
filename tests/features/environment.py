"""Behave hooks: start the browser before each scenario and close it after."""

import logging
from enum import Enum

import allure
from allure_commons.types import AttachmentType
from behave.model_core import Status
from playwright.sync_api import Playwright, sync_playwright

from framework.logger import logger
from framework.ui.browser.browser import Browser
from framework.ui.browser.window import DEFAULT_VIEWPORT_SIZE
from framework.ui.constants.timeouts import Timeouts

MAXIMIZE_ARGUMENT = "--start-maximized"


class BrowserType(Enum):
    """Browsers supported by the project."""
    CHROMIUM = "chromium"
    FIREFOX = "firefox"
    WEBKIT = "webkit"


class PageFactory:
    """Creates page objects once per browser tab and reuses them inside a scenario."""

    def __init__(self, browser: Browser):
        self._browser = browser
        self._pages = {}

    def get_page(self, page_class):
        """Return the page object of the given class for the currently active tab."""
        key = (page_class.__name__, id(self._browser.page))
        if key not in self._pages:
            self._pages[key] = page_class(self._browser.page)
        return self._pages[key]


def _start_browser(playwright: Playwright, browser_type: BrowserType, headless: bool) -> Browser:
    """Launch the browser with a maximized window and return the framework Browser wrapper."""
    browser_launcher = getattr(playwright, browser_type.value)
    if browser_type is BrowserType.CHROMIUM and not headless:
        browser_instance = browser_launcher.launch(headless=headless, args=[MAXIMIZE_ARGUMENT])
        browser_context = browser_instance.new_context(no_viewport=True)
    else:
        browser_instance = browser_launcher.launch(headless=headless)
        browser_context = browser_instance.new_context(viewport=DEFAULT_VIEWPORT_SIZE)
    browser_context.set_default_timeout(Timeouts.EXPLICIT_WAIT)
    browser_context.set_default_navigation_timeout(Timeouts.WAIT_PAGE_LOAD)
    return Browser(browser_context.new_page())


def before_all(context):
    """Read run options, configure logging and start Playwright once for the whole run."""
    userdata = context.config.userdata
    context.browser_type = BrowserType(userdata.get("browser", BrowserType.CHROMIUM.value))
    context.headless = userdata.getbool("headless", False)

    logger.setup_logger()
    logging.info("Test logging successfully configured for test execution.")

    context.playwright = sync_playwright().start()


def before_scenario(context, scenario):
    """Open a fresh browser for every scenario so scenarios do not affect each other."""
    context.browser = _start_browser(context.playwright, context.browser_type, context.headless)
    context.page_factory = PageFactory(context.browser)


def after_step(context, step):
    """Attach a screenshot to the Allure report when a step fails."""
    if step.status == Status.failed:
        allure.attach(
            context.browser.page.screenshot(),
            name="Screenshot",
            attachment_type=AttachmentType.PNG,
        )


def after_scenario(context, scenario):
    """Close the browser of the finished scenario."""
    context.browser.page.context.browser.close()


def after_all(context):
    """Stop Playwright after all features are finished."""
    context.playwright.stop()
