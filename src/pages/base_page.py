from selenium.webdriver.support import expected_conditions as ec
from selenium.webdriver.support.ui import WebDriverWait
from selenium.common import ElementNotVisibleException, ElementNotInteractableException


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
        return WebDriverWait(self.driver, self.settings.default_timeout).until(
            ec.visibility_of_element_located(self.locator(name, **params))
        )

    def wait_for_clickable(self, name, **params):
        return WebDriverWait(self.driver, self.settings.default_timeout).until(
            ec.element_to_be_clickable(self.locator(name, **params))
        )

    def click(self, name, **params):
        self.wait_for_clickable(name, **params).click()

    def type_text(self, name, text, **params):
        element = self.wait_for_visible(name, **params)
        element.clear()
        element.send_keys(text)

    def get_text(self, name, **params):
        return self.wait_for_visible(name, **params).text

    def is_visible(self, name, **params):
        try:
            self.wait_for_visible(name, **params)
            return True
        except ElementNotVisibleException:
            return False

    def is_clickable(self, name, **params):
        try:
            self.wait_for_clickable(name, **params)
            return True
        except ElementNotInteractableException:
            return False
