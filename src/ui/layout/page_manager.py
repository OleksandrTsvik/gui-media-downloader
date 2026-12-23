from PySide6.QtWidgets import QStackedWidget

from models import NavItem


class PageManager(QStackedWidget):
    def __init__(self, navigation_items: list[NavItem], parent=None):
        super().__init__(parent)

        self.navigation_items = navigation_items

        self._init_ui()

    def _init_ui(self) -> None:
        for nav_item in self.navigation_items:
            if nav_item:
                self.addWidget(nav_item.page())
