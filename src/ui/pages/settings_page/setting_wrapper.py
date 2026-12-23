from PySide6.QtCore import Qt
from PySide6.QtWidgets import QCheckBox, QHBoxLayout, QLabel, QLayout, QWidget


class SettingWrapper[TCcomponent](QHBoxLayout):
    label: QLabel
    component: TCcomponent

    def __init__(self, component: TCcomponent, title: str, parent=None):
        super().__init__(parent)

        self.component = component

        self._init_layout()
        self._init_ui(title)

    def _init_layout(self) -> None:
        self.setContentsMargins(0, 0, 0, 0)
        self.setSpacing(5)

    def _init_ui(self, title: str) -> None:
        self.label = QLabel(title)
        self.label.setObjectName("setting-wrapper__title")

        self.addWidget(self.label, stretch=4)

        if isinstance(self.component, QCheckBox):
            self.addWidget(self.component, alignment=Qt.AlignmentFlag.AlignRight)
        elif isinstance(self.component, QWidget):
            self.addWidget(self.component, stretch=1)
        elif isinstance(self.component, QLayout):
            self.addLayout(self.component, stretch=1)

    def setEnabled(self, enabled: bool) -> None:
        super().setEnabled(enabled)

        self.label.setEnabled(enabled)

        if isinstance(self.component, QWidget):
            self.component.setEnabled(enabled)
