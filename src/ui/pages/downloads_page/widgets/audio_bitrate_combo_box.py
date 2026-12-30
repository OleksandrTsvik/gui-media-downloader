from PySide6.QtCore import Signal
from PySide6.QtWidgets import QComboBox

from models import MediaFormat
from settings import DEFAULT_AUDIO_BITRATES


class AudioBitrateComboBox(QComboBox):
    visibilityChanged = Signal(bool)

    def __init__(self, parent=None):
        super().__init__(parent)

    def value(self) -> str:
        return self.currentData()

    def update_options(self, formats: list[MediaFormat]) -> None:
        self.clear()

        available_bitrates = {format.audio_bitrate for format in formats if format.audio_bitrate}
        bitrates = sorted(available_bitrates.union(DEFAULT_AUDIO_BITRATES), reverse=True)

        self.visibilityChanged.emit(bool(bitrates))

        self.addItem("Auto", 0)

        for quality in bitrates:
            label = f"{quality} kbps"
            self.addItem(label, quality)
