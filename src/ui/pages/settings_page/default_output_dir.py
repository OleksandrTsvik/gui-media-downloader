from PySide6.QtCore import Signal
from PySide6.QtWidgets import QFileDialog, QHBoxLayout, QLabel, QLineEdit, QVBoxLayout, QWidget

from ui import QIcons
from ui.widgets import Button


class DefaultOutputDir(QWidget):
    changed = Signal(str)

    def __init__(self, parent=None):
        super().__init__(parent)

        self._init_layout()
        self._init_ui()
        self._init_events()

    def _init_layout(self) -> None:
        self.setContentsMargins(0, 0, 0, 0)

        self._main_layout = QVBoxLayout()
        self._main_layout.setContentsMargins(0, 0, 0, 0)
        self._main_layout.setSpacing(5)

        self.setLayout(self._main_layout)

        self._content_layout = QHBoxLayout()
        self._content_layout.setContentsMargins(0, 0, 0, 0)
        self._content_layout.setSpacing(16)

    def _init_ui(self) -> None:
        title = QLabel("Default download folder")
        title.setObjectName("setting-wrapper__title")

        self._input = QLineEdit()
        self._input.setReadOnly(True)

        self._browse_button = Button("Browse")
        self._browse_button.setCssClass("button--solid")
        self._browse_button.setIcon(QIcons.FOLDER_OPEN)

        self._content_layout.addWidget(self._input, stretch=1)
        self._content_layout.addWidget(self._browse_button)

        self._main_layout.addWidget(title)
        self._main_layout.addLayout(self._content_layout)

    def _init_events(self) -> None:
        self._browse_button.clicked.connect(self._on_browse_button_clicked)

    def _on_browse_button_clicked(self) -> None:
        directory = QFileDialog.getExistingDirectory(
            self,
            "Select default download folder",
            self._input.text(),
        )

        if directory:
            self._input.setText(directory)
            self.changed.emit(directory)

    def set_directory(self, directory: str) -> None:
        self._input.setText(directory)
