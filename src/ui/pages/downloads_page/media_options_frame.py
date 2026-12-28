from PySide6.QtCore import Qt, Signal
from PySide6.QtWidgets import (
    QComboBox,
    QFileDialog,
    QFrame,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QSpinBox,
    QVBoxLayout,
    QWidget,
)

from models import MediaAudioOptions, MediaFormat, MediaInfo, MediaOptions, MediaType, MediaVideoOptions
from providers import YdlUtils
from settings import settings
from ui import QIcons
from ui.widgets import Button, FlowLayout, Segmented, SegmentedOption
from utils import humanize_bytes, one


QUALITY_BADGES = (
    (4320, "8K"),
    (2160, "4K"),
    (1440, "2K"),
    (1080, "Full HD"),
    (720, "HD"),
)

FALLBACK_VIDEO_QUALITIES = [144, 240, 360, 480, 720, 1080, 1440, 2160, 4320]
DEFAULT_VIDEO_EXTENSIONS = ["avi", "flv", "mkv", "mov", "mp4", "webm"]
PINNED_VIDEO_EXTENSIONS = [("MP4", "mp4")]
FALLBACK_VIDEO_CODECS = ["av01", "vp9", "h265", "h264", "vp8", "h263", "theora"]
FALLBACK_VIDEO_QUALITY = 720

DEFAULT_AUDIO_BITRATES = [32, 40, 48, 56, 64, 80, 96, 112, 128, 160, 192, 224, 256, 320]
DEFAULT_AUDIO_EXTENSIONS = ["aac", "alac", "flac", "m4a", "mp3", "opus", "vorbis", "wav"]
PINNED_AUDIO_EXTENSIONS = [("Auto", "best"), ("MP3", "mp3")]
FALLBACK_AUDIO_CODECS = ["flac", "alac", "wav", "aiff", "opus", "vorbis", "aac", "mp4a", "mp3", "ac4", "eac3", "ac3", "dts"]
FALLBACK_AUDIO_BITRATE = 256


