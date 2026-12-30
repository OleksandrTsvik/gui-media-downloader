from PySide6.QtCore import Qt
from PySide6.QtWidgets import QCheckBox, QHBoxLayout, QLabel, QLayout, QWidget


class SettingElement[TElement](QHBoxLayout):
    label: QLabel
    element: TElement

    def __init__(self, element: TElement, title: str, parent=None):
        super().__init__(parent)

        self.element = element

        self._init_layout()
        self._init_ui(title)

    def _init_layout(self) -> None:
        self.setContentsMargins(0, 0, 0, 0)
        self.setSpacing(5)

    def _init_ui(self, title: str) -> None:
        self.label = QLabel(title)
        self.label.setObjectName("setting-element__title")

        self.addWidget(self.label, stretch=4)

        if isinstance(self.element, QCheckBox):
            self.addWidget(self.element, alignment=Qt.AlignmentFlag.AlignRight)
        elif isinstance(self.element, QWidget):
            self.addWidget(self.element, stretch=1)
        elif isinstance(self.element, QLayout):
            self.addLayout(self.element, stretch=1)

    def setEnabled(self, enabled: bool) -> None:
        super().setEnabled(enabled)

        self.label.setEnabled(enabled)

        if isinstance(self.element, QWidget):
            self.element.setEnabled(enabled)
