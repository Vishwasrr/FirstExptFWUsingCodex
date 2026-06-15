import logging

from selenium.common import ElementNotInteractableException, ElementNotVisibleException, TimeoutException
from selenium.webdriver.support import expected_conditions as ec
from selenium.webdriver.support.ui import WebDriverWait

from src.core.exceptions import PageActionError


logger = logging.getLogger(__name__)


class BasePage:
    page_name = None

    def __init__(self, context):
        self.context = context
        self.driver = context.driver
        self.settings = context.settings
        self.locators = context.locators

    def locator(self, name, **params):
        return self.locators.get(self.page_name, name, **params)

    def wait_for_visible(self, name, **params):
        locator = self.locator(name, **params)
        logger.info("Waiting for visible element: page=%s locator=%s params=%s", self.page_name, name, params)
        try:
            return WebDriverWait(self.driver, self.settings.default_timeout).until(
                ec.visibility_of_element_located(locator)
            )
        except TimeoutException as error:
            raise PageActionError(
                "Element was not visible before timeout.\n"
                f"  Page object: {self.__class__.__name__}\n"
                f"  Locator key: {self.page_name}.{name}\n"
                f"  Resolved locator: {locator}\n"
                f"  Parameters: {params}\n"
                f"  Timeout seconds: {self.settings.default_timeout}\n"
                "  Start debugging: Check config/locators.yaml for this locator, then confirm the page/state is correct."
            ) from error

    def wait_for_clickable(self, name, **params):
        locator = self.locator(name, **params)
        logger.info("Waiting for clickable element: page=%s locator=%s params=%s", self.page_name, name, params)
        try:
            return WebDriverWait(self.driver, self.settings.default_timeout).until(
                ec.element_to_be_clickable(locator)
            )
        except TimeoutException as error:
            raise PageActionError(
                "Element was not clickable before timeout.\n"
                f"  Page object: {self.__class__.__name__}\n"
                f"  Locator key: {self.page_name}.{name}\n"
                f"  Resolved locator: {locator}\n"
                f"  Parameters: {params}\n"
                f"  Timeout seconds: {self.settings.default_timeout}\n"
                "  Start debugging: Check that the element exists, is visible, is enabled, and is not covered by another element."
            ) from error

    def click(self, name, **params):
        logger.info("Clicking element: page=%s locator=%s params=%s", self.page_name, name, params)
        self.wait_for_clickable(name, **params).click()

    def type_text(self, name, text, **params):
        logger.info("Typing text: page=%s locator=%s params=%s", self.page_name, name, params)
        element = self.wait_for_visible(name, **params)
        element.clear()
        element.send_keys(text)

    def get_text(self, name, **params):
        logger.info("Reading text: page=%s locator=%s params=%s", self.page_name, name, params)
        return self.wait_for_visible(name, **params).text

    def is_visible(self, name, **params):
        try:
            self.wait_for_visible(name, **params)
            return True
        except (ElementNotVisibleException, PageActionError) as error:
            logger.warning(
                "Element is not visible: page=%s locator=%s params=%s reason=%s",
                self.page_name,
                name,
                params,
                error,
            )
            return False

    def is_clickable(self, name, **params):
        try:
            self.wait_for_clickable(name, **params)
            return True
        except (ElementNotInteractableException, PageActionError) as error:
            logger.warning(
                "Element is not clickable: page=%s locator=%s params=%s reason=%s",
                self.page_name,
                name,
                params,
                error,
            )
            return False
