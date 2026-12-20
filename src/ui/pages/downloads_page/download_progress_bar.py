from PySide6.QtWidgets import QHBoxLayout, QLabel, QProgressBar, QVBoxLayout, QWidget

from utils import humanize_byte_rate, humanize_bytes, parse_int, seconds_to_time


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

        self._percent_label = QLabel()
        self._percent_label.setObjectName("download_progress_bar__percent")

        header_layout = QHBoxLayout()
        header_layout.setContentsMargins(0, 0, 0, 0)
        header_layout.addWidget(self.title)
        header_layout.addStretch()
        header_layout.addWidget(self._percent_label)

        self._progress_bar = QProgressBar()
        self._progress_bar.setObjectName("download_progress_bar__progress_bar")
        self._progress_bar.setTextVisible(False)
        self._progress_bar.setRange(0, 100)
        self._progress_bar.setFixedHeight(6)

        self._downloaded_label = QLabel()
        self._downloaded_label.setObjectName("download_progress_bar__downloaded")

        self._speed_label = QLabel()
        self._speed_label.setObjectName("download_progress_bar__speed")

        size_layout = QHBoxLayout()
        size_layout.setContentsMargins(0, 0, 0, 0)
        size_layout.addWidget(self._downloaded_label)
        size_layout.addStretch()
        size_layout.addWidget(self._speed_label)

        self._eta_label = QLabel()
        self._eta_label.setObjectName("download_progress_bar__eta")

        eta_layout = QHBoxLayout()
        eta_layout.setContentsMargins(0, 0, 0, 0)
        eta_layout.addStretch()
        eta_layout.addWidget(self._eta_label)

        layout.addLayout(header_layout)
        layout.addWidget(self._progress_bar)
        layout.addLayout(size_layout)
        layout.addLayout(eta_layout)

        self.reset_progress()

    def reset_progress(self):
        self.set_progress(total_bytes=0, downloaded_bytes=0, percent=0, speed=0, eta=0)

    def set_progress(
        self,
        total_bytes: float | None,
        downloaded_bytes: float | None,
        percent: float | None,
        speed: float | None,
        eta: float | None,
    ) -> None:
        self._set_percent(percent)
        self._set_downloaded(total_bytes, downloaded_bytes)
        self._set_speed(speed)
        self._set_eta(eta)

    def set_title(self, title: str) -> None:
        self.title.setText(title)

    def _set_percent(self, percent: float | None) -> None:
        percent = max(0, min(100, parse_int(percent)))

        self._progress_bar.setValue(percent)
        self._percent_label.setText(f"{percent}%")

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
        else:
            self._eta_label.hide()
