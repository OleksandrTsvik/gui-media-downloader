from PySide6.QtWidgets import QHBoxLayout

from navigation import NAVIGATION_ITEMS
from settings import settings

from .page_manager import PageManager
from .sidebar import Sidebar


class MainLayout(QHBoxLayout):
    def __init__(self, parent=None):
        super().__init__(parent)

        self._init_ui()
        self._init_events()

    def _init_ui(self) -> None:
        self.setContentsMargins(0, 0, 0, 0)
        self.setSpacing(0)

        self.sidebar = Sidebar(NAVIGATION_ITEMS, is_collapsed=settings.sidebar_is_collapsed)
        self.page_manager = PageManager(NAVIGATION_ITEMS)

        self.addWidget(self.sidebar)
        self.addWidget(self.page_manager)

    def _init_events(self) -> None:
        self.sidebar.pageChanged.connect(self.page_manager.setCurrentIndex)
        self.sidebar.collapsed.connect(self._on_sidebar_collapsed)

    def _on_sidebar_collapsed(self, is_collapsed: bool) -> None:
        settings.sidebar_is_collapsed = is_collapsed
