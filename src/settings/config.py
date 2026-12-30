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

# Media
QUALITY_VIDEO_BADGES = (
    (4320, "8K"),
    (2160, "4K"),
    (1440, "2K"),
    (1080, "Full HD"),
    (720, "HD"),
)

FALLBACK_VIDEO_QUALITIES = [144, 240, 360, 480, 720, 1080, 1440, 2160, 4320]
DEFAULT_VIDEO_EXTENSIONS = ["avi", "flv", "mkv", "mov", "mp4", "webm"]
PINNED_VIDEO_EXTENSIONS = [("MP4", "mp4")]
FALLBACK_VIDEO_CODECS = ["av01", "vp9", "h265", "h264", "vp8", "h263", "theora"]

DEFAULT_AUDIO_BITRATES = [32, 40, 48, 56, 64, 80, 96, 112, 128, 160, 192, 224, 256, 320]
DEFAULT_AUDIO_EXTENSIONS = ["aac", "alac", "flac", "m4a", "mp3", "opus", "vorbis", "wav"]
PINNED_AUDIO_EXTENSIONS = [("Auto", "best"), ("MP3", "mp3")]
FALLBACK_AUDIO_CODECS = ["flac", "alac", "wav", "aiff", "opus", "vorbis", "aac", "mp4a", "mp3", "ac4", "eac3", "ac3", "dts"]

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
