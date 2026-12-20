from pathlib import Path

from PySide6.QtCore import QUrl
from PySide6.QtGui import QDesktopServices
from PySide6.QtWidgets import QVBoxLayout, QWidget

from models import MediaInfo
from providers import YdlDownloader
from ui.widgets import ToastNotification

from .download_panel import DownloadPanel
from .media_entry_frame import MediaEntryFrame
from .media_options_frame import MediaOptionsFrame


class PlaylistMediaWidget(QWidget):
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

        self.media_options = MediaOptionsFrame(self.info, parent=self)
        self.media_entries = self._create_media_entries()
        self.download_panel = DownloadPanel(parent=self)

        main_layout.addWidget(self.media_options)

        for media_entry in self.media_entries:
            main_layout.addWidget(media_entry)

        main_layout.addWidget(self.download_panel)

    def _create_media_entries(self) -> list[MediaEntryFrame]:
        media_entries = []

        for entry in self.info.playlist:
            media_entry = MediaEntryFrame(entry, parent=self)
            media_entries.append(media_entry)

        return media_entries

    def _init_events(self) -> None:
        self.download_panel.downloadRequested.connect(self.on_download_requested)
        self.download_panel.cancelRequested.connect(self.on_cancel_requested)
        self.download_panel.openOutputDirRequested.connect(self.on_open_output_dir_requested)

    def on_download_requested(self) -> None:
        self.downloader = YdlDownloader(self.media_options.get_selected_options(), self.get_url_list())

        self.downloader.progressChanged.connect(self.on_progress_changed)
        self.downloader.statusChanged.connect(self.on_status_сhanged)
        self.downloader.downloadFinished.connect(self.on_download_finished)
        self.downloader.errorOccurred.connect(self.on_error_occurred)
        self.downloader.cancelled.connect(self.on_cancelled)
        self.downloader.finished.connect(self.on_finished)

        self.download_panel.set_downloading()
        self.downloader.start()

    def get_url_list(self) -> list[str]:
        return [media_entry.get_url() for media_entry in self.media_entries if media_entry.is_selected()]

    def on_progress_changed(
        self,
        total_bytes: float,
        downloaded_bytes: float,
        percent: float,
        speed: float,
        eta: float,
    ) -> None:
        self.download_panel.set_progress(total_bytes, downloaded_bytes, percent, speed, eta)

    def on_status_сhanged(self, status: str) -> None:
        self.download_panel.set_status(status)

    def on_download_finished(self, folder: str) -> None:
        self.download_panel.set_finished()

        ToastNotification.success("Done", f"Saved to folder:\n{folder}")

    def on_error_occurred(self, message) -> None:
        self.download_panel.set_idle()

        ToastNotification.error("Error", message)

    def on_cancelled(self) -> None:
        self.download_panel.set_idle()

        ToastNotification.warning("Cancelled", "The operation was cancelled")

    def on_finished(self) -> None:
        self.downloader = None

    def on_cancel_requested(self) -> None:
        if self.downloader:
            self.downloader.cancel()

    def on_open_output_dir_requested(self) -> None:
        output_path = Path(self.media_options.get_output_dir())

        if output_path.is_file():
            output_path = output_path.parent

        if output_path.is_dir():
            QDesktopServices.openUrl(QUrl.fromLocalFile(str(output_path)))
