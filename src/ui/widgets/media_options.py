import os

from PySide6.QtCore import Signal
from PySide6.QtWidgets import QComboBox, QFileDialog, QFrame, QPushButton, QVBoxLayout

from ui.icons import QIcons

from .flow_layout import FlowLayout
from .segmented import Segmented


class MediaOptions(QFrame):
    settings_changed = Signal(dict)

    def __init__(self, parent=None):
        super().__init__(parent)

        self._media_info = None

        self.setObjectName("media-options")

        self._init_ui()
        self._connect_signals()

    def _init_ui(self) -> None:
        self.hide()

        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(8, 8, 8, 8)
        main_layout.setSpacing(8)

        options_frame = QFrame()
        options_layout = FlowLayout(options_frame)
        options_layout.setSpacing(8)

        # Download type
        self.media_type_selector = Segmented(
            options=[
                {
                    "label": "Video",
                    "value": "video",
                    "icon": QIcons.VIDEO,
                },
                {
                    "label": "Audio",
                    "value": "audio",
                    "icon": QIcons.AUDIO,
                },
            ],
            default_value="video",
        )

        options_layout.addWidget(self.media_type_selector)

        # Video settings
        self.video_quality = QComboBox()

        self.video_quality.addItem("Best available", None)
        self.video_quality.addItem("2160p (4K)", 2160)
        self.video_quality.addItem("1440p (2K)", 1440)
        self.video_quality.addItem("1080p (Full HD)", 1080)
        self.video_quality.addItem("720p (HD)", 720)
        self.video_quality.addItem("480p", 480)
        self.video_quality.addItem("360p", 360)

        self.video_format = QComboBox()

        self.video_format.addItem("MP4", "mp4")
        self.video_format.addItem("MKV", "mkv")
        self.video_format.addItem("WebM", "webm")

        options_layout.addWidget(self.video_quality)
        options_layout.addWidget(self.video_format)

        # Audio settings
        self.audio_format = QComboBox()

        self.audio_format.addItem("MP3", "mp3")
        self.audio_format.addItem("M4A", "m4a")
        self.audio_format.addItem("Opus", "opus")
        self.audio_format.addItem("WAV", "wav")

        self.audio_quality = QComboBox()

        self.audio_quality.addItem("320 kbps", "320")
        self.audio_quality.addItem("256 kbps", "256")
        self.audio_quality.addItem("192 kbps", "192")
        self.audio_quality.addItem("128 kbps", "128")
        self.audio_quality.addItem("96 kbps", "96")

        options_layout.addWidget(self.audio_format)
        options_layout.addWidget(self.audio_quality)

        # Codec settings
        self.video_codec = QComboBox()
        self.video_codec.addItem("Auto", None)

        self.audio_codec = QComboBox()
        self.audio_codec.addItem("Auto", None)

        options_layout.addWidget(self.video_codec)
        options_layout.addWidget(self.audio_codec)

        # Save location
        self.path_button = QPushButton(os.path.join(os.path.expanduser("~"), "Downloads"))
        self.path_button.setObjectName("media-options__path-button")
        self.path_button.setIcon(QIcons.FOLDER_OPEN)

        options_layout.addWidget(self.path_button)

        main_layout.addWidget(options_frame)
        # main_layout.addWidget(self.path_button)
        # main_layout.addStretch()

    def _connect_signals(self):
        self.media_type_selector.valueChanged.connect(self._update_mode)

        self.audio_format.currentIndexChanged.connect(self._update_audio_quality)

        self.path_button.clicked.connect(self._browse_folder)

        self.video_quality.currentIndexChanged.connect(self._emit_settings)
        self.video_format.currentIndexChanged.connect(self._emit_settings)
        self.audio_format.currentIndexChanged.connect(self._emit_settings)
        self.audio_quality.currentIndexChanged.connect(self._emit_settings)

        self.video_codec.currentIndexChanged.connect(self._emit_settings)
        self.audio_codec.currentIndexChanged.connect(self._emit_settings)

    def _update_mode(self):
        is_video = self.media_type_selector.current_value() == "video"

        # self.video_settings.setVisible(is_video)
        # self.audio_settings.setVisible(not is_video)

        self.video_codec.setEnabled(is_video)

        self._emit_settings()

    def _update_audio_quality(self):
        is_wav = self.audio_format.currentData() == "wav"

        self.audio_quality.setEnabled(not is_wav)

        self._emit_settings()

    def _browse_folder(self):
        folder = QFileDialog.getExistingDirectory(self, "Select download folder", self.path_button.text())

        if folder:
            self.path_button.setText(folder)

    def _emit_settings(self, *args):
        self.settings_changed.emit(self.get_settings())

    def get_settings(self):
        is_video = self.media_type_selector.current_value() == "video"

        return {
            "media_type": "video" if is_video else "audio",
            "video": {
                "quality": self.video_quality.currentData(),
                "format": self.video_format.currentData(),
                "codec": self.video_codec.currentData(),
            },
            "audio": {
                "format": self.audio_format.currentData(),
                "quality": (self.audio_quality.currentData() if self.audio_format.currentData() != "wav" else "best"),
                "codec": self.audio_codec.currentData(),
            },
            "output_path": self.path_button.text().strip(),
        }

    def get_ydl_options(self):
        settings = self.get_settings()

        output_path = settings["output_path"]
        filename = settings["filename"]

        options = {
            "outtmpl": os.path.join(output_path, filename + ".%(ext)s"),
            "noplaylist": True,
        }

        if settings["media_type"] == "video":
            video = settings["video"]
            audio = settings["audio"]

            quality = video["quality"]
            video_format = video["format"]

            video_codec = video["codec"]
            audio_codec = audio["codec"]

            # Video codec filter
            video_filter = f"[vcodec^={video_codec}]" if video_codec else ""

            # Audio codec filter
            audio_filter = f"[acodec^={audio_codec}]" if audio_codec else ""

            # Resolution filter
            quality_filter = f"[height<={quality}]" if quality else ""

            options["format"] = (
                f"bestvideo{quality_filter}{video_filter}+bestaudio{audio_filter}/best{quality_filter}{video_filter}"
            )

            options["merge_output_format"] = video_format

        else:
            audio = settings["audio"]

            audio_format = audio["format"]
            audio_quality = audio["quality"]
            audio_codec = audio["codec"]

            codec_filter = f"[acodec^={audio_codec}]" if audio_codec else ""

            options["format"] = f"bestaudio{codec_filter}"

            options["postprocessors"] = [
                {
                    "key": "FFmpegExtractAudio",
                    "preferredcodec": audio_format,
                    "preferredquality": audio_quality,
                }
            ]

        return options

    def set_media_info(self, info: dict):
        self._media_info = info

        formats = info.get("formats", [])

        video_formats = [f for f in formats if f.get("vcodec") not in (None, "none")]

        audio_formats = [f for f in formats if f.get("acodec") not in (None, "none")]

        self._has_video = bool(video_formats)
        self._has_audio = bool(audio_formats)

        if not self._has_video and not self._has_audio:
            self.hide()
            return

        self._update_video_qualities(video_formats)

        # Відображаємо лише доступні типи медіа
        # self.video_radio.setVisible(self._has_video)
        # self.audio_radio.setVisible(self._has_audio)

        # if self._has_video:
        #     self.video_radio.setChecked(True)
        # else:
        #     self.audio_radio.setChecked(True)

        self.show()
        self._update_mode()

    def _update_video_qualities(self, formats: list):
        heights = sorted({f["height"] for f in formats if f.get("height") is not None}, reverse=True)

        self.video_quality.clear()
        self.video_quality.addItem("Best available", None)

        for height in heights:
            if height >= 2160:
                label = f"{height}p (4K)"
            elif height >= 1440:
                label = f"{height}p (2K)"
            elif height >= 1080:
                label = f"{height}p (Full HD)"
            elif height >= 720:
                label = f"{height}p (HD)"
            else:
                label = f"{height}p"

            self.video_quality.addItem(label, height)

    def set_available_codecs(self, info: dict):
        formats = info.get("formats") or []

        video_codecs = set()
        audio_codecs = set()

        for fmt in formats:
            vcodec = fmt.get("vcodec")
            acodec = fmt.get("acodec")

            if vcodec and vcodec != "none":
                video_codecs.add(vcodec.split(".")[0])

            if acodec and acodec != "none":
                audio_codecs.add(acodec.split(".")[0])

        self._populate_codec_combo(self.video_codec, video_codecs)

        self._populate_codec_combo(self.audio_codec, audio_codecs)

    def _populate_codec_combo(self, combo: QComboBox, codecs: set):
        current_codec = combo.currentData()

        combo.blockSignals(True)
        combo.clear()

        combo.addItem("Auto", None)

        for codec in sorted(codecs):
            combo.addItem(codec.upper(), codec)

        index = combo.findData(current_codec)

        if index >= 0:
            combo.setCurrentIndex(index)
        else:
            combo.setCurrentIndex(0)

        combo.blockSignals(False)
