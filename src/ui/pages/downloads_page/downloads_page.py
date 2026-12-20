from ui.widgets import ToastNotification
from utils import is_url

from ..base_page import BasePage
from .media_container import MediaContainer
from .search_input import SearchInput


class DownloadsPage(BasePage):
    def __init__(self):
        super().__init__()

        self._init_ui()
        self._init_events()

    def _init_ui(self) -> None:
        self.search_input = SearchInput(placeholder="Paste video or media URL ...")
        self.media_container = MediaContainer()

        self.content_layout.addWidget(self.search_input)
        self.content_layout.addWidget(self.media_container)

    def _init_events(self) -> None:
        self.search_input.searchRequested.connect(self.on_search)
        self.media_container.extractFinished.connect(self.on_search_finished)

    def on_search(self, url: str) -> None:
        if not is_url(url):
            ToastNotification.warning("Invalid URL", "Please enter a valid media URL")
            return

        self.search_input.set_loading(True)
        self.media_container.try_extract_media(url)

    def on_search_finished(self) -> None:
        self.search_input.set_loading(False)
