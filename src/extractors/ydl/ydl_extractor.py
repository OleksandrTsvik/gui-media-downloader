import threading

import yt_dlp
from PySide6.QtCore import QThread, Signal
from yt_dlp.utils import DownloadCancelled

from config import IS_DEVELOPMENT, IS_PRODUCTION


class YdlExtractor(QThread):
    infoLoaded = Signal(dict)
    errorOccurred = Signal(str)
    cancelled = Signal()

    cancel_event = threading.Event()

    def __init__(self, url: str):
        super().__init__()

        self.url = url

    def run(self) -> None:
        try:
            self._extract()
        except DownloadCancelled:
            self.cancelled.emit()
        except Exception as e:
            if self.is_cancelled():
                self.cancelled.emit()
            else:
                self.errorOccurred.emit(str(e))

    def _extract(self) -> None:
        options = {
            "quiet": IS_PRODUCTION,
            "no_warnings": IS_PRODUCTION,
            "verbose": IS_DEVELOPMENT,
        }

        with yt_dlp.YoutubeDL(options) as ydl:
            info = ydl.extract_info(self.url, download=False)

        if self.is_cancelled():
            self.cancelled.emit()
            return

        self.infoLoaded.emit(info)

    def cancel(self) -> None:
        self.cancel_event.set()

    def is_cancelled(self) -> bool:
        return self.cancel_event.is_set()
