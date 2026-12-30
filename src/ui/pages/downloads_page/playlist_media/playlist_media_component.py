from PySide6.QtCore import Qt, Signal
from PySide6.QtGui import QMouseEvent

from models import PlaylistMediaEntry
from ui import QIcons

from ..widgets.base_media_component import BaseMediaComponent
from ..widgets.metadata_element import MetadataElement
from ..widgets.playlist_check_box import PlaylistCheckBox


class PlaylistMediaComponent(BaseMediaComponent[PlaylistMediaEntry]):
    checkboxToggled = Signal(bool)

    def __init__(self, entry: PlaylistMediaEntry, parent=None):
        super().__init__(entry, parent)

    def _init_widget(self) -> None:
        super()._init_widget()

        self.setCursor(Qt.CursorShape.PointingHandCursor)

    def _init_ui(self) -> None:
        super()._init_ui()

        self._checkbox = PlaylistCheckBox(parent=self)

        self._chanel = MetadataElement(QIcons.USER)
        self._views = MetadataElement(QIcons.EYE)
        self._likes = MetadataElement(QIcons.HEART)
        self._upload_date = MetadataElement(QIcons.CALENDAR)
        self._index = MetadataElement(QIcons.HASH)

        self._metadata_layout.add(self._chanel)
        self._metadata_layout.add(self._views)
        self._metadata_layout.add(self._likes)
        self._metadata_layout.add(self._upload_date)
        self._metadata_layout.add(self._index)

        self._main_layout.addWidget(self._checkbox)
        self._main_layout.addWidget(self._media_thumbnail)
        self._main_layout.addLayout(self._metadata_layout, stretch=1)

    def _init_events(self) -> None:
        super()._init_events()

        self._checkbox.toggled.connect(self.checkboxToggled.emit)

    def mousePressEvent(self, event: QMouseEvent) -> None:
        super().mousePressEvent(event)

        if event.button() == Qt.MouseButton.LeftButton:
            self._checkbox.toggle()

    def is_selected(self) -> bool:
        return self._checkbox.isChecked()

    def set_selected(self, selected: bool) -> None:
        self._checkbox.setChecked(selected)

    def update_from(self, entry: PlaylistMediaEntry) -> None:
        if not entry:
            self.hide()
            return

        self._url = entry.url

        self._media_thumbnail.load(entry.thumbnail)
        self._media_thumbnail.set_duration(entry.duration)
        self._metadata_layout.set_title(entry.title or "Unknown title")
        self._chanel.set_value(entry.channel)
        self._views.set_value(entry.view_count)
        self._likes.set_value(entry.like_count)
        self._upload_date.set_value(entry.upload_date)
        self._index.set_value(entry.index + 1)

        self.show()
