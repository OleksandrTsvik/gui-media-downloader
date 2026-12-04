from PySide6.QtWidgets import QVBoxLayout

from downloaders.ydl_downloader import YdlDownloader
from ui.widgets import MediaInfo, MediaOptions, SearchInput
from utils import is_url

from .base_page import BasePage


class DownloadsPage(BasePage):
    def __init__(self):
        super().__init__()

        self.search_input = SearchInput(placeholder="Paste video or media URL ...")

        media_layout = QVBoxLayout(self)
        media_layout.setSpacing(8)

        self.media_info = MediaInfo()
        self.media_options = MediaOptions()

        media_layout.addWidget(self.media_info)
        media_layout.addWidget(self.media_options)

        self.content_layout.addWidget(self.search_input)
        self.content_layout.addLayout(media_layout)
        self.content_layout.addStretch()

        self.search_input.searchRequested.connect(self.on_search)

    def on_search(self, url: str) -> None:
        if not is_url(url):
            return

        self.media_info.hide()
        self.search_input.set_loading(True)

        self.downloader = YdlDownloader(url=url, mode="info")

        # self.downloader.statusChanged.connect(self.status_label.setText)
        # self.downloader.qualitiesLoaded.connect(self.on_qualities_loaded)
        self.downloader.infoLoaded.connect(self.on_info_loaded)
        self.downloader.finished.connect(self.on_finished)
        # self.downloader.cancelled.connect(self.on_cancelled)
        # self.downloader.errorOccurred.connect(self.on_error)

        self.downloader.start()

    def on_info_loaded(self, info: dict) -> None:
        self.media_info.set_info(info)
        self.media_options.set_media_info(info)
        self.media_options.set_available_codecs(info)

    def on_finished(self) -> None:
        self.search_input.set_loading(False)
