from abc import abstractmethod

from PySide6.QtWidgets import QFrame, QHBoxLayout, QSizePolicy

from models import MediaEntry

from .media_thumbnail import MediaThumbnail
from .metadata_layout import MetadataLayout


class BaseMediaComponent[TEntry = MediaEntry](QFrame):
    def __init__(self, entry: TEntry, parent=None):
        super().__init__(parent)

        self._init_widget()
        self._init_ui()
        self._init_events()

        self.update_from(entry)

    def _init_widget(self) -> None:
        self.setObjectName("media-component")
        self.setSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Maximum)
        self.hide()

    def _init_ui(self) -> None:
        self._main_layout = QHBoxLayout(self)
        self._main_layout.setContentsMargins(14, 14, 14, 14)
        self._main_layout.setSpacing(20)

        self._media_thumbnail = MediaThumbnail()
        self._metadata_layout = MetadataLayout()

    def _init_events(self) -> None:
        pass

    def get_url(self) -> str:
        return self._url

    @abstractmethod
    def update_from(self, entry: TEntry) -> None:
        pass
