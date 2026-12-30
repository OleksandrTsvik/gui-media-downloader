from PySide6.QtCore import Qt
from PySide6.QtGui import QIcon
from PySide6.QtWidgets import QHBoxLayout, QLabel, QWidget


class MetadataElement(QWidget):
    _icon: QLabel
    _value: QLabel

    def __init__(self, icon: QIcon, value: str | None = None, parent=None):
        super().__init__(parent)

        self._init_widget()
        self._init_ui(icon, value)

    def _init_widget(self) -> None:
        self._main_layout = QHBoxLayout()
        self._main_layout.setContentsMargins(0, 0, 0, 0)
        self._main_layout.setSpacing(5)
        self._main_layout.setAlignment(Qt.AlignmentFlag.AlignVCenter)

        self.setLayout(self._main_layout)

    def _init_ui(self, icon: QIcon, value: str | None = None) -> None:
        self._icon = QLabel()
        self._icon.setPixmap(icon.pixmap(16, 16))

        self._value = QLabel(value)
        self._value.setObjectName("metadata_layout__element")

        self._main_layout.addWidget(self._icon)
        self._main_layout.addWidget(self._value)

    def set_value(self, value: str | float | None) -> None:
        if value:
            self._value.setText(str(value))
            self.show()
        else:
            self.hide()
