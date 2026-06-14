import os
from dataclasses import dataclass
from pathlib import Path

import yaml
from dotenv import load_dotenv


ROOT_DIR = Path(__file__).resolve().parents[2]
load_dotenv(ROOT_DIR / ".env")


@dataclass(frozen=True)
class Settings:
    root_dir: Path
    app_env: str
    base_url: str
    browser_name: str
    headless: bool
    window_size: str
    implicit_wait: int
    page_load_timeout: int
    default_timeout: int
    config_path: Path
    locators_path: Path
    test_data_path: Path
    reports_dir: Path
    screenshots_dir: Path
    html_report_path: Path
    download_dir: Path


def _read_yaml(path):
    with path.open(encoding="utf-8") as file:
        return yaml.safe_load(file)


def _env_bool(name, default):
    raw_value = os.getenv(name)
    if raw_value is None:
        return default
    return raw_value.strip().lower() in {"1", "true", "yes", "y"}


def _build_settings():
    config_path = ROOT_DIR / "config" / "config.yaml"
    config = _read_yaml(config_path)
    app_env = os.getenv("APP_ENV", "qa")
    env_config = config["environments"][app_env]
    browser_config = config["browser"]
    timeout_config = config["timeouts"]
    report_config = config["reports"]

    return Settings(
        root_dir=ROOT_DIR,
        app_env=app_env,
        base_url=os.getenv("BASE_URL", env_config["base_url"]),
        browser_name=os.getenv("BROWSER", browser_config["name"]),
        headless=_env_bool("HEADLESS", browser_config["headless"]),
        window_size=os.getenv("WINDOW_SIZE", browser_config["window_size"]),
        implicit_wait=int(os.getenv("IMPLICIT_WAIT", browser_config["implicit_wait"])),
        page_load_timeout=int(os.getenv("PAGE_LOAD_TIMEOUT", browser_config["page_load_timeout"])),
        default_timeout=int(os.getenv("DEFAULT_TIMEOUT", timeout_config["default"])),
        config_path=config_path,
        locators_path=ROOT_DIR / "config" / "locators.yaml",
        test_data_path=ROOT_DIR / "config" / "test_data.yaml",
        reports_dir=ROOT_DIR / report_config["output_dir"],
        screenshots_dir=ROOT_DIR / report_config["screenshots_dir"],
        html_report_path=ROOT_DIR / report_config["html_report"],
        download_dir=ROOT_DIR / browser_config["download_dir"],
    )


settings = _build_settings()
