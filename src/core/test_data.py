import yaml


class TestData:
    def __init__(self, path):
        with path.open(encoding="utf-8") as file:
            self._data = yaml.safe_load(file)

    def get(self, *keys):
        value = self._data
        for key in keys:
            value = value[key]
        return value
