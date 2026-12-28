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

## 🛠️ Development

For development setup, dependency management, and build instructions, see [setup.md](setup.md).

##

> [!WARNING]
>
> This is an independent, unofficial project and is not affiliated with, endorsed by, or sponsored by YouTube, Google, Meta, TikTok, or any other third-party platform.
>
> This software is intended for downloading content that you own, have permission to download, or are otherwise legally allowed to access. Users are responsible for complying with applicable laws, copyright regulations, and the Terms of Service of the platforms they use.
>
> The project does not encourage copyright infringement or unauthorized distribution of content.
>
> This project is licensed under the [MIT License](LICENSE).
