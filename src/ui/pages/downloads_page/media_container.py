from PySide6.QtCore import Signal
from PySide6.QtWidgets import QVBoxLayout, QWidget

from models import MediaInfo
from providers import YdlExtractor
from ui.widgets import ToastNotification

from .playlist_media_widget import PlaylistMediaWidget
from .single_media_widget import SingleMediaWidget


class MediaContainer(QWidget):
    extractFinished = Signal()

    def __init__(self, parent=None):
        super().__init__(parent)

        self._init_ui()

    def _init_ui(self) -> None:
        self.main_layout = QVBoxLayout(self)
        self.main_layout.setContentsMargins(0, 0, 0, 0)
        self.main_layout.setSpacing(28)

    def try_extract_media(self, url: str) -> None:
        if self.contains(url):
            self.extractFinished.emit()
            return

        self.extractor = YdlExtractor(url)

        self.extractor.infoLoaded.connect(self.on_info_loaded)
        self.extractor.errorOccurred.connect(self.on_error_occurred)
        self.extractor.cancelled.connect(self.on_cancelled)
        self.extractor.finished.connect(self.on_finished)

        self.extractor.start()

    def contains(self, url: str) -> bool:
        for widget_type in (SingleMediaWidget, PlaylistMediaWidget):
            for media in self.findChildren(widget_type):
                if media.info.url == url:
                    return True

        return False

    def on_info_loaded(self, info: MediaInfo | None) -> None:
        if not info:
            return

        if info.is_playlist():
            widget = PlaylistMediaWidget(info, parent=self)
        else:
            widget = SingleMediaWidget(info, parent=self)

        self.main_layout.insertWidget(0, widget)

    def on_error_occurred(self, message) -> None:
        ToastNotification.error("Error", message)

    def on_cancelled(self) -> None:
        ToastNotification.warning("Cancelled", "The operation was cancelled")

    def on_finished(self) -> None:
        self.extractor = None
        self.extractFinished.emit()
