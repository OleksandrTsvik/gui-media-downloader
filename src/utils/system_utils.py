import shutil
import sys
from pathlib import Path


def is_running_as_executable() -> bool:
    return bool(getattr(sys, "frozen", False))


def get_src_path() -> Path:
    if is_running_as_executable():
        return Path(sys._MEIPASS) / "src"

    return Path(__file__).resolve().parents[1]


def get_ffmpeg_location() -> str | None:
    extension = ".exe" if sys.platform == "win32" else ""

    if is_running_as_executable():
        ffmpeg_location = Path(sys._MEIPASS) / "ffmpeg"
    else:
        platform = "windows" if sys.platform == "win32" else "macos" if sys.platform == "darwin" else "linux"
        ffmpeg_location = Path(__file__).resolve().parents[2] / "vendor" / "ffmpeg" / platform

    ffmpeg = ffmpeg_location / f"ffmpeg{extension}"

    if ffmpeg.is_file():
        return str(ffmpeg_location)

    system_ffmpeg = shutil.which("ffmpeg")

    if system_ffmpeg:
        return str(Path(system_ffmpeg).parent)

    return None
