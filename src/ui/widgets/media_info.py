from PySide6.QtCore import Qt
from PySide6.QtGui import QIcon
from PySide6.QtWidgets import QFrame, QHBoxLayout, QLabel, QVBoxLayout, QWidget

from ui.icons import QIcons
from utils import seconds_to_time

from .thumbnail import Thumbnail


class MediaInfo(QFrame):
    def __init__(self, parent=None):
        super().__init__(parent)

        self._init_widget()
        self._init_ui()

    def _init_widget(self) -> None:
        self.setObjectName("media-info")

    def _init_ui(self) -> None:
        self.hide()

        main_layout = QHBoxLayout(self)
        main_layout.setContentsMargins(14, 14, 14, 14)
        main_layout.setSpacing(20)

        self.thumbnail = self._create_thumbnail()
        self.duration_label = self._create_duration_label()
        info_layout = self._create_info_layout()

        main_layout.addWidget(self.thumbnail)
        main_layout.addLayout(info_layout, 1)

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
        self.channel_label = QLabel()
        self.channel_widget = self._create_metadata_widget(QIcons.USER, self.channel_label)

        # Views
        self.views_label = QLabel()
        self.views_widget = self._create_metadata_widget(QIcons.EYE, self.views_label)

        # Likes
        self.likes_label = QLabel()
        self.likes_widget = self._create_metadata_widget(QIcons.HEART, self.likes_label)

        # Layout
        metadata_layout.addWidget(self.channel_widget)
        metadata_layout.addWidget(self.views_widget)
        metadata_layout.addWidget(self.likes_widget)
        metadata_layout.addStretch()

        return metadata_layout

    def _create_metadata_widget(self, icon: QIcon, label: QLabel) -> QWidget:
        logo = QLabel()
        logo.setPixmap(icon.pixmap(16, 16))

        label.setObjectName("media-info__metadata")

        layout = QHBoxLayout()
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(5)
        layout.setAlignment(Qt.AlignmentFlag.AlignVCenter)

        layout.addWidget(logo)
        layout.addWidget(label)

        widget = QWidget()
        widget.setLayout(layout)

        return widget

    def set_info(self, info: dict) -> None:
        if not info:
            self.hide()
            return

        self.show()

        self.thumbnail.load(info.get("thumbnail"))
        self._set_duration(info.get("duration"))
        self._set_title(info.get("title") or info.get("fulltitle"))
        self._set_channel(info.get("channel") or info.get("uploader"))
        self._set_views(info.get("view_count"))
        self._set_likes(info.get("like_count"))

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

    def _set_likes(self, likes: int) -> None:
        if likes is None:
            self.likes_widget.hide()
        else:
            self.likes_widget.show()
            self.likes_label.setText(f"{likes:,}".replace(",", " "))

    def _update_duration_position(self) -> None:
        margin = 6

        self.duration_label.adjustSize()

        self.duration_label.move(
            self.thumbnail.width() - self.duration_label.width() - margin,
            self.thumbnail.height() - self.duration_label.height() - margin,
        )
