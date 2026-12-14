"""Global settings of the test project."""

from pathlib import Path

BASE_URL = "https://the-internet.herokuapp.com"

PROJECT_ROOT_DIR = Path(__file__).parent.parent.resolve()
RESOURCES_DIR = PROJECT_ROOT_DIR / "tests" / "resources"
SCREENSHOTS_DIR = PROJECT_ROOT_DIR / "screenshots"
