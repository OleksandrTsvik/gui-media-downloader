from PySide6.QtCore import Signal
from PySide6.QtWidgets import QComboBox

from utils import get_installed_browsers


SUPPORTED_BROWSERS = ["brave", "chrome", "chromium", "edge", "firefox", "opera", "safari", "vivaldi", "whale"]


class CookiesFromBrowser(QComboBox):
    changed = Signal(str)

    def __init__(self, parent=None):
        super().__init__(parent)

        self._init_ui()
        self._init_events()

    def _init_ui(self) -> None:
        available_browsers = self._get_available_browsers()

        for browser in available_browsers:
            self.addItem(browser.title(), browser)

    def _get_available_browsers(self) -> list[str]:
        installed_browsers = get_installed_browsers()

        return sorted(set(installed_browsers) & set(SUPPORTED_BROWSERS))

    def _init_events(self) -> None:
        self.currentIndexChanged.connect(self._on_changed)

    def _on_changed(self) -> None:
        self.changed.emit(self.currentData())

    def set_browser(self, browser: str) -> None:
        current_index = self.findData(browser)

        if current_index >= 0:
            self.setCurrentIndex(current_index)
