from dataclasses import dataclass

from .media_type import MediaType


@dataclass(frozen=True)
class MediaVideoOptions:
    quality: int | None
    extension: str
    codec: str | None


@dataclass(frozen=True)
class MediaAudioOptions:
    bitrate: int
    extension: str
    codec: str | None


@dataclass(frozen=True)
class MediaOptions:
    original_url: str
    media_type: MediaType
    output_dir: str
    video: MediaVideoOptions | None
    audio: MediaAudioOptions | None
