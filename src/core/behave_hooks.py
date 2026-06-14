from pathlib import Path
import shutil

from src.core.config import settings
from src.core.driver_factory import DriverFactory
from src.core.locator_store import LocatorStore
from src.core.test_data import TestData
from src.utils.screenshots import take_screenshot


def before_all(context):
    context.settings = settings
    context.locators = LocatorStore(settings.locators_path)
    context.test_data = TestData(settings.test_data_path)
    Path(settings.reports_dir).mkdir(parents=True, exist_ok=True)
    Path(settings.screenshots_dir).mkdir(parents=True, exist_ok=True)


def before_scenario(context, scenario):
    context.driver = DriverFactory.create(settings)


def after_step(context, step):
    if step.status == "failed" and hasattr(context, "driver"):
        context.failed_step_screenshot = take_screenshot(
            context.driver,
            context.settings.screenshots_dir,
            context.scenario.name,
            step.name,
        )


def after_scenario(context, scenario):
    if hasattr(context, "driver"):
        profile_dir = getattr(context.driver, "_automation_profile_dir", None)
        context.driver.quit()
        if profile_dir:
            shutil.rmtree(profile_dir, ignore_errors=True)
