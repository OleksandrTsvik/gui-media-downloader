import threading

import yt_dlp
from PySide6.QtCore import QThread, Signal
from yt_dlp.utils import DownloadCancelled

from config import YDL_DEFAULT_OPTS

from .ydl_media_info_parser import YdlMediaInfoParser


class YdlExtractor(QThread):
    infoLoaded = Signal(object)
    errorOccurred = Signal(str)
    cancelled = Signal()

    def __init__(self, url: str):
        super().__init__()

        self.url = url

        self.cancel_event = threading.Event()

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
        ydl_opts = {
            **YDL_DEFAULT_OPTS,
            "extract_flat": "in_playlist",
        }

        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(self.url, download=False)

        if self.is_cancelled():
            self.cancelled.emit()
            return

        media_info = YdlMediaInfoParser.parse(info)

        self.infoLoaded.emit(media_info)

    def cancel(self) -> None:
        self.cancel_event.set()

    def is_cancelled(self) -> bool:
        return self.cancel_event.is_set()
