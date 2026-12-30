from PySide6.QtCore import SignalInstance
from PySide6.QtWidgets import QLabel, QVBoxLayout, QWidget


class ConfigElement[TElement = QWidget](QWidget):
    label: QLabel
    element: TElement

    def __init__(self, element: TElement, title: str, parent=None):
        super().__init__(parent)

        self.element = element

        self._init_widget()
        self._init_ui(title)
        self._init_events()

    def _init_widget(self) -> None:
        self._main_layout = QVBoxLayout()
        self._main_layout.setContentsMargins(0, 0, 0, 0)
        self._main_layout.setSpacing(2)

        self.setLayout(self._main_layout)

    def _init_ui(self, title: str) -> None:
        self.label = QLabel(title)
        self.label.setObjectName("config-wrapper__title")

        self._main_layout.addWidget(self.label)
        self._main_layout.addWidget(self.element)

    def _init_events(self) -> None:
        element_visibility_changed = getattr(self.element, "visibilityChanged", None)

        if isinstance(element_visibility_changed, SignalInstance):
            element_visibility_changed.connect(self._on_element_visibility_changed)

    def _on_element_visibility_changed(self, visible: bool) -> None:
        self.setVisible(visible)

    def set_title(self, title: str) -> None:
        self.label.setText(title)
