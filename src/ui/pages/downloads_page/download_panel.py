from PySide6.QtCore import Qt, Signal
from PySide6.QtWidgets import QHBoxLayout, QWidget

from ui import QIcons
from ui.widgets import Button

from .download_progress_bar import DownloadProgressBar


class DownloadPanel(QWidget):
    downloadRequested = Signal()
    cancelRequested = Signal()
    openOutputDirRequested = Signal()

    def __init__(self, parent=None):
        super().__init__(parent)

        self._init_ui()
        self._init_events()

    def _init_ui(self) -> None:
        main_layout = QHBoxLayout(self)
        main_layout.setSpacing(8)

        self._progress_bar = DownloadProgressBar()
        self._open_output_dir_button = self._create_open_output_dir_button()
        self._download_button = self._create_download_button()
        self._cancel_button = self._create_cancel_button()

        button_alignment = Qt.AlignmentFlag.AlignTop | Qt.AlignmentFlag.AlignRight

        main_layout.addWidget(self._progress_bar, stretch=1)
        main_layout.addStretch()
        main_layout.addSpacing(8)
        main_layout.addWidget(self._open_output_dir_button, stretch=0, alignment=button_alignment)
        main_layout.addWidget(self._download_button, stretch=0, alignment=button_alignment)
        main_layout.addWidget(self._cancel_button, stretch=0, alignment=button_alignment)

        self.set_idle()

    def _create_open_output_dir_button(self) -> Button:
        button = Button()
        button.setCssClass("button--outlined", "button--icon")
        button.setIcon(QIcons.FOLDER_OPEN)
        button.hide()

        return button

    def _create_download_button(self) -> Button:
        button = Button()
        button.setCssClass("button--solid", "button--icon")
        button.setIcon(QIcons.DOWNWARD)

        return button

    def _create_cancel_button(self) -> Button:
        button = Button()
        button.setCssClass("button--solid", "button--icon", "button--danger")
        button.setIcon(QIcons.SQUARE)
        button.hide()

        return button

    def _init_events(self) -> None:
        self._download_button.clicked.connect(self.downloadRequested)
        self._cancel_button.clicked.connect(self.cancelRequested)
        self._open_output_dir_button.clicked.connect(self.openOutputDirRequested)

    def set_idle(self) -> None:
        self._progress_bar.hide()
        self._open_output_dir_button.hide()
        self._download_button.show()
        self._cancel_button.hide()

    def set_downloading(self) -> None:
        self._progress_bar.reset_progress()
        self._progress_bar.show()

        self._open_output_dir_button.hide()
        self._download_button.hide()
        self._cancel_button.show()

    def set_finished(self) -> None:
        self._progress_bar.hide()
        self._open_output_dir_button.show()
        self._download_button.show()
        self._cancel_button.hide()

    def set_status(self, status: str) -> None:
        self._progress_bar.set_title(status)

    def set_progress(
        self,
        total_bytes: float,
        downloaded_bytes: float,
        percent: float,
        speed: float,
        eta: float,
    ) -> None:
        self._progress_bar.set_progress(total_bytes, downloaded_bytes, percent, speed, eta)
