import logging
from pathlib import Path
import shutil

from src.core.config import settings
from src.core.driver_factory import DriverFactory
from src.core.logging_config import configure_logging
from src.core.locator_store import LocatorStore
from src.core.test_data import TestData
from src.utils.screenshots import take_screenshot


logger = logging.getLogger(__name__)


def before_all(context):
    log_file = configure_logging(settings.reports_dir)
    logger.info("Starting Behave test run")
    logger.info("Environment=%s base_url=%s browser=%s headless=%s", settings.app_env, settings.base_url, settings.browser_name, settings.headless)
    logger.info("Logs will be written to: %s", log_file)
    context.settings = settings
    context.locators = LocatorStore(settings.locators_path)
    context.test_data = TestData(settings.test_data_path)
    Path(settings.reports_dir).mkdir(parents=True, exist_ok=True)
    Path(settings.screenshots_dir).mkdir(parents=True, exist_ok=True)
    logger.info("Loaded locators from: %s", settings.locators_path)
    logger.info("Loaded test data from: %s", settings.test_data_path)


def before_scenario(context, scenario):
    logger.info("Starting scenario: %s | tags=%s", scenario.name, list(scenario.tags))
    context.driver = DriverFactory.create(settings)


def after_step(context, step):
    if step.status == "failed" and hasattr(context, "driver"):
        context.failed_step_screenshot = take_screenshot(
            context.driver,
            context.settings.screenshots_dir,
            context.scenario.name,
            step.name,
        )
        logger.error("Step failed: %s", step.name)
        logger.error("Failure screenshot: %s", context.failed_step_screenshot)


def after_scenario(context, scenario):
    if hasattr(context, "driver"):
        profile_dir = getattr(context.driver, "_automation_profile_dir", None)
        logger.info("Closing browser for scenario: %s | status=%s", scenario.name, scenario.status)
        context.driver.quit()
        if profile_dir:
            shutil.rmtree(profile_dir, ignore_errors=True)
            logger.info("Removed browser profile: %s", profile_dir)
