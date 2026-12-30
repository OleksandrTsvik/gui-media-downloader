from abc import abstractmethod
from pathlib import Path

from PySide6.QtCore import QUrl
from PySide6.QtGui import QDesktopServices
from PySide6.QtWidgets import QVBoxLayout, QWidget

from models import DownloadProgress, MediaInfo, MediaOptions
from providers import YdlDownloader
from ui.widgets import ToastNotification

from .base_media_config import BaseMediaConfig
from .download_panel import DownloadPanel


class BaseMediaView[TConfig = BaseMediaConfig](QWidget):
    _config: TConfig

    def __init__(self, info: MediaInfo, parent=None):
        super().__init__(parent)

        self._init_ui(info)
        self._init_events()

    def _init_ui(self, info: MediaInfo) -> None:
        self._main_layout = QVBoxLayout(self)
        self._main_layout.setContentsMargins(0, 0, 0, 0)
        self._main_layout.setSpacing(8)

        self._original_url = info.url
        self._download_panel = DownloadPanel(parent=self)

    def _init_events(self) -> None:
        self._download_panel.downloadRequested.connect(self._on_download_requested)
        self._download_panel.cancelRequested.connect(self._on_cancel_requested)
        self._download_panel.openOutputDirRequested.connect(self._on_open_output_dir_requested)

    def _on_download_requested(self) -> None:
        self._downloader = YdlDownloader(self._get_selected_options(), self._get_url_list())

        self._downloader.progressChanged.connect(self._on_progress_changed)
        self._downloader.statusChanged.connect(self._on_status_changed)
        self._downloader.downloadFinished.connect(self._on_download_finished)
        self._downloader.errorOccurred.connect(self._on_error_occurred)
        self._downloader.cancelled.connect(self._on_cancelled)
        self._downloader.finished.connect(self._on_finished)

        self._download_panel.set_downloading()
        self._downloader.start()

    def get_original_url(self) -> str:
        return self._original_url

    def _get_selected_options(self) -> MediaOptions:
        return self._config.value()

    @abstractmethod
    def _get_url_list(self) -> list[str]:
        pass

    def _on_progress_changed(self, progress: DownloadProgress) -> None:
        self._download_panel.set_progress(progress)

    def _on_status_changed(self, status: str) -> None:
        self._download_panel.set_status(status)

    def _on_download_finished(self, directory: str) -> None:
        self._download_panel.set_finished()

        ToastNotification.success("Done", f"Saved to folder:\n{directory}")

    def _on_error_occurred(self, message) -> None:
        self._download_panel.set_idle()

        ToastNotification.error("Error", message)

    def _on_cancelled(self) -> None:
        self._download_panel.set_idle()

        ToastNotification.warning("Cancelled", "The operation was cancelled")

    def _on_finished(self) -> None:
        self._downloader = None

    def _on_cancel_requested(self) -> None:
        if self._downloader:
            self._downloader.cancel()

    def _on_open_output_dir_requested(self) -> None:
        output_path = Path(self._config.get_output_dir())

        if output_path.is_file():
            output_path = output_path.parent

        if output_path.is_dir():
            QDesktopServices.openUrl(QUrl.fromLocalFile(str(output_path)))
