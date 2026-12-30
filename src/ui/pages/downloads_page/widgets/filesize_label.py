from PySide6.QtCore import Signal
from PySide6.QtWidgets import QLabel

from utils import humanize_bytes


class FilesizeLabel(QLabel):
    visibilityChanged = Signal(bool)

    def __init__(self, parent=None):
        super().__init__(parent)

        self._init_widget()

    def _init_widget(self) -> None:
        self.setObjectName("media-config__text")

    def set_value(self, filesize: int):
        filesize_text = humanize_bytes(filesize)

        visible = bool(filesize and filesize_text)

        self.visibilityChanged.emit(visible)

        if visible:
            self.setText(f"\u2248 {filesize_text}")
        else:
            self.clear()
