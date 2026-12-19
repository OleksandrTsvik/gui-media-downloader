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
class MediaPlaylistEntry:
    url: str
    title: str | None
    channel: str | None
    thumbnail: str | None
    duration: int | None
    view_count: int | None


@dataclass(frozen=True)
class MediaInfo:
    original_info: dict | None

    url: str
    title: str | None
    channel: str | None
    thumbnail: str | None
    duration: int | None
    view_count: int | None
    like_count: int | None
    upload_date: str | None
    formats: list[MediaFormat]
    playlist: list[MediaPlaylistEntry] | None

    def get_video_formats(self) -> list[MediaFormat]:
        return [format for format in self.formats if format.is_video()]

    def get_audio_formats(self) -> list[MediaFormat]:
        return [format for format in self.formats if format.is_audio()]
