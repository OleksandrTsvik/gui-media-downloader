import sys
from pathlib import Path

from utils import getenv


# Paths
if getattr(sys, "frozen", False):
    SRC_DIR = Path(sys._MEIPASS) / "src"
else:
    SRC_DIR = Path(__file__).resolve().parent

RESOURCES_DIR = SRC_DIR / "ui" / "resources"
ICONS_DIR = RESOURCES_DIR / "icons"
STYLES_DIR = RESOURCES_DIR / "styles"

# Environment
ENVIRONMENT = getenv("ENVIRONMENT", "production").lower()

IS_PRODUCTION = ENVIRONMENT == "production"
IS_DEVELOPMENT = ENVIRONMENT == "development"
