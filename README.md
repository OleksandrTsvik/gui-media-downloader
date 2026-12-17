# gui-media-downloader

## 🚀 How-to run

1. Install Python `3.13` and Node.js `23 or later`.
2. Install required dependencies:

```bash
pip install -r requirements.txt

playwright install --with-deps chromium

winget install ffmpeg                     # PowerShell
winget install -e --id mikf.gallery-dl    # PowerShell
```

3. Run [main.py](src/main.py).

```bash
python src/main.py
```

## 💻 Requirements before pushing changes

1. Update `requirements.txt`:

```bash
pip install pipreqs
pipreqs --mapping-file package-mapping.txt --ignore .venv --force .
```

2. Manually review the generated `requirements.txt`:
   - Verify that all required packages are listed and package names are correct.
   - Add any missing dependencies that `pipreqs` cannot detect automatically, such as build tools (e.g. PyInstaller).
   - Check that the listed versions are compatible with the project.
   - Remove any unused dependencies.

## 📦 pyinstaller

```bash
pip install -U pyinstaller

pyinstaller --clean --noconfirm main.spec

pyinstaller \
    --clean \
    --noconsole \
    --onefile \
    --name "MediaDownloader" \
    --icon "src/ui/resources/icons/app.ico" \
    --add-data "src/ui/resources;src/ui/resources" \
    --collect-all yt_dlp \
    --collect-all yt_dlp_ejs \
    src/main.py
```

##

> [!WARNING]
>
> This project is in no way affiliated with, authorized, maintained, or endorsed by YouTube, Google, Meta (including Facebook and Instagram), TikTok, or any other third-party platforms or their affiliates and subsidiaries. It is an independent and unofficial project. Use it at your own risk.
>
> This project is intended for downloading content that you own, have permission to download, or that is otherwise legally available for download. Users are solely responsible for ensuring that their use of this software complies with the Terms of Service of the respective platforms, applicable copyright laws, and other relevant regulations.
>
> The developers do not encourage or condone copyright infringement, unauthorized distribution, or any misuse of this software.
>
> This project is licensed under the MIT License. Refer to the [LICENSE](LICENSE) file for more information.
