import sys

from PySide6.QtWidgets import QApplication

from config import STYLES_DIR
from ui import MainWindow
from utils import get_stylesheet


if __name__ == "__main__":
    app = QApplication(sys.argv)
    app.setStyleSheet(get_stylesheet(STYLES_DIR))

    window = MainWindow()
    window.show()

    sys.exit(app.exec())
