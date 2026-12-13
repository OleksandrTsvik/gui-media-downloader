from utils import get_ffmpeg_location, get_src_path, getenv


# Paths
SRC_DIR = get_src_path()

RESOURCES_DIR = SRC_DIR / "ui" / "resources"
ICONS_DIR = RESOURCES_DIR / "icons"
STYLES_DIR = RESOURCES_DIR / "styles"

FFMPEG_LOCATION = get_ffmpeg_location()

# Environment
ENVIRONMENT = getenv("ENVIRONMENT", "production").lower()

IS_PRODUCTION = ENVIRONMENT == "production"
IS_DEVELOPMENT = ENVIRONMENT == "development"
