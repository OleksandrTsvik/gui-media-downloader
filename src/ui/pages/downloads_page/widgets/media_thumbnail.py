from PySide6.QtCore import Qt
from PySide6.QtWidgets import QLabel

from ui.widgets import Thumbnail
from utils import seconds_to_time


class MediaThumbnail(Thumbnail):
    DURATION_MARGIN = 6

    def __init__(self, placeholder="No preview", parent=None):
        super().__init__(placeholder, parent)

        self._init_widget()
        self._init_ui()

    def _init_widget(self) -> None:
        self.setObjectName("media-component__thumbnail")
        self.setFixedSize(180, 102)

    def _init_ui(self) -> None:
        self._duration = QLabel(self)
        self._duration.setObjectName("media-component__duration")
        self._duration.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self._duration.hide()

    def set_duration(self, duration: int | None) -> None:
        if duration_text := seconds_to_time(duration):
            self._duration.setText(duration_text)
            self._update_duration_position()
            self._duration.show()
        else:
            self._duration.hide()

    def _update_duration_position(self) -> None:
        self._duration.adjustSize()

        self._duration.move(
            self.width() - self._duration.width() - self.DURATION_MARGIN,
            self.height() - self._duration.height() - self.DURATION_MARGIN,
        )
