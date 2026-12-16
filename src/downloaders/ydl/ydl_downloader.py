import os
import threading

import yt_dlp
from PySide6.QtCore import QThread, Signal
from yt_dlp.utils import DownloadCancelled

from config import FFMPEG_LOCATION, IS_DEVELOPMENT, IS_PRODUCTION
from models import MediaOptions, MediaType


class YdlDownloader(QThread):
    progressChanged = Signal(object, object, object, object, object)
    statusChanged = Signal(str)
    downloadFinished = Signal(str)
    errorOccurred = Signal(str)
    cancelled = Signal()

    cancel_event = threading.Event()

    def __init__(self, options: MediaOptions):
        super().__init__()

        self.options = options

    def run(self) -> None:
        try:
            self._download()
        except DownloadCancelled:
            self.cancelled.emit()
        except Exception as e:
            if self.is_cancelled():
                self.cancelled.emit()
            else:
                self.errorOccurred.emit(str(e))

    def _download(self) -> None:
        ydl_opts = self._build_ydl_opts()

        self.statusChanged.emit("Downloading")

        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([self.options.original_url])

        if self.is_cancelled():
            self.cancelled.emit()
            return

        self.downloadFinished.emit(self.options.output_dir)

    def _build_ydl_opts(self) -> dict:
        os.makedirs(self.options.output_dir, exist_ok=True)

        ydl_opts = {
            "noplaylist": True,
            "progress_hooks": [self._progress_hook],
            "ffmpeg_location": FFMPEG_LOCATION,
            "quiet": IS_PRODUCTION,
            "no_warnings": IS_PRODUCTION,
            "verbose": IS_DEVELOPMENT,
        }

        match self.options.media_type:
            case MediaType.VIDEO:
                ydl_opts["outtmpl"] = self._create_ydl_outtmpl("%(title)s.%(ext)s")

                height_filter = f"[height<={self.options.video.quality}]" if self.options.video.quality else ""
                vcodec_filter = f"[vcodec^={self.options.video.codec}]" if self.options.video.codec else ""
                acodec_filter = f"[acodec^={self.options.audio.codec}]" if self.options.audio.codec else ""

                ydl_opts["format"] = (
                    f"bv{height_filter}{vcodec_filter}+(ba{acodec_filter}[format_note*=original]/ba{acodec_filter})"
                    f"/bv*{height_filter}{vcodec_filter}"
                    "/best"
                )

                ydl_opts["merge_output_format"] = self.options.video.extension
            case MediaType.AUDIO:
                ydl_opts["outtmpl"] = self._create_ydl_outtmpl("%(track,title)s - %(artist,uploader)s.%(ext)s")

                acodec_filter = f"[acodec^={self.options.audio.codec}]" if self.options.audio.codec else ""

                ydl_opts["format"] = f"ba{acodec_filter}/b"

                ydl_opts["writethumbnail"] = True

                ydl_opts["postprocessors"] = [
                    {
                        "key": "FFmpegExtractAudio",
                        "preferredcodec": self.options.audio.extension,
                        "preferredquality": str(self.options.audio.bitrate),
                    },
                    {
                        "key": "EmbedThumbnail",
                    },
                    {
                        "key": "FFmpegMetadata",
                        "add_metadata": True,
                    },
                ]

        return ydl_opts

    def _create_ydl_outtmpl(self, outtmpl: str) -> str:
        return os.path.join(self.options.output_dir, outtmpl)

    def _progress_hook(self, data: dict) -> None:
        if self.is_cancelled():
            raise DownloadCancelled("Download cancelled by user.")

        status = data.get("status")

        match status:
            case "downloading":
                total_bytes = data.get("total_bytes") or data.get("total_bytes_estimate") or 0
                downloaded_bytes = data.get("downloaded_bytes", 0)

                percent = downloaded_bytes / total_bytes * 100 if total_bytes else 0

                speed = data.get("speed")
                eta = data.get("eta")

                self.progressChanged.emit(total_bytes, downloaded_bytes, percent, speed, eta)
            case "finished":
                self.statusChanged.emit("Processing media")

    def cancel(self) -> None:
        self.cancel_event.set()

    def is_cancelled(self) -> bool:
        return self.cancel_event.is_set()
