import shutil
import sys
from pathlib import Path

import browsers


BUNDLE_DIR = Path(sys._MEIPASS) if hasattr(sys, "_MEIPASS") else Path(__file__).resolve().parents[2]

SRC_DIR = BUNDLE_DIR / "src"
VENDOR_DIR = BUNDLE_DIR / "vendor"


def is_running_as_executable() -> bool:
    return bool(getattr(sys, "frozen", False))


def get_platform_info() -> tuple[str, str]:
    match sys.platform:
        case "win32":
            platform = "windows"
            extension = ".exe"
        case "darwin":
            platform = "macos"
            extension = ""
        case _:
            platform = "linux"
            extension = ""

    return platform, extension


def get_src_path() -> Path:
    return SRC_DIR


def get_node_location() -> str:
    return shutil.which("node") or "C:\\Program Files\\nodejs\\node.exe"


def get_ffmpeg_location() -> str | None:
    platform, extension = get_platform_info()

    if is_running_as_executable():
        ffmpeg_dir = BUNDLE_DIR / "ffmpeg"
    else:
        ffmpeg_dir = VENDOR_DIR / "ffmpeg" / platform

    ffmpeg = ffmpeg_dir / f"ffmpeg{extension}"

    if ffmpeg.is_file():
        return str(ffmpeg_dir)

    system_ffmpeg = shutil.which("ffmpeg")

    if system_ffmpeg:
        return str(Path(system_ffmpeg).parent)

    return None


def get_installed_browsers() -> list[str]:
    return [browser.get("browser_type") for browser in browsers.browsers()]
