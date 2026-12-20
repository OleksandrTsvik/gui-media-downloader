from pathlib import Path

from PySide6.QtCore import Qt, QUrl
from PySide6.QtGui import QDesktopServices
from PySide6.QtWidgets import QHBoxLayout, QVBoxLayout, QWidget

from models import MediaInfo
from providers import YdlDownloader
from ui import QIcons
from ui.widgets import Button, ToastNotification

from .download_progress_bar import DownloadProgressBar
from .media_info_frame import MediaInfoFrame
from .media_options_frame import MediaOptionsFrame


class MediaContent(QWidget):
    info: MediaInfo
    downloader: YdlDownloader | None = None

    def __init__(self, info: MediaInfo, parent=None):
        super().__init__(parent)

        self.info = info

        self._init_ui()
        self._init_events()

    def _init_ui(self) -> None:
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(8)

        self.media_info = MediaInfoFrame(self.info, parent=self)
        self.media_options = MediaOptionsFrame(self.info, parent=self)
        download_layout = self._create_download_layout()

        main_layout.addWidget(self.media_info)
        main_layout.addWidget(self.media_options)
        main_layout.addLayout(download_layout)

    def _init_events(self) -> None:
        self.download_button.clicked.connect(self.on_download_button_clicked)
        self.open_output_dir_button.clicked.connect(self.on_open_output_dir_button_clicked)
        self.cancel_button.clicked.connect(self.on_cancel_button_clicked)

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

    def on_download_button_clicked(self) -> None:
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
        self.progress_bar.set_title(status)

    def on_download_finished(self, folder: str) -> None:
        self.open_output_dir_button.show()

        ToastNotification.success("Done", f"Saved to folder:\n{folder}")

    def on_error_occurred(self, message) -> None:
        ToastNotification.error("Error", message)

    def on_cancelled(self) -> None:
        self.open_output_dir_button.hide()

        ToastNotification.warning("Cancelled", "The operation was cancelled")

    def on_finished(self) -> None:
        self.downloader = None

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
