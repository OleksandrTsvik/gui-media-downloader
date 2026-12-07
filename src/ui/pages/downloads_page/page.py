from PySide6.QtCore import Qt
from PySide6.QtWidgets import QMessageBox, QVBoxLayout

from downloaders.ydl_downloader import YdlDownloader
from ui import QIcons
from ui.widgets import Button
from utils import is_url

from ..base_page import BasePage
from .download_progress_bar import DownloadProgressBar
from .media_info import MediaInfo
from .media_options import MediaOptions
from .search_input import SearchInput


class DownloadsPage(BasePage):
    def __init__(self):
        super().__init__()

        self._init_state()
        self._init_ui()
        self._init_events()

    def _init_state(self) -> None:
        self.download_url = None

    def _init_ui(self) -> None:
        self.search_input = SearchInput(placeholder="Paste video or media URL ...")

        media_layout = QVBoxLayout()
        media_layout.setSpacing(8)

        self.media_info = MediaInfo()
        self.media_options = MediaOptions()

        media_layout.addWidget(self.media_info)
        media_layout.addWidget(self.media_options)

        self.download_button = self._create_download_button()
        self.progress_bar = DownloadProgressBar()

        self.content_layout.addWidget(self.search_input)
        self.content_layout.addLayout(media_layout)
        self.content_layout.addWidget(self.download_button, 0, Qt.AlignmentFlag.AlignRight)
        self.content_layout.addWidget(self.progress_bar)
        self.content_layout.addStretch()

    def _create_download_button(self) -> Button:
        button = Button("Download")
        button.setIcon(QIcons.DOWNWARD)
        button.hide()

        return button

    def _init_events(self) -> None:
        self.search_input.searchRequested.connect(self.on_search)
        self.download_button.clicked.connect(self.on_download_button_clicked)

    def on_search(self, url: str) -> None:
        if not is_url(url):
            return

        self.download_url = None
        self.search_input.set_loading(True)

        self.media_info.hide()
        self.media_options.hide()
        self.progress_bar.hide()
        self.download_button.hide()

        self.downloader = YdlDownloader(url=url, mode="info")

        self.downloader.infoLoaded.connect(self.on_info_loaded)
        self.downloader.finished.connect(self.on_finished)

        self.downloader.start()

    def on_info_loaded(self, info: dict) -> None:
        if not info:
            return

        self.download_url = info.get("original_url")
        self.media_info.set_info(info)
        self.media_options.set_info(info)
        self.download_button.show()

    def on_download_button_clicked(self) -> None:
        self.search_input.setEnabled(False)
        self.download_button.set_loading(True)

        self.downloader = YdlDownloader(
            url=self.download_url,
            mode="download",
            output_dir=self.media_options._browse_button.text(),
            quality=self.media_options._video_quality.currentData(),
        )

        self.downloader.progressChanged.connect(self.on_progress_changed)
        self.downloader.downloadFinished.connect(self.on_download_finished)
        self.downloader.finished.connect(self.on_finished)

        self.progress_bar.reset_progress()
        self.progress_bar.show()

        self.downloader.start()

    def on_progress_changed(self, percent: float, speed: float, eta: int) -> None:
        self.progress_bar.set_progress(percent, speed, eta)

    def on_download_finished(self, folder: str) -> None:
        self.progress_bar.hide()
        self.search_input.setEnabled(True)

        QMessageBox.information(
            self,
            "Done",
            f"Saved to folder:\n{folder}",
        )

    def on_finished(self) -> None:
        self.downloader = None

        self.search_input.set_loading(False)
        self.download_button.set_loading(False)
