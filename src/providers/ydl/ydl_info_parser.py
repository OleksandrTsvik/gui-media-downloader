from datetime import datetime

from models import MediaFormat, MediaInfo, PlaylistMediaEntry
from utils import estimate_file_size, parse_int


class YdlInfoParser:
    @classmethod
    def parse(cls, info: dict) -> MediaInfo | None:
        if not info:
            return None

        return MediaInfo(
            original_info=info,
            url=cls._parse_url(info),
            title=cls._parse_title(info),
            channel=cls._parse_channel(info),
            thumbnail=cls._parse_thumbnail(info),
            duration=cls._parse_duration(info),
            view_count=cls._parse_view_count(info),
            like_count=cls._parse_like_count(info),
            upload_date=cls._parse_upload_date(info),
            formats=cls._parse_formats(info),
            playlist=cls._parse_playlist(info),
        )

    @staticmethod
    def _parse_url(info: dict) -> str:
        return info.get("original_url") or info.get("webpage_url") or info.get("url")

    @staticmethod
    def _parse_title(info: dict) -> str | None:
        return info.get("title") or info.get("fulltitle")

    @staticmethod
    def _parse_channel(info: dict) -> str | None:
        return info.get("channel") or info.get("uploader")

    @staticmethod
    def _parse_thumbnail(info: dict) -> str | None:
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

    @staticmethod
    def _parse_duration(info: dict) -> int | None:
        return info.get("duration")

    @staticmethod
    def _parse_view_count(info: dict) -> int | None:
        return info.get("view_count")

    @staticmethod
    def _parse_like_count(info: dict) -> int | None:
        return info.get("like_count")

    @staticmethod
    def _parse_upload_date(info: dict) -> str | None:
        if upload_date := info.get("upload_date"):
            return datetime.strptime(upload_date, "%Y%m%d").strftime("%d.%m.%Y")

        return None

    @classmethod
    def _parse_formats(cls, info: dict) -> list[MediaFormat]:
        if formats := info.get("formats"):
            return [cls.parse_format(info, format) for format in formats]

        return []

    @classmethod
    def parse_format(cls, info: dict, format: dict) -> MediaFormat:
        return MediaFormat(
            video_quality=cls._parse_video_quality(format),
            video_codec=cls._parse_video_codec(format),
            audio_bitrate=cls._parse_audio_bitrate(format),
            audio_codec=cls._parse_audio_codec(format),
            total_bitrate=format.get("tbr"),
            extension=format.get("ext"),
            filesize=cls._parse_filesize(info, format),
        )

    @staticmethod
    def _parse_video_quality(format: dict) -> int | None:
        height = parse_int(format.get("height"))
        width = parse_int(format.get("width"))

        return min(height, width)

    @classmethod
    def _parse_video_codec(cls, format: dict) -> str | None:
        return cls._empty_to_none(format.get("vcodec"))

    @classmethod
    def _parse_audio_bitrate(cls, format: dict) -> int | None:
        bitrate = format.get("abr")

        if not bitrate and not cls._parse_video_codec(format) and cls._parse_audio_codec(format):
            bitrate = format.get("tbr")

        return round(bitrate) if bitrate else None

    @classmethod
    def _parse_audio_codec(cls, format: dict) -> str | None:
        return cls._empty_to_none(format.get("acodec"))

    @staticmethod
    def _parse_filesize(info: dict, format: dict) -> int | None:
        if filesize := parse_int(format.get("filesize") or format.get("filesize_approx"), None):
            return filesize

        duration = info.get("duration")
        bitrate = format.get("tbr") or format.get("abr")

        if duration and bitrate:
            return estimate_file_size(duration, bitrate)

        return None

    @classmethod
    def _parse_playlist(cls, info: dict) -> list[PlaylistMediaEntry] | None:
        if entries := info.get("entries"):
            return [
                playlist_entry
                for index, entry in enumerate(entries)
                if (playlist_entry := cls._parse_media_playlist_entry(entry, index)) and playlist_entry.is_available()
            ]

        return None

    @classmethod
    def _parse_media_playlist_entry(cls, entry: dict, index: int) -> PlaylistMediaEntry:
        return PlaylistMediaEntry(
            index=index,
            url=cls._parse_url(entry),
            title=cls._parse_title(entry),
            channel=cls._parse_channel(entry),
            thumbnail=cls._parse_thumbnail(entry),
            duration=cls._parse_duration(entry),
            view_count=cls._parse_view_count(entry),
            like_count=cls._parse_like_count(entry),
            upload_date=cls._parse_upload_date(entry),
        )

    @staticmethod
    def _empty_to_none(value: str | None) -> str | None:
        if value is None or value.strip().lower() in ("", "none"):
            return None

        return value
