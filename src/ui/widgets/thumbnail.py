from PySide6.QtCore import Qt, QUrl
from PySide6.QtGui import QPixmap
from PySide6.QtNetwork import QNetworkAccessManager, QNetworkReply, QNetworkRequest
from PySide6.QtWidgets import QLabel

from .spinner import Spinner


class Thumbnail(QLabel):
    def __init__(self, placeholder: str = "No preview", parent=None):
        super().__init__(parent)

        self._placeholder = placeholder

        self._init_state()
        self._init_ui()

    def _init_state(self) -> None:
        self._request_id = 0
        self._loading = False
        self._reply = None

        self._spinner = Spinner(self, size=32, thickness=2.0, interval=20, step=15)
        self._network_manager = QNetworkAccessManager(self)

    def _init_ui(self) -> None:
        self.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.show_placeholder()

    def load(self, url: str):
        if not url:
            self.show_placeholder()
            return

        self._request_id += 1

        if self._reply is not None:
            self._reply.abort()
            self._reply.deleteLater()
            self._reply = None

        self.set_loading(True)

        request_id = self._request_id
        request = QNetworkRequest(QUrl(url))
        reply = self._network_manager.get(request)
        self._reply = reply

        reply.finished.connect(lambda r=reply, rid=request_id: self._on_loaded(r, rid))

    def set_loading(self, loading: bool) -> None:
        if self._loading == loading:
            return

        self._loading = loading

        if loading:
            self.setPixmap(QPixmap())
            self._spinner.start()
        else:
            self._spinner.stop()

    def _on_loaded(self, reply: QNetworkReply, request_id: int):
        data = reply.readAll()
        error = reply.error()

        reply.deleteLater()

        if request_id != self._request_id:
            return

        self._reply = None
        self.set_loading(False)

        if error != QNetworkReply.NetworkError.NoError:
            self.show_placeholder()
            return

        pixmap = QPixmap()

        if not pixmap.loadFromData(data):
            self.show_placeholder()
            return

        self._show_thumbnail(pixmap)

    def show_placeholder(self):
        self.setPixmap(QPixmap())
        self.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.setText(self._placeholder)

    def _show_thumbnail(self, pixmap: QPixmap):
        if pixmap is None or pixmap.isNull():
            return

        scaled = pixmap.scaled(
            self.size(),
            Qt.AspectRatioMode.KeepAspectRatioByExpanding,
            Qt.TransformationMode.SmoothTransformation,
        )

        x = (scaled.width() - self.width()) // 2
        y = (scaled.height() - self.height()) // 2

        cropped = scaled.copy(x, y, self.width(), self.height())
        self.setPixmap(cropped)
