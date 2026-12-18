from pathlib import Path

from PySide6.QtCore import Qt, QUrl
from PySide6.QtGui import QDesktopServices
from PySide6.QtWidgets import QHBoxLayout, QVBoxLayout

from downloaders import YdlDownloader
from extractors import YdlExtractor
from models import MediaInfo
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
        layout.setSpacing(8)

        self.progress_bar = DownloadProgressBar()
        self.download_button = self._create_download_button()
        self.open_output_dir_button = self._create_open_output_dir_button()
        self.cancel_button = self._create_cancel_button()

        button_alignment = Qt.AlignmentFlag.AlignTop | Qt.AlignmentFlag.AlignRight

        layout.addWidget(self.progress_bar, stretch=1)
        layout.addStretch()
        layout.addSpacing(8)
        layout.addWidget(self.open_output_dir_button, stretch=0, alignment=button_alignment)
        layout.addWidget(self.download_button, stretch=0, alignment=button_alignment)
        layout.addWidget(self.cancel_button, stretch=0, alignment=button_alignment)

        return layout

    def _create_download_button(self) -> Button:
        button = Button()
        button.setCssClass("button--solid", "button--icon")
        button.setIcon(QIcons.DOWNWARD)
        button.hide()

        return button

    def _create_open_output_dir_button(self) -> Button:
        button = Button()
        button.setCssClass("button--outlined", "button--icon")
        button.setIcon(QIcons.FOLDER_OPEN)
        button.hide()

        return button

    def _create_cancel_button(self) -> Button:
        button = Button()
        button.setCssClass("button--solid", "button--icon", "button--danger")
        button.setIcon(QIcons.SQUARE)
        button.hide()

        return button

    def _init_events(self) -> None:
        self.search_input.searchRequested.connect(self.on_search)
        self.download_button.clicked.connect(self.on_download_button_clicked)
        self.open_output_dir_button.clicked.connect(self.on_open_output_dir_button_clicked)
        self.cancel_button.clicked.connect(self.on_cancel_button_clicked)

    def on_search(self, url: str) -> None:
        if not is_url(url):
            ToastNotification.warning("Invalid URL", "Please enter a valid media URL")
            return

        self.search_input.set_loading(True)

        self.media_info.hide()
        self.media_options.hide()
        self.progress_bar.hide()
        self.download_button.hide()
        self.open_output_dir_button.hide()
        self.cancel_button.hide()

        self.extractor = YdlExtractor(url)

        self.extractor.infoLoaded.connect(self.on_info_loaded)
        self.extractor.errorOccurred.connect(self.on_error_occurred)
        self.extractor.cancelled.connect(self.on_cancelled)
        self.extractor.finished.connect(self.on_finished)

        self.extractor.start()

    def on_info_loaded(self, info: MediaInfo) -> None:
        if not info:
            return

        self.media_info.set_info(info)
        self.media_options.set_info(info)
        self.download_button.show()

    def on_download_button_clicked(self) -> None:
        self.search_input.setDisabled(True)
        self.download_button.hide()
        self.open_output_dir_button.hide()
        self.cancel_button.show()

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
        self.open_output_dir_button.show()

        ToastNotification.success("Done", f"Saved to folder:\n{folder}")

    def on_error_occurred(self, message) -> None:
        ToastNotification.error("Error", message)

    def on_cancelled(self) -> None:
        self.open_output_dir_button.hide()

        ToastNotification.warning("Cancelled", "The operation was cancelled")

    def on_finished(self) -> None:
        self.extractor = None
        self.downloader = None

        self.search_input.set_loading(False)
        self.progress_bar.hide()
        self.cancel_button.hide()
        self.download_button.show()

    def on_open_output_dir_button_clicked(self) -> None:
        output_path = Path(self.media_options.get_output_dir())

        if output_path.is_file():
            output_path = output_path.parent

        if output_path.is_dir():
            QDesktopServices.openUrl(QUrl.fromLocalFile(str(output_path)))

    def on_cancel_button_clicked(self) -> None:
        if self.downloader:
            self.downloader.cancel()
