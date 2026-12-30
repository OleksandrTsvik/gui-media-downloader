from abc import abstractmethod

from PySide6.QtCore import Qt, Signal
from PySide6.QtWidgets import QComboBox, QFrame, QPushButton, QVBoxLayout

from models import MediaInfo, MediaOptions
from settings import settings
from ui.widgets import FlowLayout

from .config_element import ConfigElement
from .output_dir_button import OutputDirButton


class BaseMediaConfig(QFrame):
    changed = Signal(object)

    def __init__(self, info: MediaInfo, parent=None):
        super().__init__(parent)

        self._init_widget()
        self._init_ui()
        self._init_events()
        self._init_cursor_pointers()

        self.update_from(info)

    def _init_widget(self) -> None:
        self.setObjectName("media-config")
        self.hide()

    def _init_ui(self) -> None:
        self._main_layout = QVBoxLayout(self)
        self._main_layout.setContentsMargins(8, 8, 8, 8)
        self._main_layout.setSpacing(8)

        config_frame = QFrame()

        self._config_layout = FlowLayout(config_frame)
        self._config_layout.setSpacing(8)

        self._main_layout.addWidget(config_frame)

        self._output_dir = ConfigElement(OutputDirButton(settings.default_output_dir), "Save to")

    def _init_events(self) -> None:
        pass

    def _init_cursor_pointers(self) -> None:
        for widget_type in (QPushButton, QComboBox):
            for widget in self.findChildren(widget_type):
                widget.setCursor(Qt.CursorShape.PointingHandCursor)

    @abstractmethod
    def value(self) -> MediaOptions:
        pass

    @abstractmethod
    def update_from(self, info: MediaInfo) -> None:
        pass

    def _emit_changed(self) -> None:
        self.changed.emit(self.value())

    def get_output_dir(self) -> str:
        return self._output_dir.element.value()

    def add(self, config: ConfigElement) -> None:
        self._config_layout.addWidget(config)
