from models import MediaInfo

from ..widgets.base_media_view import BaseMediaView
from .single_media_component import SingleMediaComponent
from .single_media_config import SingleMediaConfig


class SingleMediaView(BaseMediaView):
    def __init__(self, info: MediaInfo, parent=None):
        super().__init__(info, parent)

    def _init_ui(self, info: MediaInfo):
        super()._init_ui(info)

        self._component = SingleMediaComponent(info, parent=self)
        self._config = SingleMediaConfig(info, parent=self)

        self._main_layout.addWidget(self._config)
        self._main_layout.addWidget(self._component)
        self._main_layout.addWidget(self._download_panel)

    def _get_url_list(self) -> list[str]:
        return [self._component.get_url()]
