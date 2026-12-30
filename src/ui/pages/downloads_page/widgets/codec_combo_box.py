from PySide6.QtCore import Signal
from PySide6.QtWidgets import QComboBox


class CodecComboBox(QComboBox):
    visibilityChanged = Signal(bool)

    def __init__(self, parent=None):
        super().__init__(parent)

    def value(self) -> str | None:
        if self.currentIndex() == 0:
            return None

        return self.currentData()

    def update_options(self, codecs: set[str]) -> None:
        self.clear()

        self.visibilityChanged.emit(bool(codecs))

        self.addItem("Auto", None)

        for codec in sorted(codecs):
            self.addItem(codec.upper(), codec)
