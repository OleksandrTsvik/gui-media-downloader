from models import MediaInfo

from ..widgets.base_media_view import BaseMediaView
from .playlist_media_component import PlaylistMediaComponent
from .playlist_media_config import PlaylistMediaConfig


class PlaylistMediaView(BaseMediaView[PlaylistMediaConfig]):
    def __init__(self, info: MediaInfo, parent=None):
        super().__init__(info, parent)

    def _init_ui(self, info: MediaInfo):
        super()._init_ui(info)

        self._components = self._create_components(info)
        self._config = PlaylistMediaConfig(info, parent=self)

        self._main_layout.addWidget(self._config)

        for component in self._components:
            self._main_layout.addWidget(component)

        self._main_layout.addWidget(self._download_panel)

    def _create_components(self, info: MediaInfo) -> list[PlaylistMediaComponent]:
        return [PlaylistMediaComponent(entry, parent=self) for entry in info.playlist]

    def _init_events(self):
        super()._init_events()

        self._config.rangeSelectorChanged.connect(self._on_range_selector_changed)

        for entry in self._components:
            entry.checkboxToggled.connect(self._update_selection_state)

    def _on_range_selector_changed(self, checked: bool, start: int, stop: int) -> None:
        for i in range(start - 1, stop):
            self._components[i].set_selected(checked)

        self._update_selection_state()

    def _update_selection_state(self) -> None:
        selected_count = sum(entry.is_selected() for entry in self._components)
        total_count = len(self._components)

        self._config.set_selection_count(selected_count, total_count)
        self._download_panel.set_download_button_enabled(bool(selected_count))

    def _get_url_list(self) -> list[str]:
        return [component.get_url() for component in self._components if component.is_selected()]
