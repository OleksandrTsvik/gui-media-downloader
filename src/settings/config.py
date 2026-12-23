from utils import get_ffmpeg_location, get_node_location, get_src_path, getenv


# Paths
SRC_DIR = get_src_path()

RESOURCES_DIR = SRC_DIR / "ui" / "resources"
ICONS_DIR = RESOURCES_DIR / "icons"
STYLES_DIR = RESOURCES_DIR / "styles"

NODE_LOCATION = get_node_location()
FFMPEG_LOCATION = get_ffmpeg_location()

# Environment
ENVIRONMENT = getenv("ENVIRONMENT", "production").lower()

IS_PRODUCTION = ENVIRONMENT == "production"
IS_DEVELOPMENT = ENVIRONMENT == "development"

# yt_dlp
YDL_DEFAULT_OPTS = {
    "extract_flat": "in_playlist",
    "js_runtimes": {
        "deno": {"path": None},
        "node": {"path": NODE_LOCATION},
    },
    "ffmpeg_location": FFMPEG_LOCATION,
    "noplaylist": True,
    "ignoreerrors": True,
    "quiet": IS_PRODUCTION,
    "noprogress": IS_PRODUCTION,
    "verbose": IS_DEVELOPMENT,
}
