from PySide6.QtCore import QEasingCurve, QPropertyAnimation, QSize, Signal
from PySide6.QtWidgets import QFrame, QHBoxLayout, QLabel, QPushButton, QSizePolicy, QVBoxLayout, QWidget

from models import NavItem
from ui import QIcons


class Sidebar(QFrame):
    pageChanged = Signal(int)
    collapsed = Signal(bool)

    EXPANDED_WIDTH = 220
    COLLAPSED_WIDTH = 48

    def __init__(self, navigation_items: list[NavItem], is_collapsed: bool = False, parent=None):
        super().__init__(parent)

        self.navigation_items = navigation_items
        self.is_collapsed = is_collapsed

        self.buttons: list[QPushButton] = []

        self._init_widget()
        self._init_animation()
        self._init_ui()

    def _init_widget(self) -> None:
        self.setObjectName("sidebar")

        self.setMinimumWidth(0)
        self.setMaximumWidth(self.COLLAPSED_WIDTH if self.is_collapsed else self.EXPANDED_WIDTH)

    def _init_animation(self) -> None:
        self.animation = QPropertyAnimation(self, b"maximumWidth", self)
        self.animation.setDuration(250)
        self.animation.setEasingCurve(QEasingCurve.Type.InOutCubic)

    def _init_ui(self) -> None:
        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)

        header = self._create_header()
        layout.addWidget(header)

        index = 0

        for nav_item in self.navigation_items:
            if not nav_item:
                layout.addStretch()
                continue

            button = self._create_nav_button(nav_item, index)

            layout.addWidget(button)
            self.buttons.append(button)

            index += 1

        self.set_active_page(0)

    def _create_header(self) -> QWidget:
        header = QWidget()
        header.setObjectName("sidebar__header")

        layout = QHBoxLayout(header)
        layout.setContentsMargins(8, 8, 8, 8)
        layout.setSpacing(8)
        layout.setSizeConstraint(QHBoxLayout.SizeConstraint.SetFixedSize)

        self.toggle_button = self._create_toggle_button()
        self._update_toggle_icon()

        title = self._create_title()

        layout.addWidget(self.toggle_button)
        layout.addWidget(title)

        return header

    def _create_toggle_button(self) -> QPushButton:
        toggle_button = QPushButton()
        toggle_button.setObjectName("sidebar__toggle-button")
        toggle_button.setIconSize(QSize(18, 18))
        toggle_button.setFixedSize(32, 32)

        toggle_button.clicked.connect(self.toggle_sidebar)

        return toggle_button

    def toggle_sidebar(self):
        self.is_collapsed = not self.is_collapsed

        start_width = self.width()
        end_width = self.COLLAPSED_WIDTH if self.is_collapsed else self.EXPANDED_WIDTH

        self.animation.stop()

        # Animate sidebar width
        self.animation.setStartValue(start_width)
        self.animation.setEndValue(end_width)
        self.animation.start()

        # Update toggle icon
        self._update_toggle_icon()

        self.collapsed.emit(self.is_collapsed)

    def _create_title(self) -> QLabel:
        title = QLabel("Media Downloader")
        title.setObjectName("sidebar__title")

        return title

    def _create_nav_button(self, nav_item: NavItem, index: int) -> QPushButton:
        button = QPushButton(nav_item.title)
        button.setObjectName("sidebar__nav-button")

        button.setIcon(nav_item.qicon)
        button.setIconSize(QSize(20, 20))

        button.setCheckable(True)
        button.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Fixed)

        button.clicked.connect(lambda checked=False, i=index: self._on_nav_button_clicked(i))

        return button

    def _on_nav_button_clicked(self, index: int):
        self.set_active_page(index)
        self.pageChanged.emit(index)

    def set_active_page(self, index: int):
        for i, button in enumerate(self.buttons):
            button.setChecked(i == index)

    def _update_toggle_icon(self):
        self.toggle_button.setIcon(QIcons.SIDEBAR_COLLAPSE if self.is_collapsed else QIcons.SIDEBAR_EXPAND)
