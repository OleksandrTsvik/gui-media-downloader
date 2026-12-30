from PySide6.QtCore import Signal
from PySide6.QtWidgets import QComboBox

from models import MediaFormat
from settings import FALLBACK_VIDEO_QUALITIES, QUALITY_VIDEO_BADGES


class VideoQualityComboBox(QComboBox):
    visibilityChanged = Signal(bool)

    def __init__(self, parent=None):
        super().__init__(parent)

    def value(self) -> str | None:
        if self.currentIndex() == 0:
            return None

        return self.currentData()

    def update_options(self, formats: list[MediaFormat]) -> None:
        self.clear()

        available_qualities = {format.video_quality for format in formats if format.video_quality}
        qualities = sorted(available_qualities or FALLBACK_VIDEO_QUALITIES or (), reverse=True)

        self.visibilityChanged.emit(bool(qualities))

        for quality in qualities:
            badge = next((name for min_quality, name in QUALITY_VIDEO_BADGES if quality >= min_quality), None)
            label = f"{quality}p ({badge})" if badge else f"{quality}p"

            self.addItem(label, quality)
