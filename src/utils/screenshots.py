import re
from datetime import datetime
from pathlib import Path


def _safe_name(value):
    return re.sub(r"[^a-zA-Z0-9_-]+", "_", value).strip("_").lower()


def take_screenshot(driver, screenshots_dir, scenario_name, step_name):
    Path(screenshots_dir).mkdir(parents=True, exist_ok=True)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"{timestamp}_{_safe_name(scenario_name)}_{_safe_name(step_name)}.png"
    path = Path(screenshots_dir) / filename
    driver.save_screenshot(str(path))
    return path
