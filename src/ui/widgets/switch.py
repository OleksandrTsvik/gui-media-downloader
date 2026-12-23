from PySide6.QtCore import Property, QEasingCurve, QPoint, QPropertyAnimation, QRect, Qt
from PySide6.QtGui import QColor, QPainter, QPaintEvent
from PySide6.QtWidgets import QCheckBox, QSizePolicy


class Switch(QCheckBox):
    TRACK_WIDTH = 56
    TRACK_HEIGHT = 24

    THUMB_MARGIN = 3
    THUMB_SIZE = TRACK_HEIGHT - 2 * THUMB_MARGIN

    ANIMATION_DURATION = 180

    def __init__(
        self,
        checked_track_color: QColor | str = "#8b5cf6",
        track_color: QColor | str = "#211b2d",
        thumb_color: QColor | str = "#f4f0fa",
        parent=None,
    ):
        super().__init__(parent)

        self._checked_track_color = QColor(checked_track_color)
        self._track_color = QColor(track_color)
        self._thumb_color = QColor(thumb_color)

        self._init_widget()
        self._init_animation()
        self._init_events()

    def _init_widget(self) -> None:
        self.setObjectName("switch")
        self.setCursor(Qt.CursorShape.PointingHandCursor)
        self.setSizePolicy(QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Fixed)
        self.setTristate(False)
        self.setFixedSize(self.TRACK_WIDTH, self.TRACK_HEIGHT)

    def _init_animation(self) -> None:
        self._thumb_position = self.THUMB_MARGIN

        self._animation = QPropertyAnimation(self, b"thumb_position", self)
        self._animation.setDuration(self.ANIMATION_DURATION)
        self._animation.setEasingCurve(QEasingCurve.Type.InOutCubic)

    def _init_events(self) -> None:
        self.toggled.connect(self._on_toggled)

    def _on_toggled(self, checked: bool) -> None:
        self._animation.stop()

        if checked:
            self._animation.setEndValue(self.width() - (self.THUMB_SIZE + self.THUMB_MARGIN))
        else:
            self._animation.setEndValue(self.THUMB_MARGIN)

        self._animation.start()

    @Property(float)
    def thumb_position(self) -> float:
        return self._thumb_position

    @thumb_position.setter
    def thumb_position(self, pos: float) -> None:
        self._thumb_position = pos
        self.update()

    def hitButton(self, pos: QPoint) -> bool:
        return self.contentsRect().contains(pos)

    def paintEvent(self, _: QPaintEvent) -> None:
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)

        painter.setPen(Qt.PenStyle.NoPen)

        rect = QRect(0, 0, self.width(), self.height())

        track_color = self._checked_track_color if self.isChecked() else self._track_color
        thumb_color = self._thumb_color

        painter.setBrush(track_color)
        painter.drawRoundedRect(0, 0, rect.width(), self.height(), self.height() / 2, self.height() / 2)

        painter.setBrush(thumb_color)
        painter.drawEllipse(self._thumb_position, self.THUMB_MARGIN, self.THUMB_SIZE, self.THUMB_SIZE)

        painter.end()
