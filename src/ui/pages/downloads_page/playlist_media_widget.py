from pathlib import Path

from PySide6.QtCore import QUrl
from PySide6.QtGui import QDesktopServices
from PySide6.QtWidgets import QVBoxLayout, QWidget

from models import DownloadProgress, MediaInfo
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

        for index, entry in enumerate(self.info.playlist):
            media_entry = MediaEntryFrame(entry, playlist_position=index + 1, parent=self)
            media_entries.append(media_entry)

        return media_entries

    def _init_events(self) -> None:
        self.media_options.playlistRangeChanged.connect(self._on_playlist_range_changed)

        for media_entry in self.media_entries:
            media_entry.checkboxToggled.connect(self._update_selected_playlist_range)

        self.download_panel.downloadRequested.connect(self._on_download_requested)
        self.download_panel.cancelRequested.connect(self._on_cancel_requested)
        self.download_panel.openOutputDirRequested.connect(self._on_open_output_dir_requested)

    def _on_playlist_range_changed(self, checked: bool, start: int, stop: int) -> None:
        for i in range(start - 1, stop):
            self.media_entries[i].set_selected(checked)

        self._update_selected_playlist_range()

    def _update_selected_playlist_range(self) -> None:
        selected_count = sum(entry.is_selected() for entry in self.media_entries)

        self.media_options.set_selected_playlist_range(selected_count, len(self.media_entries))
        self.download_panel.set_enabled_download_button(bool(selected_count))

    def _on_download_requested(self) -> None:
        self.downloader = YdlDownloader(self.media_options.get_selected_options(), self.get_url_list())

        self.downloader.progressChanged.connect(self._on_progress_changed)
        self.downloader.statusChanged.connect(self._on_status_сhanged)
        self.downloader.downloadFinished.connect(self._on_download_finished)
        self.downloader.errorOccurred.connect(self._on_error_occurred)
        self.downloader.cancelled.connect(self._on_cancelled)
        self.downloader.finished.connect(self._on_finished)

        self.download_panel.set_downloading()
        self.downloader.start()

    def get_url_list(self) -> list[str]:
        return [media_entry.get_url() for media_entry in self.media_entries if media_entry.is_selected()]

    def _on_progress_changed(self, progress: DownloadProgress) -> None:
        self.download_panel.set_progress(progress)

    def _on_status_сhanged(self, status: str) -> None:
        self.download_panel.set_status(status)

    def _on_download_finished(self, directory: str) -> None:
        self.download_panel.set_finished()

        ToastNotification.success("Done", f"Saved to folder:\n{directory}")

    def _on_error_occurred(self, message) -> None:
        self.download_panel.set_idle()

        ToastNotification.error("Error", message)

    def _on_cancelled(self) -> None:
        self.download_panel.set_idle()

        ToastNotification.warning("Cancelled", "The operation was cancelled")

    def _on_finished(self) -> None:
        self.downloader = None

    def _on_cancel_requested(self) -> None:
        if self.downloader:
            self.downloader.cancel()

    def _on_open_output_dir_requested(self) -> None:
        output_path = Path(self.media_options.get_output_dir())

        if output_path.is_file():
            output_path = output_path.parent

        if output_path.is_dir():
            QDesktopServices.openUrl(QUrl.fromLocalFile(str(output_path)))
