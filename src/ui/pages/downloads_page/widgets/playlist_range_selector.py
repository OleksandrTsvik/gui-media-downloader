from PySide6.QtCore import Signal
from PySide6.QtWidgets import QHBoxLayout, QLabel, QSpinBox, QWidget

from ui import QIcons
from ui.widgets import Button


class PlaylistRangeSelector(QWidget):
    changed = Signal(bool, int, int)

    def __init__(self, parent=None):
        super().__init__(parent)

        self._init_widget()
        self._init_ui()
        self._init_events()

    def _init_widget(self) -> None:
        self._main_layout = QHBoxLayout()
        self._main_layout.setContentsMargins(0, 0, 0, 0)
        self._main_layout.setSpacing(5)

        self.setLayout(self._main_layout)

    def _init_ui(self, checked: bool = True) -> None:
        self._start = self._create_spinbox()
        self._stop = self._create_spinbox()

        self._button = Button()
        self._button.setObjectName("playlist_range__button")
        self._button.setCheckable(True)
        self._button.setChecked(checked)
        self._button.setCssClass("button--outlined", "button--icon")
        self._button.setIcon(self._get_button_icon_by_checked(checked))

        self._main_layout.addWidget(self._start)
        self._main_layout.addWidget(QLabel("-"))
        self._main_layout.addWidget(self._stop)
        self._main_layout.addWidget(self._button)

    def _create_spinbox(self) -> QSpinBox:
        spinbox = QSpinBox()
        spinbox.setObjectName("playlist_range__spinbox")
        spinbox.lineEdit().setTextMargins(5, 0, 0, 0)

        return spinbox

    def _init_events(self) -> None:
        self._button.toggled.connect(self._on_toggled)

    def _on_toggled(self, checked: bool) -> None:
        self._button.setIcon(self._get_button_icon_by_checked(checked))

        start = self._start.value()
        stop = self._stop.value()

        self.changed.emit(checked, min(start, stop), max(start, stop))

    def _get_button_icon_by_checked(self, checked: bool) -> None:
        return QIcons.MINUS if checked else QIcons.PLUS

    def set_range(self, max: int) -> None:
        self._start.setRange(1, max)
        self._stop.setRange(1, max)

        self._stop.setValue(max)
