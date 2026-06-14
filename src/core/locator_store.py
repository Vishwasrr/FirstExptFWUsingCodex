from selenium.webdriver.common.by import By
import yaml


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
        with path.open(encoding="utf-8") as file:
            self._locators = yaml.safe_load(file)

    def get(self, page_name, locator_name, **params):
        raw_locator = self._locators[page_name][locator_name]
        strategy, value = raw_locator.split("=", 1)
        strategy = strategy.strip().lower()
        if strategy not in self.STRATEGIES:
            raise ValueError(f"Unsupported locator strategy: {strategy}")
        return self.STRATEGIES[strategy], value.format(**params)
