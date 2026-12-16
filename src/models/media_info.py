from dataclasses import dataclass


@dataclass(frozen=True)
class MediaFormat:
    height: int | None
    width: int | None
    video_codec: str | None
    audio_codec: str | None
    audio_bitrate: float | None
    total_bitrate: float | None
    extension: str | None


@dataclass(frozen=True)
class MediaPlaylistEntry:
    url: str
    title: str | None
    channel: str | None
    thumbnail: str | None
    duration_string: str | None
    view_count: int | None


@dataclass(frozen=True)
class MediaInfo:
    url: str
    title: str | None
    channel: str | None
    thumbnail: str | None
    duration_string: str | None
    view_count: int | None
    like_count: int | None
    upload_date: str | None
    formats: list[MediaFormat]
    playlist: list[MediaPlaylistEntry] | None
