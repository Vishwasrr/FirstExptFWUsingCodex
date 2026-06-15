import logging

import yaml

from src.core.exceptions import TestDataError


logger = logging.getLogger(__name__)


class TestData:
    def __init__(self, path):
        self.path = path
        with path.open(encoding="utf-8") as file:
            self._data = yaml.safe_load(file) or {}

    def get(self, *keys):
        logger.info("Reading test data: path=%s", ".".join(keys))
        value = self._data
        traversed_keys = []
        for key in keys:
            traversed_keys.append(key)
            if not isinstance(value, dict):
                parent_path = ".".join(traversed_keys[:-1])
                raise TestDataError(
                    "Test data lookup failed.\n"
                    f"  File: {self.path}\n"
                    f"  Requested path: {'.'.join(keys)}\n"
                    f"  Problem: '{parent_path}' is not a dictionary, so '{key}' cannot be read.\n"
                    "  Fix: Check config/test_data.yaml structure."
                )
            if key not in value:
                parent_path = ".".join(traversed_keys[:-1]) or "<root>"
                available = ", ".join(sorted(value.keys())) or "<none>"
                raise TestDataError(
                    "Test data key was not found.\n"
                    f"  File: {self.path}\n"
                    f"  Requested path: {'.'.join(keys)}\n"
                    f"  Missing key: {key}\n"
                    f"  Parent path: {parent_path}\n"
                    f"  Available keys here: {available}\n"
                    "  Fix: Add the missing key to config/test_data.yaml or correct the key used in the feature file."
                )
            value = value[key]
        return value
