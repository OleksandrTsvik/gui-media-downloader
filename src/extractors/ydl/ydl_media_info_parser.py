from datetime import datetime

from models import MediaFormat, MediaInfo, MediaPlaylistEntry
from utils import seconds_to_time


class YdlMediaInfoParser:
    @classmethod
    def parse(cls, info: dict) -> MediaInfo:
        return MediaInfo(
            url=cls._parse_url(info),
            title=cls._parse_title(info),
            channel=cls._parse_channel(info),
            thumbnail=cls._parse_thumbnail(info),
            duration_string=cls._parse_duration_string(info),
            view_count=cls._parse_view_count(info),
            like_count=cls._parse_like_count(info),
            upload_date=cls._parse_upload_date(info),
            formats=cls._parse_formats(info),
            playlist=cls._parse_playlist(info),
        )

    @classmethod
    def _parse_url(cls, info: dict) -> str:
        return info.get("original_url") or info.get("webpage_url") or info.get("url")

    @classmethod
    def _parse_title(cls, info: dict) -> str | None:
        return info.get("title") or info.get("fulltitle")

    @classmethod
    def _parse_channel(cls, info: dict) -> str | None:
        return info.get("channel") or info.get("uploader")

    @classmethod
    def _parse_thumbnail(cls, info: dict) -> str | None:
        if thumbnail := info.get("thumbnail"):
            return thumbnail

        thumbnails = info.get("thumbnails")

        if not isinstance(thumbnails, list):
            return None

        valid_thumbnails = [
            thumbnail for thumbnail in thumbnails if isinstance(thumbnail, dict) and isinstance(thumbnail.get("url"), str)
        ]

        if not valid_thumbnails:
            return None

        if best := max(valid_thumbnails, key=lambda thumbnail: thumbnail.get("width") or 0 * thumbnail.get("height") or 0):
            return best.get("url")

        return None

    @classmethod
    def _parse_duration_string(cls, info: dict) -> str | None:
        return seconds_to_time(info.get("duration"))

    @classmethod
    def _parse_view_count(cls, info: dict) -> int | None:
        return info.get("view_count")

    @classmethod
    def _parse_like_count(cls, info: dict) -> int | None:
        return info.get("like_count")

    @classmethod
    def _parse_upload_date(cls, info: dict) -> str | None:
        if upload_date := info.get("upload_date"):
            return datetime.strptime(upload_date, "%Y%m%d").strftime("%d.%m.%Y")

        return None

    @classmethod
    def _parse_formats(cls, info: dict) -> list[MediaFormat]:
        if formats := info.get("formats"):
            return [cls._parse_media_format(format) for format in formats]

        return []

    @classmethod
    def _parse_media_format(cls, format: dict) -> MediaFormat:
        return MediaFormat(
            height=format.get("height"),
            width=format.get("width"),
            video_codec=cls._empty_to_none(format.get("vcodec")),
            audio_codec=cls._empty_to_none(format.get("acodec")),
            audio_bitrate=format.get("abr"),
            total_bitrate=format.get("tbr"),
            extension=format.get("ext"),
        )

    @classmethod
    def _parse_playlist(cls, info: dict) -> list[MediaPlaylistEntry] | None:
        if entries := info.get("entries"):
            return [cls._parse_media_playlist_entry(entry) for entry in entries]

        return None

    @classmethod
    def _parse_media_playlist_entry(cls, entry: dict) -> MediaPlaylistEntry:
        return MediaPlaylistEntry(
            url=cls._parse_url(entry),
            title=cls._parse_title(entry),
            channel=cls._parse_channel(entry),
            thumbnail=cls._parse_thumbnail(entry),
            duration_string=cls._parse_duration_string(entry),
            view_count=cls._parse_view_count(entry),
        )

    @classmethod
    def _empty_to_none(cls, value: str | None) -> str | None:
        if value is None or value.strip().lower() in ("", "none"):
            return None

        return value
