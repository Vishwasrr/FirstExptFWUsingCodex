import logging
from pathlib import Path
import tempfile

from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.edge.options import Options as EdgeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions


logger = logging.getLogger(__name__)


class DriverFactory:
    @staticmethod
    def create(settings):
        browser_name = settings.browser_name.lower()
        Path(settings.download_dir).mkdir(parents=True, exist_ok=True)
        logger.info("Creating browser driver: browser=%s headless=%s", browser_name, settings.headless)

        if browser_name == "chrome":
            options = DriverFactory._chrome_options(settings)
            driver = webdriver.Chrome(options=options)
            driver._automation_profile_dir = getattr(options, "_automation_profile_dir", None)
        elif browser_name == "firefox":
            driver = webdriver.Firefox(options=DriverFactory._firefox_options(settings))
        elif browser_name == "edge":
            driver = webdriver.Edge(options=DriverFactory._edge_options(settings))
        else:
            raise ValueError(f"Unsupported browser: {settings.browser_name}")

        driver.implicitly_wait(settings.implicit_wait)
        driver.set_page_load_timeout(settings.page_load_timeout)
        DriverFactory._size_browser(driver, settings.window_size)
        logger.info("Browser driver ready: browser=%s window_size=%s", browser_name, settings.window_size)
        return driver

    @staticmethod
    def _chrome_options(settings):
        options = ChromeOptions()
        options.add_argument("--disable-dev-shm-usage")
        options.add_argument("--disable-gpu")
        options.add_argument("--no-sandbox")
        options.add_argument("--remote-debugging-pipe")
        browser_profile_root = Path(settings.reports_dir) / "browser-profiles"
        browser_profile_root.mkdir(parents=True, exist_ok=True)
        profile_dir = tempfile.mkdtemp(prefix="chrome-", dir=browser_profile_root)
        options.add_argument(f"--user-data-dir={profile_dir}")
        options._automation_profile_dir = profile_dir
        logger.info("Chrome profile directory: %s", profile_dir)
        options.add_experimental_option(
            "prefs",
            {
                "download.default_directory": str(settings.download_dir),
                "download.prompt_for_download": False,
            },
        )
        if settings.headless:
            options.add_argument("--headless=new")
        return options

    @staticmethod
    def _firefox_options(settings):
        options = FirefoxOptions()
        if settings.headless:
            options.add_argument("-headless")
        return options

    @staticmethod
    def _edge_options(settings):
        options = EdgeOptions()
        if settings.headless:
            options.add_argument("--headless=new")
        return options

    @staticmethod
    def _size_browser(driver, window_size):
        width, height = [int(value.strip()) for value in window_size.split(",")]
        driver.set_window_size(width, height)
