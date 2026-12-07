from PySide6.QtCore import Qt
from PySide6.QtGui import QIcon
from PySide6.QtWidgets import QAbstractButton, QComboBox, QMainWindow, QWidget

from ui.layout import MainLayout


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self._init_window()
        self._init_ui()
        self._init_cursor_pointers()

    def _init_window(self):
        self.setWindowIcon(QIcon("src/ui/resources/icons/app.ico"))
        self.setWindowTitle("Media Downloader")
        self.setMinimumSize(800, 670)

    def _init_ui(self):
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        MainLayout(central_widget)

    def _init_cursor_pointers(self) -> None:
        for widget_type in (QAbstractButton, QComboBox):
            for widget in self.findChildren(widget_type):
                widget.setCursor(Qt.CursorShape.PointingHandCursor)
