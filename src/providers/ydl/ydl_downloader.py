import os
import threading

import yt_dlp
from PySide6.QtCore import QThread, Signal
from yt_dlp.utils import DownloadCancelled

from models import DownloadProgress, MediaOptions
from utils import deep_get

from .ydl_opts_builder import YdlOptsBuilder


class YdlDownloader(QThread):
    progressChanged = Signal(object)
    statusChanged = Signal(str)
    downloadFinished = Signal(str)
    errorOccurred = Signal(str)
    cancelled = Signal()

    def __init__(self, options: MediaOptions, url_list: list[str]):
        super().__init__()

        self.options = options
        self.url_list = url_list

        self.cancel_event = threading.Event()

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
            ydl.download(self.url_list)

        if self.is_cancelled():
            self.cancelled.emit()
            return

        self.downloadFinished.emit(self.options.output_dir)

    def _build_ydl_opts(self) -> dict:
        os.makedirs(self.options.output_dir, exist_ok=True)

        ydl_opts = YdlOptsBuilder.build_from_options(self.options)

        ydl_opts["progress_hooks"] = [self._progress_hook]

        return ydl_opts

    def _progress_hook(self, data: dict) -> None:
        if self.is_cancelled():
            raise DownloadCancelled("Download cancelled by user.")

        status = data.get("status")

        match status:
            case "downloading":
                total_bytes = data.get("total_bytes") or data.get("total_bytes_estimate") or 0
                downloaded_bytes = data.get("downloaded_bytes") or 0
                speed = data.get("speed")
                eta = data.get("eta")

                original_url = deep_get(data, ["info_dict", "original_url"])

                total_entries = len(self.url_list)
                current_entry = self._get_current_entry(original_url)

                self.progressChanged.emit(
                    DownloadProgress(
                        total_bytes,
                        downloaded_bytes,
                        speed,
                        eta,
                        total_entries,
                        current_entry,
                    )
                )
            case "finished":
                self.statusChanged.emit("Processing media")

    def _get_current_entry(self, original_url: str | None) -> int | None:
        if not original_url:
            return None

        return next((index + 1 for index, url in enumerate(self.url_list) if url == original_url), None)

    def cancel(self) -> None:
        self.cancel_event.set()

    def is_cancelled(self) -> bool:
        return self.cancel_event.is_set()
