# -*- mode: python ; coding: utf-8 -*-
import sys
from pathlib import Path

from PyInstaller.utils.hooks import collect_all


datas = [("src/ui/resources", "src/ui/resources")]
binaries = []
hiddenimports = []
tmp_ret = collect_all('yt_dlp')
datas += tmp_ret[0]; binaries += tmp_ret[1]; hiddenimports += tmp_ret[2]
tmp_ret = collect_all('yt_dlp_ejs')
datas += tmp_ret[0]; binaries += tmp_ret[1]; hiddenimports += tmp_ret[2]

if sys.platform == "win32":
    ffmpeg_platform = "windows"
    ffmpeg_extension = ".exe"
elif sys.platform == "darwin":
    ffmpeg_platform = "macos"
    ffmpeg_extension = ""
else:
    ffmpeg_platform = "linux"
    ffmpeg_extension = ""

ffmpeg_dir = Path("vendor/ffmpeg") / ffmpeg_platform

for executable in ("ffmpeg", "ffprobe"):
    executable_path = ffmpeg_dir / f"{executable}{ffmpeg_extension}"

    if not executable_path.exists():
        raise FileNotFoundError(f"FFmpeg executable not found: {executable_path}")

    binaries.append((str(executable_path), "ffmpeg"))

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
