from PySide6.QtCore import Signal
from PySide6.QtWidgets import QComboBox

from models import MediaFormat


class ExtensionComboBox(QComboBox):
    visibilityChanged = Signal(bool)

    def __init__(self, parent=None):
        super().__init__(parent)

    def value(self) -> str:
        return self.currentData()

    def update_options(
        self,
        formats: list[MediaFormat],
        extra_extensions: list[str] | None = None,
        pinned_items: list[tuple[str, str]] | None = None,
    ) -> None:
        self.clear()

        pinned_items = pinned_items or []
        pinned_extensions = {user_data for _, user_data in pinned_items}

        available_extensions = {format.extension for format in formats if format.extension}
        extensions = sorted(available_extensions.union(extra_extensions or ()) - pinned_extensions)

        self.visibilityChanged.emit(bool(extensions and pinned_items))

        for text, user_data in pinned_items:
            self.addItem(text, user_data)

        for extension in extensions:
            self.addItem(extension.upper(), extension)
