from PySide6.QtWidgets import QLabel, QVBoxLayout

from ui.widgets import FlowLayout

from .metadata_element import MetadataElement


class MetadataLayout(QVBoxLayout):
    def __init__(self, parent=None):
        super().__init__(parent)

        self._init_widget()
        self._init_ui()

    def _init_widget(self) -> None:
        self.setContentsMargins(0, 0, 0, 0)
        self.setSpacing(8)

    def _init_ui(self) -> None:
        self._title = QLabel()
        self._title.setObjectName("metadata_layout__title")
        self._title.setWordWrap(True)

        self._flow_layout = FlowLayout()
        self._flow_layout.setContentsMargins(0, 0, 0, 0)
        self._flow_layout.setSpacing(16)

        self.addWidget(self._title)
        self.addLayout(self._flow_layout)
        self.addStretch()

    def set_title(self, title: str) -> None:
        self._title.setText(title)

    def add(self, element: MetadataElement) -> None:
        self._flow_layout.addWidget(element)
