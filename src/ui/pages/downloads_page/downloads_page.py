from PySide6.QtCore import Qt
from PySide6.QtWidgets import QHBoxLayout, QVBoxLayout

from downloaders import YdlDownloader
from extractors import YdlExtractor
from ui import QIcons
from ui.widgets import Button, ToastNotification
from utils import is_url

from ..base_page import BasePage
from .download_progress_bar import DownloadProgressBar
from .media_info_frame import MediaInfoFrame
from .media_options_frame import MediaOptionsFrame
from .search_input import SearchInput


class DownloadsPage(BasePage):
    def __init__(self):
        super().__init__()

        self._init_ui()
        self._init_events()

    def _init_ui(self) -> None:
        self.search_input = SearchInput(placeholder="Paste video or media URL ...")

        media_layout = self._create_media_layout()
        download_layout = self._create_download_layout()

        self.content_layout.addWidget(self.search_input)
        self.content_layout.addLayout(media_layout)
        self.content_layout.addLayout(download_layout)
        self.content_layout.addStretch()

    def _create_media_layout(self) -> QVBoxLayout:
        layout = QVBoxLayout()
        layout.setSpacing(8)

        self.media_info = MediaInfoFrame()
        self.media_options = MediaOptionsFrame()

        layout.addWidget(self.media_info)
        layout.addWidget(self.media_options)

        return layout

    def _create_download_layout(self) -> QHBoxLayout:
        layout = QHBoxLayout()
        layout.setSpacing(16)

        self.download_button = self._create_download_button()
        self.progress_bar = DownloadProgressBar()

        layout.addWidget(self.progress_bar, 1)
        layout.addWidget(self.download_button, 0, Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignTop)

        return layout

    def _create_download_button(self) -> Button:
        button = Button()
        button.setProperty("cssClass", "button--icon")
        button.setIcon(QIcons.DOWNWARD)
        button.hide()

        return button

    def _init_events(self) -> None:
        self.search_input.searchRequested.connect(self.on_search)
        self.download_button.clicked.connect(self.on_download_button_clicked)

    def on_search(self, url: str) -> None:
        if not is_url(url):
            ToastNotification.warning("Invalid URL", "Please enter a valid media URL")
            return

        self.search_input.set_loading(True)

        self.media_info.hide()
        self.media_options.hide()
        self.progress_bar.hide()
        self.download_button.hide()

        self.extractor = YdlExtractor(url)

        self.extractor.infoLoaded.connect(self.on_info_loaded)
        self.extractor.errorOccurred.connect(self.on_error_occurred)
        self.extractor.cancelled.connect(self.on_cancelled)
        self.extractor.finished.connect(self.on_finished)

        self.extractor.start()

    def on_info_loaded(self, info: dict) -> None:
        if not info:
            return

        self.media_info.set_info(info)
        self.media_options.set_info(info)
        self.download_button.show()

    def on_download_button_clicked(self) -> None:
        self.download_button.set_loading(True)

        self.downloader = YdlDownloader(self.media_options.get_selected_options())

        self.downloader.progressChanged.connect(self.on_progress_changed)
        self.downloader.statusChanged.connect(self.on_status_сhanged)
        self.downloader.downloadFinished.connect(self.on_download_finished)
        self.downloader.errorOccurred.connect(self.on_error_occurred)
        self.downloader.cancelled.connect(self.on_cancelled)
        self.downloader.finished.connect(self.on_finished)

        self.progress_bar.reset_progress()
        self.progress_bar.show()

        self.downloader.start()

    def on_progress_changed(
        self,
        total_bytes: float,
        downloaded_bytes: float,
        percent: float,
        speed: float,
        eta: float,
    ) -> None:
        self.progress_bar.set_progress(total_bytes, downloaded_bytes, percent, speed, eta)

    def on_status_сhanged(self, status: str) -> None:
        self.progress_bar.title.setText(status)

    def on_download_finished(self, folder: str) -> None:
        self.progress_bar.hide()

        ToastNotification.success("Done", f"Saved to folder:\n{folder}")

    def on_error_occurred(self, message) -> None:
        ToastNotification.error("Error", message)

    def on_cancelled(self) -> None:
        ToastNotification.warning("Cancelled", "The operation was cancelled")

    def on_finished(self) -> None:
        self.extractor = None
        self.downloader = None

        self.search_input.set_loading(False)
        self.download_button.set_loading(False)
