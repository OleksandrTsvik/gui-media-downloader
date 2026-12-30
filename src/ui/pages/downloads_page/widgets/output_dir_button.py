from PySide6.QtCore import Signal
from PySide6.QtWidgets import QFileDialog, QPushButton

from ui import QIcons


class OutputDirButton(QPushButton):
    changed = Signal(str)

    def __init__(self, path: str, parent=None):
        super().__init__(parent)

        self._init_widget(path)
        self._init_events()

    def _init_widget(self, path: str) -> None:
        self.setObjectName("media-config__output-dir-button")
        self.setText(path)
        self.setIcon(QIcons.FOLDER)

    def _init_events(self) -> None:
        self.clicked.connect(self._on_clicked)

    def _on_clicked(self) -> None:
        path = QFileDialog.getExistingDirectory(
            self,
            "Select download folder",
            self.text(),
        )

        if path:
            self.setText(path)
            self.changed.emit(path)

    def value(self) -> str:
        return self.text().strip()
