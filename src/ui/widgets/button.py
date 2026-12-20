from PySide6.QtCore import QPoint, QRect, QSize, Qt
from PySide6.QtGui import QIcon, QPixmap
from PySide6.QtWidgets import QPushButton, QStyle, QStyleOptionButton

from .spinner import Spinner


class Button(QPushButton):
    def __init__(self, text: str = "", parent=None):
        super().__init__(text, parent)

        self._init_state()
        self._init_ui()

    @property
    def is_loading(self) -> bool:
        return self._loading

    def _init_state(self) -> None:
        self._loading = False
        self._original_icon = QIcon()

        self._spinner = Spinner(
            self,
            position_condition=self._spinner_position_condition,
            position_strategy=self._spinner_position_strategy,
        )

    def _init_ui(self) -> None:
        self.setCursor(Qt.CursorShape.PointingHandCursor)

    def setCssClass(self, *classes: str) -> None:
        self.setProperty("cssClass", " ".join(classes))

    def set_loading(self, loading: bool) -> None:
        if self._loading == loading:
            return

        self._loading = loading
        self.setDisabled(loading)

        if loading:
            self._reserve_spinner_space()
            self._spinner.start()
        else:
            self._spinner.stop()
            self._restore_icon()

    def _reserve_spinner_space(self) -> None:
        self._original_icon = self.icon()
        size = self._spinner.size() if self._original_icon.isNull() else self.iconSize()

        pixmap = QPixmap(size)
        pixmap.fill(Qt.GlobalColor.transparent)

        self.setIcon(QIcon(pixmap))

    def _restore_icon(self) -> None:
        self.setIcon(self._original_icon)

    def _spinner_position_condition(self) -> QPoint:
        return bool(self.text())

    def _spinner_position_strategy(self, size: QSize) -> QPoint:
        rect = self._calc_icon_rect()

        return QPoint(
            rect.left() + (rect.width() - size.width()) // 2,
            rect.top() + (rect.height() - size.height()) // 2,
        )

    def _calc_icon_rect(self) -> QRect:
        option = QStyleOptionButton()
        self.initStyleOption(option)

        contents = self.style().subElementRect(QStyle.SubElement.SE_PushButtonContents, option, self)

        icon_size = self.iconSize()
        text_width = self.fontMetrics().horizontalAdvance(self.text())
        gap = 8 if self.text() else 0

        total_width = icon_size.width() + gap + text_width
        left = contents.left() + (contents.width() - total_width) // 2
        top = contents.top() + (contents.height() - icon_size.height()) // 2

        return QRect(QPoint(left, top), icon_size)
