from PySide6.QtWidgets import QHBoxLayout, QLabel, QProgressBar, QVBoxLayout, QWidget

from models import DownloadProgress
from utils import humanize_byte_rate, humanize_bytes, seconds_to_time


class DownloadProgressBar(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)

        self._init_widget()
        self._init_ui()

    def _init_widget(self) -> None:
        self.hide()

    def _init_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(10)

        self.title = QLabel("Downloading")
        self.title.setObjectName("download_progress_bar__title")

        self._entries_label = QLabel()
        self._entries_label.setObjectName("download_progress_bar__entries")

        self._percent_label = QLabel()
        self._percent_label.setObjectName("download_progress_bar__percent")

        header_layout = QHBoxLayout()
        header_layout.setContentsMargins(0, 0, 0, 0)
        header_layout.setSpacing(16)

        header_layout.addWidget(self.title)
        header_layout.addWidget(self._entries_label)
        header_layout.addStretch()
        header_layout.addWidget(self._percent_label)

        self._progress_bar = QProgressBar()
        self._progress_bar.setObjectName("download_progress_bar__progress_bar")
        self._progress_bar.setTextVisible(False)
        self._progress_bar.setRange(0, 100)
        self._progress_bar.setFixedHeight(6)

        self._downloaded_label = QLabel()
        self._downloaded_label.setObjectName("download_progress_bar__downloaded")

        self._eta_label = QLabel()
        self._eta_label.setObjectName("download_progress_bar__eta")

        self._speed_label = QLabel()
        self._speed_label.setObjectName("download_progress_bar__speed")

        footer_layout = QHBoxLayout()
        footer_layout.setContentsMargins(0, 0, 0, 0)
        footer_layout.setSpacing(16)

        footer_layout.addWidget(self._downloaded_label)
        footer_layout.addWidget(self._eta_label)
        footer_layout.addStretch()
        footer_layout.addWidget(self._speed_label)

        layout.addLayout(header_layout)
        layout.addWidget(self._progress_bar)
        layout.addLayout(footer_layout)

        self.reset_progress()

    def reset_progress(self):
        self.set_progress(DownloadProgress())
        self._eta_label.hide()

    def set_progress(self, progress: DownloadProgress) -> None:
        self._set_percent(progress.percent)
        self._set_entries(progress.current_entry, progress.total_entries)
        self._set_downloaded(progress.total_bytes, progress.downloaded_bytes)
        self._set_eta(progress.eta)
        self._set_speed(progress.speed)

    def set_title(self, title: str) -> None:
        self.title.setText(title)

    def _set_percent(self, percent: int) -> None:
        self._progress_bar.setValue(percent)
        self._percent_label.setText(f"{percent}%")

    def _set_entries(self, current_entry: int | None, total_entries: int | None) -> None:
        if current_entry and (not total_entries or total_entries > 1):
            self._entries_label.setText(f"{current_entry} / {total_entries or 'Unknown'}")
            self._entries_label.show()
        else:
            self._entries_label.hide()

    def _set_downloaded(self, total_bytes: float | None, downloaded_bytes: float | None) -> None:
        total_text = humanize_bytes(total_bytes, "Unknown")
        downloaded_text = humanize_bytes(downloaded_bytes)

        if downloaded_text:
            self._downloaded_label.setText(f"{downloaded_text} / {total_text}")
            self._downloaded_label.show()
        else:
            self._downloaded_label.hide()

    def _set_speed(self, speed: float | None) -> None:
        speed_text = humanize_byte_rate(speed)

        if speed_text:
            self._speed_label.setText(speed_text)
            self._speed_label.show()
        else:
            self._speed_label.hide()

    def _set_eta(self, eta: float | None) -> None:
        time = seconds_to_time(eta)

        if time:
            self._eta_label.setText(f"{time} remaining")
            self._eta_label.show()
