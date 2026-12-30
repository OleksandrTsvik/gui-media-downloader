from models import MediaEntry
from ui import QIcons

from ..widgets.base_media_component import BaseMediaComponent
from ..widgets.metadata_element import MetadataElement


class SingleMediaComponent(BaseMediaComponent[MediaEntry]):
    def __init__(self, entry: MediaEntry, parent=None):
        super().__init__(entry, parent)

    def _init_ui(self) -> None:
        super()._init_ui()

        self._chanel = MetadataElement(QIcons.USER)
        self._views = MetadataElement(QIcons.EYE)
        self._likes = MetadataElement(QIcons.HEART)
        self._upload_date = MetadataElement(QIcons.CALENDAR)

        self._metadata_layout.add(self._chanel)
        self._metadata_layout.add(self._views)
        self._metadata_layout.add(self._likes)
        self._metadata_layout.add(self._upload_date)

        self._main_layout.addWidget(self._media_thumbnail)
        self._main_layout.addLayout(self._metadata_layout, stretch=1)

    def update_from(self, entry: MediaEntry) -> None:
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

        self.show()
