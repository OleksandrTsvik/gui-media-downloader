from PySide6.QtCore import Qt
from PySide6.QtWidgets import QCheckBox


class PlaylistCheckBox(QCheckBox):
    def __init__(self, checked: bool = True, parent=None):
        super().__init__(parent)

        self._init_widget(checked)
        self._init_events()

    def _init_widget(self, checked: bool) -> None:
        self.setCursor(Qt.CursorShape.PointingHandCursor)
        self.setChecked(checked)

        if parent := self.parent():
            parent.setProperty("selected", checked)

    def _init_events(self) -> None:
        self.toggled.connect(self._on_toggled)

    def _on_toggled(self, checked: bool) -> None:
        if not (parent := self.parentWidget()):
            return

        parent.setProperty("selected", checked)

        parent.style().unpolish(parent)
        parent.style().polish(parent)

        parent.update()
