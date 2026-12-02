from PySide6.QtCore import Qt
from PySide6.QtWidgets import QFrame, QHBoxLayout, QLabel, QVBoxLayout, QWidget

from ui.icons import QIcons
from utils import seconds_to_time

from .thumbnail import Thumbnail


class MediaInfo(QFrame):
    def __init__(self, parent=None):
        super().__init__(parent)

        self.setObjectName("media-info")

        self._init_ui()

    def _init_ui(self) -> None:
        main_layout = QHBoxLayout(self)
        main_layout.setContentsMargins(14, 14, 14, 14)
        main_layout.setSpacing(20)

        self.thumbnail = self._create_thumbnail()
        self.duration_label = self._create_duration_label()
        info_layout = self._create_info_layout()

        main_layout.addWidget(self.thumbnail)
        main_layout.addLayout(info_layout, 1)

        self.hide()

    def _create_thumbnail(self) -> Thumbnail:
        thumbnail = Thumbnail(placeholder="No preview")
        thumbnail.setObjectName("media-info__thumbnail")
        thumbnail.setFixedSize(180, 102)

        return thumbnail

    def _create_duration_label(self) -> QLabel:
        duration_label = QLabel(self.thumbnail)
        duration_label.setObjectName("media-info__duration")
        duration_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        duration_label.hide()

        return duration_label

    def _create_info_layout(self) -> QVBoxLayout:
        info_layout = QVBoxLayout()
        info_layout.setSpacing(8)

        self.title_label = QLabel()
        self.title_label.setObjectName("media-info__title")
        self.title_label.setWordWrap(True)

        metadata_layout = self._create_metadata_layout()

        info_layout.addWidget(self.title_label)
        info_layout.addLayout(metadata_layout)
        info_layout.addStretch()

        return info_layout

    def _create_metadata_layout(self) -> QHBoxLayout:
        metadata_layout = QHBoxLayout()
        metadata_layout.setContentsMargins(0, 0, 0, 0)
        metadata_layout.setSpacing(16)
        metadata_layout.setAlignment(Qt.AlignmentFlag.AlignVCenter)

        # Channel
        channel_icon = QLabel()
        channel_icon.setPixmap(QIcons.USER.pixmap(16, 16))

        self.channel_label = QLabel()
        self.channel_label.setObjectName("media-info__metadata")

        channel_layout = QHBoxLayout()
        channel_layout.setContentsMargins(0, 0, 0, 0)
        channel_layout.setSpacing(5)
        channel_layout.setAlignment(Qt.AlignmentFlag.AlignVCenter)

        channel_layout.addWidget(channel_icon)
        channel_layout.addWidget(self.channel_label)

        self.channel_widget = QWidget()
        self.channel_widget.setLayout(channel_layout)

        # Views
        views_icon = QLabel()
        views_icon.setPixmap(QIcons.EYE.pixmap(16, 16))

        self.views_label = QLabel()
        self.views_label.setObjectName("media-info__metadata")

        views_layout = QHBoxLayout()
        views_layout.setContentsMargins(0, 0, 0, 0)
        views_layout.setSpacing(5)
        views_layout.setAlignment(Qt.AlignmentFlag.AlignVCenter)

        views_layout.addWidget(views_icon)
        views_layout.addWidget(self.views_label)

        self.views_widget = QWidget()
        self.views_widget.setLayout(views_layout)

        # Layout
        metadata_layout.addWidget(self.channel_widget)
        metadata_layout.addWidget(self.views_widget)
        metadata_layout.addStretch()

        return metadata_layout

    def set_video_info(self, info: dict) -> None:
        if not info:
            self.hide()
            return

        self.show()

        self.thumbnail.load(info.get("thumbnail"))
        self._set_duration(info.get("duration"))
        self._set_title(info.get("title"))
        self._set_channel(info.get("channel") or info.get("uploader"))
        self._set_views(info.get("view_count"))

    def _set_duration(self, seconds: int) -> None:
        duration = seconds_to_time(seconds)

        if duration:
            self.duration_label.show()
            self.duration_label.setText(duration)
            self._update_duration_position()
        else:
            self.duration_label.hide()

    def _set_title(self, title: str) -> None:
        self.title_label.setText(title or "Unknown title")

    def _set_channel(self, channel: str) -> None:
        if channel:
            self.channel_widget.show()
            self.channel_label.setText(channel)
        else:
            self.channel_widget.hide()

    def _set_views(self, views: int) -> None:
        if views is None:
            self.views_widget.hide()
        else:
            self.views_widget.show()
            self.views_label.setText(f"{views:,}".replace(",", " "))

    def _update_duration_position(self) -> None:
        margin = 6

        self.duration_label.adjustSize()

        self.duration_label.move(
            self.thumbnail.width() - self.duration_label.width() - margin,
            self.thumbnail.height() - self.duration_label.height() - margin,
        )
