import logging
from string import Formatter

from selenium.webdriver.common.by import By
import yaml

from src.core.exceptions import LocatorError


logger = logging.getLogger(__name__)


class LocatorStore:
    STRATEGIES = {
        "id": By.ID,
        "name": By.NAME,
        "css": By.CSS_SELECTOR,
        "xpath": By.XPATH,
        "link_text": By.LINK_TEXT,
        "partial_link_text": By.PARTIAL_LINK_TEXT,
        "tag": By.TAG_NAME,
        "class": By.CLASS_NAME,
    }

    def __init__(self, path):
        self.path = path
        with path.open(encoding="utf-8") as file:
            self._locators = yaml.safe_load(file) or {}

    def get(self, page_name, locator_name, **params):
        logger.info("Resolving locator: %s.%s params=%s", page_name, locator_name, params)
        if page_name not in self._locators:
            available_pages = ", ".join(sorted(self._locators.keys())) or "<none>"
            raise LocatorError(
                "Locator page section was not found.\n"
                f"  File: {self.path}\n"
                f"  Missing page section: {page_name}\n"
                f"  Available page sections: {available_pages}\n"
                "  Fix: Add this page section to config/locators.yaml or correct page_name in the page object."
            )

        page_locators = self._locators[page_name]
        if locator_name not in page_locators:
            available_locators = ", ".join(sorted(page_locators.keys())) or "<none>"
            raise LocatorError(
                "Locator key was not found.\n"
                f"  File: {self.path}\n"
                f"  Page section: {page_name}\n"
                f"  Missing locator key: {locator_name}\n"
                f"  Available locators here: {available_locators}\n"
                "  Fix: Add the locator to config/locators.yaml or correct the locator name used in the page object."
            )

        raw_locator = page_locators[locator_name]
        if not isinstance(raw_locator, str) or "=" not in raw_locator:
            raise LocatorError(
                "Locator value is malformed.\n"
                f"  File: {self.path}\n"
                f"  Locator: {page_name}.{locator_name}\n"
                f"  Current value: {raw_locator!r}\n"
                "  Expected format: strategy=value, for example xpath=//button[@id='login-button']"
            )

        strategy, value = raw_locator.split("=", 1)
        strategy = strategy.strip().lower()
        if strategy not in self.STRATEGIES:
            supported = ", ".join(sorted(self.STRATEGIES.keys()))
            raise LocatorError(
                "Unsupported locator strategy.\n"
                f"  File: {self.path}\n"
                f"  Locator: {page_name}.{locator_name}\n"
                f"  Strategy used: {strategy}\n"
                f"  Supported strategies: {supported}"
            )

        expected_params = {
            field_name
            for _, field_name, _, _ in Formatter().parse(value)
            if field_name
        }
        missing_params = sorted(expected_params - set(params.keys()))
        if missing_params:
            provided = ", ".join(sorted(params.keys())) or "<none>"
            expected = ", ".join(sorted(expected_params)) or "<none>"
            raise LocatorError(
                "Locator placeholder value was not provided.\n"
                f"  File: {self.path}\n"
                f"  Locator: {page_name}.{locator_name}\n"
                f"  Raw locator: {raw_locator}\n"
                f"  Missing placeholder(s): {', '.join(missing_params)}\n"
                f"  Expected placeholder(s): {expected}\n"
                f"  Provided parameter(s): {provided}\n"
                "  Fix: Make the placeholder name in locators.yaml match the keyword argument passed from the page object."
            )

        try:
            resolved_value = value.format(**params)
        except Exception as error:
            raise LocatorError(
                "Locator formatting failed.\n"
                f"  File: {self.path}\n"
                f"  Locator: {page_name}.{locator_name}\n"
                f"  Raw locator: {raw_locator}\n"
                f"  Provided parameters: {params}\n"
                f"  Original error: {error}"
            ) from error

        locator = self.STRATEGIES[strategy], resolved_value
        logger.info("Resolved locator: %s.%s -> %s", page_name, locator_name, locator)
        return locator
