from typing import Callable

from PySide6.QtCore import QEvent, QObject, QPoint, QRectF, QSize, Qt, QTimer
from PySide6.QtGui import QColor, QPainter, QPaintEvent, QPen
from PySide6.QtWidgets import QWidget


class Spinner(QWidget):
    def __init__(
        self,
        parent: QWidget,
        color: QColor | Qt.GlobalColor | str = Qt.GlobalColor.white,
        size: int = 16,
        thickness: float = 1.5,
        interval: int = 30,
        step: int = 12,
        arc_length: int = 270,
        position_condition: Callable[[], bool] | None = None,
        position_strategy: Callable[[QSize], QPoint] | None = None,
    ):
        super().__init__(parent)

        self._color = QColor(color)
        self._size = size
        self._thickness = thickness
        self._interval = interval
        self._step = step
        self._arc_length = arc_length
        self._angle = 0
        self._position_condition = position_condition
        self._position_strategy = position_strategy

        self._init_state()
        self._init_ui()
        self._init_events(parent)

    def _init_state(self):
        self._timer = QTimer(self)
        self._timer.setInterval(self._interval)
        self._timer.timeout.connect(self._rotate)

    def _init_ui(self) -> None:
        self.setAttribute(Qt.WidgetAttribute.WA_TransparentForMouseEvents)
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)
        self.setFixedSize(self._size, self._size)
        self.hide()

        self.reposition()

    def _init_events(self, parent: QWidget) -> None:
        parent.installEventFilter(self)

    def start(self) -> None:
        self.reposition()
        self.show()
        self.raise_()
        self._timer.start()

    def stop(self) -> None:
        self._timer.stop()
        self._angle = 0
        self.hide()

    def _rotate(self) -> None:
        self._angle = (self._angle + self._step) % 360
        self.update()

    def reposition(self) -> None:
        self.move(self._resolve_position())

    def _resolve_position(self) -> QPoint:
        if self._use_custom_position():
            return self._position_strategy(self.size())

        return self._position_center()

    def _use_custom_position(self) -> bool:
        if self._position_strategy is None:
            return False

        if self._position_condition is None:
            return True

        return self._position_condition()

    def _position_center(self) -> QPoint | None:
        parent = self.parentWidget()

        if parent is None:
            return

        return QPoint(
            (parent.width() - self.width()) // 2,
            (parent.height() - self.height()) // 2,
        )

    def eventFilter(self, obj: QObject, event: QEvent) -> bool:
        if obj is self.parentWidget() and event.type() == QEvent.Type.Resize:
            self.reposition()

        return False

    def paintEvent(self, _: QPaintEvent) -> None:
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)

        pen = QPen(self._color, self._thickness, Qt.PenStyle.SolidLine, Qt.PenCapStyle.RoundCap)
        painter.setPen(pen)

        half = self._thickness / 2
        rect = QRectF(half, half, self.width() - self._thickness, self.height() - self._thickness)
        painter.drawArc(rect, self._angle * 16, self._arc_length * 16)

        painter.end()
