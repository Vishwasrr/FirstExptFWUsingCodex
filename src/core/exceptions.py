class FrameworkError(Exception):
    """Base exception for readable automation framework failures."""


class TestDataError(FrameworkError):
    """Raised when test data is missing or malformed."""


class LocatorError(FrameworkError):
    """Raised when locator configuration is missing or malformed."""


class PageActionError(FrameworkError):
    """Raised when a page action cannot be completed."""
