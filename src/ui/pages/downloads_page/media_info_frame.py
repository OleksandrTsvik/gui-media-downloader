from datetime import datetime

from PySide6.QtCore import Qt
from PySide6.QtGui import QIcon
from PySide6.QtWidgets import QFrame, QHBoxLayout, QLabel, QVBoxLayout, QWidget

from ui import QIcons
from ui.widgets import FlowLayout, Thumbnail
from utils import seconds_to_time


class MediaInfoFrame(QFrame):
    def __init__(self, parent=None):
        super().__init__(parent)

        self._init_widget()
        self._init_ui()

    def _init_widget(self) -> None:
        self.setObjectName("media-info")
        self.hide()

    def _init_ui(self) -> None:
        main_layout = QHBoxLayout(self)
        main_layout.setContentsMargins(14, 14, 14, 14)
        main_layout.setSpacing(20)

        self._thumbnail = self._create_thumbnail()
        self._duration_label = self._create_duration_label()
        info_layout = self._create_info_layout()

        main_layout.addWidget(self._thumbnail)
        main_layout.addLayout(info_layout, stretch=1)

    def _create_thumbnail(self) -> Thumbnail:
        thumbnail = Thumbnail(placeholder="No preview")
        thumbnail.setObjectName("media-info__thumbnail")
        thumbnail.setFixedSize(180, 102)

        return thumbnail

    def _create_duration_label(self) -> QLabel:
        duration_label = QLabel(self._thumbnail)
        duration_label.setObjectName("media-info__duration")
        duration_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        duration_label.hide()

        return duration_label

    def _create_info_layout(self) -> QVBoxLayout:
        info_layout = QVBoxLayout()
        info_layout.setSpacing(8)

        self._title_label = QLabel()
        self._title_label.setObjectName("media-info__title")
        self._title_label.setWordWrap(True)

        metadata_layout = self._create_metadata_layout()

        info_layout.addWidget(self._title_label)
        info_layout.addLayout(metadata_layout)
        info_layout.addStretch()

        return info_layout

    def _create_metadata_layout(self) -> FlowLayout:
        metadata_layout = FlowLayout()
        metadata_layout.setContentsMargins(0, 0, 0, 0)
        metadata_layout.setSpacing(16)

        self._channel_label = QLabel()
        self._channel_widget = self._create_metadata_widget(QIcons.USER, self._channel_label)

        self._views_label = QLabel()
        self._views_widget = self._create_metadata_widget(QIcons.EYE, self._views_label)

        self._likes_label = QLabel()
        self._likes_widget = self._create_metadata_widget(QIcons.HEART, self._likes_label)

        self._date_label = QLabel()
        self._date_widget = self._create_metadata_widget(QIcons.CALENDAR, self._date_label)

        metadata_layout.addWidget(self._channel_widget)
        metadata_layout.addWidget(self._views_widget)
        metadata_layout.addWidget(self._likes_widget)
        metadata_layout.addWidget(self._date_widget)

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

        self._thumbnail.load(info.get("thumbnail"))
        self._set_duration(info.get("duration"))
        self._set_title(info.get("title") or info.get("fulltitle"))
        self._set_channel(info.get("channel") or info.get("uploader"))
        self._set_views(info.get("view_count"))
        self._set_likes(info.get("like_count"))
        self._set_date(info.get("upload_date"))

        self.show()

    def _set_duration(self, seconds: int) -> None:
        duration = seconds_to_time(seconds)

        if duration:
            self._duration_label.setText(duration)
            self._update_duration_position()
            self._duration_label.show()
        else:
            self._duration_label.hide()

    def _set_title(self, title: str) -> None:
        self._title_label.setText(title or "Unknown title")

    def _set_channel(self, channel: str) -> None:
        if channel:
            self._channel_label.setText(channel)
            self._channel_widget.show()
        else:
            self._channel_widget.hide()

    def _set_views(self, views: int) -> None:
        if views:
            self._views_label.setText(f"{views:,}".replace(",", " "))
            self._views_widget.show()
        else:
            self._views_widget.hide()

    def _set_likes(self, likes: int) -> None:
        if likes:
            self._likes_label.setText(f"{likes:,}".replace(",", " "))
            self._likes_widget.show()
        else:
            self._likes_widget.hide()

    def _set_date(self, date: str) -> None:
        if date:
            self._date_label.setText(datetime.strptime(date, "%Y%m%d").strftime("%d.%m.%Y"))
            self._date_widget.show()
        else:
            self._date_widget.hide()

    def _update_duration_position(self) -> None:
        margin = 6

        self._duration_label.adjustSize()

        self._duration_label.move(
            self._thumbnail.width() - self._duration_label.width() - margin,
            self._thumbnail.height() - self._duration_label.height() - margin,
        )
