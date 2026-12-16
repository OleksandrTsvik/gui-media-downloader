import sys
from pathlib import Path
from typing import Iterable

from PyInstaller.building.api import EXE, PYZ
from PyInstaller.building.build_main import Analysis
from PyInstaller.utils.hooks import collect_all


PROJECT_ROOT = globals().get("SPECPATH")
sys.path.insert(0, PROJECT_ROOT)


from src.utils import get_platform_info


PACKAGES = ("yt_dlp", "yt_dlp_ejs")

VENDOR_DIR = Path("vendor")

FFMPEG_EXECUTABLES = ("ffmpeg", "ffprobe")
FFMPEG_PLATFORMS_DIR = VENDOR_DIR / "ffmpeg"


def collect_packages(packages: Iterable[str]) -> tuple[list[tuple[str, str]], list[tuple[str, str]], list[str]]:
    datas, binaries, hiddenimports = [], [], []

    for package in packages:
        pkg_datas, pkg_binaries, pkg_hiddenimports = collect_all(package)

        datas += pkg_datas
        binaries += pkg_binaries
        hiddenimports += pkg_hiddenimports

    return datas, binaries, hiddenimports


def collect_ffmpeg() -> list[tuple[str, str]]:
    platform, extension = get_platform_info()

    ffmpeg_dir = FFMPEG_PLATFORMS_DIR / platform
    binaries = []

    for name in FFMPEG_EXECUTABLES:
        path = ffmpeg_dir / f"{name}{extension}"

        if not path.is_file():
            raise FileNotFoundError(f"FFmpeg file not found: {path}")

        binaries.append((str(path), "ffmpeg"))

    return binaries


datas, binaries, hiddenimports = collect_packages(PACKAGES)

datas.append(("src/ui/resources", "src/ui/resources"))

binaries += collect_ffmpeg()

a = Analysis(
    ["src/main.py"],
    pathex=[],
    binaries=binaries,
    datas=datas,
    hiddenimports=hiddenimports,
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    noarchive=False,
    optimize=0,
)
pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.datas,
    [],
    name="MediaDownloader",
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=False,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
    icon=["src/ui/resources/icons/app.ico"],
)
