from abc import ABC
from dataclasses import dataclass


@dataclass(frozen=True)
class MediaFormat:
    video_quality: int | None
    video_codec: str | None
    audio_bitrate: int | None
    audio_codec: str | None
    total_bitrate: float | None
    extension: str | None
    filesize: int | None

    def is_video(self) -> bool:
        return bool(self.video_codec)

    def is_audio(self) -> bool:
        return not self.is_video() and bool(self.audio_codec)


@dataclass(frozen=True)
class MediaEntry(ABC):
    url: str
    title: str | None
    channel: str | None
    thumbnail: str | None
    duration: int | None
    view_count: int | None
    like_count: int | None
    upload_date: str | None


@dataclass(frozen=True)
class PlaylistMediaEntry(MediaEntry):
    index: int

    def is_available(self) -> bool:
        return bool(self.title and self.duration and self.channel)


@dataclass(frozen=True)
class MediaInfo(MediaEntry):
    original_info: dict | None

    formats: list[MediaFormat]
    playlist: list[PlaylistMediaEntry] | None

    def get_video_formats(self) -> list[MediaFormat]:
        return [format for format in self.formats if format.is_video()]

    def get_audio_formats(self) -> list[MediaFormat]:
        return [format for format in self.formats if format.is_audio()]

    def get_video_codecs(self) -> list[MediaFormat]:
        return {self._base_codec(format.video_codec) for format in self.get_video_formats() if format.video_codec}

    def get_audio_codecs(self) -> list[MediaFormat]:
        return {self._base_codec(format.audio_codec) for format in self.get_audio_formats() if format.audio_codec}

    def _base_codec(self, codec: str) -> str:
        return codec.split(".", 1)[0]

    def is_playlist(self) -> bool:
        return bool(self.playlist)
