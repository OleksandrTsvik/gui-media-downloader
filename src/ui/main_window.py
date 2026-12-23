from PySide6.QtCore import Qt
from PySide6.QtWidgets import QAbstractButton, QComboBox, QMainWindow, QWidget

from settings import settings
from ui.icons import QIcons
from ui.layout import MainLayout


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self._init_window()
        self._init_ui()
        self._init_cursor_pointers()

    def _init_window(self):
        self.setWindowIcon(QIcons.window_icon())
        self.setWindowTitle("Media Downloader")
        self.setMinimumSize(800, 670)

        if settings.window_is_maximized:
            self.showMaximized()
        else:
            self.resize(settings.window_size)
            self.move(settings.window_position)

    def _init_ui(self):
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        MainLayout(central_widget)

    def _init_cursor_pointers(self) -> None:
        for widget_type in (QAbstractButton, QComboBox):
            for widget in self.findChildren(widget_type):
                widget.setCursor(Qt.CursorShape.PointingHandCursor)

    def _save_settings(self):
        settings.window_is_maximized = self.isMaximized()
        settings.window_size = self.size()
        settings.window_position = self.pos()

    def closeEvent(self, event):
        self._save_settings()

        super().closeEvent(event)
