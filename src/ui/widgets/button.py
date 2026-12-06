from PySide6.QtGui import QIcon
from PySide6.QtWidgets import QPushButton

from .spinner import Spinner


class Button(QPushButton):
    def __init__(self, text: str = "", parent=None):
        super().__init__(text, parent)

        self._init_state()

    @property
    def is_loading(self) -> bool:
        return self._loading

    def _init_state(self) -> None:
        self._loading = False
        self._original_icon = QIcon()
        self._spinner = Spinner(self)

    def set_loading(self, loading: bool) -> None:
        if self._loading == loading:
            return

        self._loading = loading

        if loading:
            self._original_icon = self.icon()
            self.setIcon(QIcon())
            self.setEnabled(False)
            self._spinner.start()
        else:
            self._spinner.stop()
            self.setIcon(self._original_icon)
            self.setEnabled(True)
