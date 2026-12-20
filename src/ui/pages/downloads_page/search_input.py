from PySide6.QtCore import Signal
from PySide6.QtWidgets import QApplication, QHBoxLayout, QLineEdit, QPushButton, QToolButton, QWidget

from ui import QIcons
from ui.widgets import Button


class SearchInput(QWidget):
    searchRequested = Signal(str)

    def __init__(self, placeholder: str | None, parent=None):
        super().__init__(parent)

        self.placeholder = placeholder

        self._init_widget()
        self._init_ui()
        self._init_events()

    def _init_widget(self) -> None:
        self.setObjectName("searc-input")

    def _init_ui(self) -> None:
        main_layout = QHBoxLayout(self)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(8)

        self.input = self._create_input()
        self.search_button = self._create_search_button()
        self.paste_button = self._create_paste_button()

        main_layout.addWidget(self.input, stretch=1)
        main_layout.addWidget(self.search_button)
        main_layout.addWidget(self.paste_button)

    def _create_input(self) -> QLineEdit:
        input = QLineEdit()
        input.setObjectName("search-input__input")
        input.setPlaceholderText(self.placeholder)
        input.setClearButtonEnabled(True)

        self.clear_button = input.findChild(QToolButton)
        self.clear_button.setIcon(QIcons.CLEAR)

        return input

    def _create_search_button(self) -> Button:
        button = Button()
        button.setCssClass("button--solid", "button--icon")
        button.setIcon(QIcons.SEARCH)

        return button

    def _create_paste_button(self) -> QPushButton:
        button = Button()
        button.setCssClass("button--outlined", "button--icon")
        button.setIcon(QIcons.CLIPBOARD)

        return button

    def _init_events(self) -> None:
        self.input.returnPressed.connect(self._emit_search_requested)
        self.search_button.clicked.connect(self._emit_search_requested)
        self.paste_button.clicked.connect(self._paste_from_clipboard)

    def _emit_search_requested(self) -> None:
        text = self.input.text().strip()

        if not text or self.search_button.is_loading:
            return

        self.searchRequested.emit(text)

    def _paste_from_clipboard(self) -> None:
        clipboard = QApplication.clipboard()
        text = clipboard.text().strip()

        if text:
            self.input.setText(text)
            self.input.setFocus()

    def set_loading(self, loading: bool) -> None:
        self.setDisabled(loading)
        self.input.setReadOnly(loading)

        if self.clear_button:
            self.clear_button.setDisabled(loading)
            self.clear_button.setIcon(QIcons.CLEAR)

        self.search_button.set_loading(loading)
        self.paste_button.setDisabled(loading)
