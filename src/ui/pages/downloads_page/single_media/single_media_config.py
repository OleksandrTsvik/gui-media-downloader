from models import MediaAudioOptions, MediaInfo, MediaOptions, MediaType, MediaVideoOptions
from providers import YdlMediaSizeEstimator
from settings import (
    DEFAULT_AUDIO_EXTENSIONS,
    DEFAULT_VIDEO_EXTENSIONS,
    FALLBACK_AUDIO_CODECS,
    FALLBACK_VIDEO_CODECS,
    PINNED_AUDIO_EXTENSIONS,
    PINNED_VIDEO_EXTENSIONS,
)
from utils import one

from ..widgets.audio_bitrate_combo_box import AudioBitrateComboBox
from ..widgets.base_media_config import BaseMediaConfig
from ..widgets.codec_combo_box import CodecComboBox
from ..widgets.config_element import ConfigElement
from ..widgets.extension_combo_box import ExtensionComboBox
from ..widgets.filesize_label import FilesizeLabel
from ..widgets.media_type_segmented import MediaTypeSegmented
from ..widgets.video_quality_combo_box import VideoQualityComboBox


class SingleMediaConfig(BaseMediaConfig):
    def __init__(self, info: MediaInfo, parent=None):
        super().__init__(info, parent)

    def _init_ui(self) -> None:
        super()._init_ui()

        self._media_type = ConfigElement(MediaTypeSegmented(), "Type")

        self._video_quality = ConfigElement(VideoQualityComboBox(), "quality")
        self._video_extension = ConfigElement(ExtensionComboBox(), "ext")
        self._video_codec = ConfigElement(CodecComboBox(), "vcodec")

        self._audio_bitrate = ConfigElement(AudioBitrateComboBox(), "bitrate")
        self._audio_extension = ConfigElement(ExtensionComboBox(), "ext")
        self._audio_codec = ConfigElement(CodecComboBox(), "acodec")

        self._filesize = ConfigElement(FilesizeLabel(), "Estimated size")

        self.add(self._media_type)

        self.add(self._video_quality)
        self.add(self._video_extension)
        self.add(self._video_codec)

        self.add(self._audio_bitrate)
        self.add(self._audio_extension)
        self.add(self._audio_codec)

        self.add(self._output_dir)
        self.add(self._filesize)

    def _init_events(self) -> None:
        super()._init_events()

        self._media_type.element.changed.connect(self._on_media_type_changed)

        self._video_quality.element.currentIndexChanged.connect(self._emit_changed)
        self._video_extension.element.currentIndexChanged.connect(self._emit_changed)
        self._video_codec.element.currentIndexChanged.connect(self._emit_changed)

        self._audio_bitrate.element.currentIndexChanged.connect(self._emit_changed)
        self._audio_extension.element.currentIndexChanged.connect(self._emit_changed)
        self._audio_codec.element.currentIndexChanged.connect(self._emit_changed)

        self._output_dir.element.changed.connect(self._emit_changed)

    def _on_media_type_changed(self, media_type: MediaType) -> None:
        self._update_visibility_for_media_type(media_type)
        self._emit_changed()

    def _update_visibility_for_media_type(self, media_type: MediaType) -> None:
        match media_type:
            case MediaType.VIDEO:
                self._video_quality.show()
                self._video_extension.show()
                self._video_codec.show()

                self._audio_bitrate.hide()
                self._audio_extension.hide()
                self._audio_codec.show()
            case MediaType.AUDIO:
                self._video_quality.hide()
                self._video_extension.hide()
                self._video_codec.hide()

                self._audio_bitrate.show()
                self._audio_extension.show()
                self._audio_codec.show()

    def _emit_changed(self) -> None:
        super()._emit_changed()

        self._update_filesize()

    def value(self) -> MediaOptions:
        media_type = self._media_type.element.value()
        output_dir = self.get_output_dir()

        video_options = MediaVideoOptions(
            quality=self._video_quality.element.value(),
            extension=self._video_extension.element.value(),
            codec=self._video_codec.element.value(),
        )

        audio_options = MediaAudioOptions(
            bitrate=self._audio_bitrate.element.value(),
            extension=self._audio_extension.element.value(),
            codec=self._audio_codec.element.value(),
        )

        return MediaOptions(media_type, output_dir, video_options, audio_options)

    def update_from(self, info: MediaInfo) -> None:
        if not info:
            self.hide()
            return

        video_formats = info.get_video_formats()
        audio_formats = info.get_audio_formats()

        has_video = bool(video_formats)
        has_audio = bool(audio_formats)

        if not has_video and not has_audio:
            self.hide()
            return

        self._media_size_estimator = YdlMediaSizeEstimator(info)

        if one([has_video, has_audio]):
            self._media_type.hide()

        media_type = MediaType.VIDEO if has_video else MediaType.AUDIO

        self._video_quality.element.update_options(video_formats)
        self._video_extension.element.update_options(video_formats, DEFAULT_VIDEO_EXTENSIONS, PINNED_VIDEO_EXTENSIONS)
        self._video_codec.element.update_options(info.get_video_codecs() or FALLBACK_VIDEO_CODECS)

        self._audio_bitrate.element.update_options(audio_formats)
        self._audio_extension.element.update_options(audio_formats, DEFAULT_AUDIO_EXTENSIONS, PINNED_AUDIO_EXTENSIONS)
        self._audio_codec.element.update_options(info.get_audio_codecs() or FALLBACK_AUDIO_CODECS)

        self._media_type.element.set_value(media_type)

        self.show()

    def _update_filesize(self) -> None:
        if self._media_size_estimator:
            filesize = self._media_size_estimator.estimate(self.value())
            self._filesize.element.set_value(filesize)