class MediaOptionsFrame(QFrame):
    info: MediaInfo

    optionsChanged = Signal(object)
    playlistRangeChanged = Signal(bool, int, int)

    def __init__(self, info: MediaInfo, parent=None):
        super().__init__(parent)

        self._init_widget()
        self._init_ui()
        self._init_events()
        self._init_cursor_pointers()

        self.set_info(info)

    def _init_widget(self) -> None:
        self.setObjectName("media-options")
        self.hide()

    def _init_ui(self) -> None:
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(8, 8, 8, 8)
        main_layout.setSpacing(8)

        options_frame = QFrame()
        options_layout = FlowLayout(options_frame)
        options_layout.setSpacing(8)

        self._media_type_selector = self._create_media_type_selector()

        self._video_quality = QComboBox()
        self._video_extension = QComboBox()
        self._video_codec = QComboBox()

        self._audio_bitrate = QComboBox()
        self._audio_extension = QComboBox()
        self._audio_codec = QComboBox()

        self._playlist_range = self._create_playlist_range()
        self._selected_playlist_range = self._create_selected_playlist_range()
        self._browse_button = self._create_browse_button()
        self._filesize = self._create_filesize()

        self._media_type_selector_container = self._create_option_container(self._media_type_selector, "Type")

        self._video_quality_container = self._create_option_container(self._video_quality, "quality")
        self._video_extension_container = self._create_option_container(self._video_extension, "ext")
        self._video_codec_container = self._create_option_container(self._video_codec, "vcodec")

        self._audio_bitrate_container = self._create_option_container(self._audio_bitrate, "bitrate")
        self._audio_extension_container = self._create_option_container(self._audio_extension, "ext")
        self._audio_codec_container = self._create_option_container(self._audio_codec, "acodec")

        self._playlist_range_container = self._create_option_container(self._playlist_range, "Playlist range")
        self._selected_playlist_range_container = self._create_option_container(self._selected_playlist_range, "Selected")
        self._browse_button_container = self._create_option_container(self._browse_button, "Save to")
        self._filesize_container = self._create_option_container(self._filesize, "Estimated size")

        options_layout.addWidget(self._media_type_selector_container)

        options_layout.addWidget(self._video_quality_container)
        options_layout.addWidget(self._video_extension_container)
        options_layout.addWidget(self._video_codec_container)

        options_layout.addWidget(self._audio_bitrate_container)
        options_layout.addWidget(self._audio_extension_container)
        options_layout.addWidget(self._audio_codec_container)

        options_layout.addWidget(self._playlist_range_container)
        options_layout.addWidget(self._selected_playlist_range_container)
        options_layout.addWidget(self._browse_button_container)
        options_layout.addWidget(self._filesize_container)

        main_layout.addWidget(options_frame)

    def _create_media_type_selector(self) -> Segmented[MediaType]:
        return Segmented(
            options=[
                SegmentedOption(label="Video", value=MediaType.VIDEO, icon=QIcons.VIDEO),
                SegmentedOption(label="Audio", value=MediaType.AUDIO, icon=QIcons.AUDIO),
            ],
            default_value=MediaType.VIDEO,
        )

    def _create_playlist_range(self) -> QWidget:
        layout = QHBoxLayout()
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(5)

        self._playlist_range_start = QSpinBox()
        self._playlist_range_start.setObjectName("playlist_range__spinbox")
        self._playlist_range_start.lineEdit().setTextMargins(5, 0, 0, 0)

        self._playlist_range_stop = QSpinBox()
        self._playlist_range_stop.setObjectName("playlist_range__spinbox")
        self._playlist_range_stop.lineEdit().setTextMargins(5, 0, 0, 0)

        self._playlist_range_button = Button()
        self._playlist_range_button.setObjectName("playlist_range__button")
        self._playlist_range_button.setCheckable(True)
        self._playlist_range_button.setChecked(True)
        self._playlist_range_button.setCssClass("button--outlined", "button--icon")
        self._playlist_range_button.setIcon(QIcons.MINUS)

        layout.addWidget(self._playlist_range_start)
        layout.addWidget(QLabel("-"))
        layout.addWidget(self._playlist_range_stop)
        layout.addWidget(self._playlist_range_button)

        widget = QWidget()
        widget.setLayout(layout)

        return widget

    def _create_selected_playlist_range(self) -> QLabel:
        label = QLabel()
        label.setObjectName("media-options__text")

        return label

    def _create_browse_button(self) -> QPushButton:
        button = QPushButton(settings.default_output_dir)
        button.setObjectName("media-options__path-button")
        button.setIcon(QIcons.FOLDER)

        return button

    def _create_filesize(self) -> QLabel:
        label = QLabel()
        label.setObjectName("media-options__text")

        return label

    def _create_option_container(self, widget: QWidget, title: str) -> QWidget:
        layout = QVBoxLayout()
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(2)

        label = QLabel(title)
        label.setObjectName("media-options__option-title")

        layout.addWidget(label)
        layout.addWidget(widget)

        container = QWidget()
        container.setObjectName("media-options__option-container")

        container.setLayout(layout)

        return container

    def _init_events(self) -> None:
        self._media_type_selector.valueChanged.connect(self._on_media_type_changed)

        self._video_quality.currentIndexChanged.connect(self._emit_options_changed)
        self._video_extension.currentIndexChanged.connect(self._emit_options_changed)

        self._audio_bitrate.currentIndexChanged.connect(self._emit_options_changed)
        self._audio_extension.currentIndexChanged.connect(self._emit_options_changed)

        self._video_codec.currentIndexChanged.connect(self._emit_options_changed)
        self._audio_codec.currentIndexChanged.connect(self._emit_options_changed)

        self._playlist_range_button.toggled.connect(self._on_playlist_range_toggled)
        self._browse_button.clicked.connect(self._on_browse_button_clicked)

    def _init_cursor_pointers(self) -> None:
        for widget_type in (QPushButton, QComboBox):
            for widget in self.findChildren(widget_type):
                widget.setCursor(Qt.CursorShape.PointingHandCursor)

    def _on_media_type_changed(self) -> None:
        media_type = self._media_type_selector.current_value()

        self._update_visibility_for_media_type(media_type)
        self._emit_options_changed()

    def _update_visibility_for_media_type(self, media_type: MediaType) -> None:
        match media_type:
            case MediaType.VIDEO:
                self._video_quality_container.show()
                self._video_extension_container.show()
                self._video_codec_container.show()

                self._audio_bitrate_container.hide()
                self._audio_extension_container.hide()
                self._audio_codec_container.show()
            case MediaType.AUDIO:
                self._video_quality_container.hide()
                self._video_extension_container.hide()
                self._video_codec_container.hide()

                self._audio_bitrate_container.show()
                self._audio_extension_container.show()
                self._audio_codec_container.show()

    def _emit_options_changed(self) -> None:
        self.optionsChanged.emit(self.get_selected_options())
        self._update_filesize()

    def get_selected_options(self) -> MediaOptions:
        media_type = self._media_type_selector.current_value()
        output_dir = self.get_output_dir()

        video_options = MediaVideoOptions(
            quality=self._get_selected_video_quality(),
            extension=self._video_extension.currentData(),
            codec=self._get_selected_video_codec(),
        )

        audio_options = MediaAudioOptions(
            bitrate=self._audio_bitrate.currentData(),
            extension=self._audio_extension.currentData(),
            codec=self._get_selected_audio_codec(),
        )

        return MediaOptions(
            media_type=media_type,
            output_dir=output_dir,
            video=video_options,
            audio=audio_options,
        )

    def get_output_dir(self) -> str:
        return self._browse_button.text().strip()

    def _get_selected_video_quality(self) -> int | None:
        if self._video_quality.currentIndex() == 0:
            return None

        return self._video_quality.currentData()

    def _get_selected_video_codec(self) -> str | None:
        if self._video_codec.currentIndex() == 0:
            return None

        return self._video_codec.currentData()

    def _get_selected_audio_codec(self) -> str | None:
        if self._audio_codec.currentIndex() == 0:
            return None

        return self._audio_codec.currentData()

    def _on_playlist_range_toggled(self, checked: bool) -> None:
        self._playlist_range_button.setIcon(QIcons.MINUS if checked else QIcons.PLUS)

        start = self._playlist_range_start.value()
        stop = self._playlist_range_stop.value()

        self.playlistRangeChanged.emit(checked, min(start, stop), max(start, stop))

    def _on_browse_button_clicked(self) -> None:
        directory = QFileDialog.getExistingDirectory(
            self,
            "Select download folder",
            self._browse_button.text(),
        )

        if directory:
            self._browse_button.setText(directory)
            self._emit_options_changed()

    def set_info(self, info: MediaInfo) -> None:
        if not info:
            self.hide()
            return

        self.info = info

        video_formats = self.info.get_video_formats()
        audio_formats = self.info.get_audio_formats()

        is_playlist = self.info.is_playlist()
        has_video = bool(video_formats)
        has_audio = bool(audio_formats)

        if not is_playlist and not has_video and not has_audio:
            self.hide()
            return

        if not is_playlist and one([has_video, has_audio]):
            self._media_type_selector_container.hide()

        media_type = MediaType.VIDEO if has_video or is_playlist else MediaType.AUDIO

        self._media_type_selector.set_current_value(media_type)
        self._update_visibility_for_media_type(media_type)

        self._update_video_qualities(video_formats, FALLBACK_VIDEO_QUALITIES)
        self._update_extensions(
            self._video_extension,
            self._video_extension_container,
            video_formats,
            DEFAULT_VIDEO_EXTENSIONS,
            PINNED_VIDEO_EXTENSIONS,
        )
        self._update_video_codecs(video_formats)

        self._update_audio_bitrates(audio_formats, DEFAULT_AUDIO_BITRATES)
        self._update_extensions(
            self._audio_extension,
            self._audio_extension_container,
            audio_formats,
            DEFAULT_AUDIO_EXTENSIONS,
            PINNED_AUDIO_EXTENSIONS,
        )
        self._update_audio_codecs(audio_formats)

        self._update_playlist_range()

        self.show()

    def set_selected_playlist_range(self, selected_count: int, total: int) -> None:
        self._selected_playlist_range.setText(f"{selected_count} / {total}")

    def _update_video_qualities(self, formats: list[MediaFormat], fallback_qualities: list[int] | None = None) -> None:
        self._video_quality.clear()

        available_qualities = {format.video_quality for format in formats if format.video_quality}
        qualities = sorted(available_qualities or fallback_qualities or (), reverse=True)

        if not qualities:
            self._video_quality_container.hide()
            return

        for quality in qualities:
            badge = next((name for min_quality, name in QUALITY_BADGES if quality >= min_quality), None)
            label = f"{quality}p ({badge})" if badge else f"{quality}p"

            self._video_quality.addItem(label, quality)

    def _update_audio_bitrates(self, formats: list[MediaFormat], extra_bitrates: list[int] | None = None) -> None:
        self._audio_bitrate.clear()

        available_bitrates = {format.audio_bitrate for format in formats if format.audio_bitrate}
        bitrates = sorted(available_bitrates.union(extra_bitrates or ()), reverse=True)

        if not bitrates:
            self._audio_bitrate_container.hide()
            return

        self._audio_bitrate.addItem("Auto", 0)

        for quality in bitrates:
            label = f"{quality} kbps"
            self._audio_bitrate.addItem(label, quality)

    def _update_extensions(
        self,
        combo_box: QComboBox,
        container: QWidget,
        formats: list[MediaFormat],
        extra_extensions: list[str] | None = None,
        pinned_items: list[tuple[str, str]] | None = None,
    ) -> None:
        combo_box.clear()

        pinned_items = pinned_items or []
        pinned_extensions = {user_data for _, user_data in pinned_items}

        available_extensions = {format.extension for format in formats if format.extension}
        extensions = sorted(available_extensions.union(extra_extensions or ()) - pinned_extensions)

        if not extensions and not pinned_items:
            container.hide()
            return

        for text, user_data in pinned_items:
            combo_box.addItem(text, user_data)

        for extension in extensions:
            combo_box.addItem(extension.upper(), extension)

    def _update_video_codecs(self, formats: list[MediaFormat]) -> None:
        codecs = {self._base_codec(format.video_codec) for format in formats if format.video_codec}

        self._update_codecs(self._video_codec, self._video_codec_container, codecs or FALLBACK_VIDEO_CODECS)

    def _update_audio_codecs(self, formats: list[MediaFormat]) -> None:
        codecs = {self._base_codec(format.audio_codec) for format in formats if format.audio_codec}

        self._update_codecs(self._audio_codec, self._audio_codec_container, codecs or FALLBACK_AUDIO_CODECS)

    def _base_codec(self, codec: str) -> str:
        return codec.split(".", 1)[0]

    def _update_codecs(self, combo_box: QComboBox, container: QWidget, codecs: set[str]) -> None:
        combo_box.clear()

        if not codecs:
            container.hide()
            return

        combo_box.addItem("Auto", None)

        for codec in sorted(codecs):
            combo_box.addItem(codec.upper(), codec)

    def _update_filesize(self) -> None:
        if self.info.is_playlist():
            self._filesize_container.hide()
            return

        filesize = YdlUtils.estimate_filesize(self.info.original_info, self.get_selected_options())
        filesize_text = humanize_bytes(filesize)

        if filesize and filesize_text:
            self._filesize.setText(f"\u2248 {filesize_text}")
            self._filesize_container.show()
        else:
            self._filesize_container.hide()

    def _update_playlist_range(self) -> None:
        if not self.info.is_playlist():
            self._selected_playlist_range_container.hide()
            self._playlist_range_container.hide()
            return

        self._selected_playlist_range_container.show()
        self._playlist_range_container.show()

        total_entries = len(self.info.playlist)

        self._playlist_range_start.setRange(1, total_entries)
        self._playlist_range_stop.setRange(1, total_entries)

        self._playlist_range_stop.setValue(total_entries)
        self.set_selected_playlist_range(total_entries, total_entries)
