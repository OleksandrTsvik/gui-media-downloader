from PySide6.QtCore import Qt, Signal
from PySide6.QtGui import QIcon, QMouseEvent
from PySide6.QtWidgets import QCheckBox, QFrame, QHBoxLayout, QLabel, QSizePolicy, QVBoxLayout, QWidget

from models import MediaEntry
from ui import QIcons
from ui.widgets import FlowLayout, Thumbnail
from utils import seconds_to_time


class MediaEntryFrame(QFrame):
    entry: MediaEntry

    checkboxToggled = Signal(bool)

    def __init__(
        self,
        entry: MediaEntry,
        playlist_position: int | None = None,
        parent=None,
    ):
        super().__init__(parent)

        self.entry = entry

        self._init_widget()
        self._init_ui()
        self._init_events()

        self.set_info(entry, playlist_position)

    def _init_widget(self) -> None:
        self.setObjectName("media-entry")
        self.setSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Maximum)

        if self.is_playlist():
            self.setCursor(Qt.CursorShape.PointingHandCursor)

        self.hide()

    def _init_ui(self) -> None:
        main_layout = QHBoxLayout(self)
        main_layout.setContentsMargins(14, 14, 14, 14)
        main_layout.setSpacing(20)

        is_playlist = self.is_playlist()

        self._checkbox = self._create_checkbox(is_playlist, is_playlist)
        self._thumbnail = self._create_thumbnail()
        self._duration_label = self._create_duration_label()
        info_layout = self._create_info_layout()

        main_layout.addWidget(self._checkbox)
        main_layout.addWidget(self._thumbnail)
        main_layout.addLayout(info_layout, stretch=1)

    def _create_checkbox(self, visible: bool, checked: bool) -> QCheckBox:
        checkbox = QCheckBox(self)
        checkbox.setVisible(visible)
        checkbox.setCursor(Qt.CursorShape.PointingHandCursor)
        checkbox.setChecked(checked)

        self.setProperty("selected", checked)

        return checkbox

    def _create_thumbnail(self) -> Thumbnail:
        thumbnail = Thumbnail(placeholder="No preview")
        thumbnail.setObjectName("media-entry__thumbnail")
        thumbnail.setFixedSize(180, 102)

        return thumbnail

    def _create_duration_label(self) -> QLabel:
        duration_label = QLabel(self._thumbnail)
        duration_label.setObjectName("media-entry__duration")
        duration_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        duration_label.hide()

        return duration_label

    def _create_info_layout(self) -> QVBoxLayout:
        info_layout = QVBoxLayout()
        info_layout.setSpacing(8)

        self._title_label = QLabel()
        self._title_label.setObjectName("media-entry__title")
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

        self._playlist_position_label = QLabel()
        self._playlist_position_widget = self._create_metadata_widget(QIcons.HASH, self._playlist_position_label)

        metadata_layout.addWidget(self._channel_widget)
        metadata_layout.addWidget(self._views_widget)
        metadata_layout.addWidget(self._likes_widget)
        metadata_layout.addWidget(self._date_widget)
        metadata_layout.addWidget(self._playlist_position_widget)

        return metadata_layout

    def _create_metadata_widget(self, icon: QIcon, label: QLabel) -> QWidget:
        logo = QLabel()
        logo.setPixmap(icon.pixmap(16, 16))

        label.setObjectName("media-entry__metadata")

        layout = QHBoxLayout()
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(5)
        layout.setAlignment(Qt.AlignmentFlag.AlignVCenter)

        layout.addWidget(logo)
        layout.addWidget(label)

        widget = QWidget()
        widget.setLayout(layout)

        return widget

    def _init_events(self) -> None:
        self._checkbox.toggled.connect(self._toggle_checkbox)

    def _toggle_checkbox(self, checked: bool) -> None:
        self._checkbox.setChecked(checked)
        self.setProperty("selected", checked)

        self.style().unpolish(self)
        self.style().polish(self)

        self.update()
        self.checkboxToggled.emit(checked)

    def get_url(self) -> str:
        return self.entry.url

    def is_selected(self) -> bool:
        return self._checkbox.isChecked()

    def is_playlist(self) -> bool:
        return self.entry and self.entry.is_playlist()

    def set_info(self, entry: MediaEntry, playlist_position: int | None = None) -> None:
        if not entry:
            self.hide()
            return

        self.entry = entry

        self._thumbnail.load(entry.thumbnail)
        self._set_duration(entry.duration)
        self._set_title(entry.title)
        self._set_channel(entry.channel)
        self._set_views(entry.view_count)
        self._set_likes(entry.like_count)
        self._set_date(entry.upload_date)
        self._set_playlist_position(playlist_position)

        self.show()

    def set_selected(self, selected: bool) -> None:
        self._checkbox.setChecked(selected)

    def _set_duration(self, duration: int | None) -> None:
        if duration_text := seconds_to_time(duration):
            self._duration_label.setText(duration_text)
            self._update_duration_position()
            self._duration_label.show()
        else:
            self._duration_label.hide()

    def _set_title(self, title: str | None) -> None:
        self._title_label.setText(title or "Unknown title")

    def _set_channel(self, channel: str | None) -> None:
        if channel:
            self._channel_label.setText(channel)
            self._channel_widget.show()
        else:
            self._channel_widget.hide()

    def _set_views(self, views: int | None) -> None:
        if views:
            self._views_label.setText(f"{views:,}".replace(",", " "))
            self._views_widget.show()
        else:
            self._views_widget.hide()

    def _set_likes(self, likes: int | None) -> None:
        if likes:
            self._likes_label.setText(f"{likes:,}".replace(",", " "))
            self._likes_widget.show()
        else:
            self._likes_widget.hide()

    def _set_date(self, date: str | None) -> None:
        if date:
            self._date_label.setText(date)
            self._date_widget.show()
        else:
            self._date_widget.hide()

    def _set_playlist_position(self, position: int | None) -> None:
        if position:
            self._playlist_position_label.setText(str(position))
            self._playlist_position_widget.show()
        else:
            self._playlist_position_widget.hide()

    def _update_duration_position(self) -> None:
        margin = 6

        self._duration_label.adjustSize()

        self._duration_label.move(
            self._thumbnail.width() - self._duration_label.width() - margin,
            self._thumbnail.height() - self._duration_label.height() - margin,
        )

    def mousePressEvent(self, event: QMouseEvent):
        if self.is_playlist() and event.button() == Qt.MouseButton.LeftButton:
            self._toggle_checkbox(not self.is_selected())

        return super().mousePressEvent(event)
