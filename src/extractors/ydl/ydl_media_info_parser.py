from datetime import datetime

from models import MediaFormat, MediaInfo, MediaPlaylistEntry
from utils import estimate_file_size, parse_int


class YdlMediaInfoParser:
    @classmethod
    def parse(cls, info: dict) -> MediaInfo:
        return MediaInfo(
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
    def _parse_duration(cls, info: dict) -> int | None:
        return info.get("duration")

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
            return [cls._parse_media_format(info, format) for format in formats]

        return []

    @classmethod
    def _parse_media_format(cls, info: dict, format: dict) -> MediaFormat:
        return MediaFormat(
            video_quality=cls._parse_video_quality(format),
            video_codec=cls._parse_video_codec(format),
            audio_bitrate=cls._parse_audio_bitrate(format),
            audio_codec=cls._parse_audio_codec(format),
            total_bitrate=format.get("tbr"),
            extension=format.get("ext"),
            filesize=cls._parse_filesize(info, format),
        )

    @classmethod
    def _parse_video_quality(cls, format: dict) -> int | None:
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

    @classmethod
    def _parse_filesize(cls, info: dict, format: dict) -> int | None:
        if filesize := parse_int(format.get("filesize") or format.get("filesize_approx"), None):
            return filesize

        duration = info.get("duration")
        bitrate = format.get("tbr") or format.get("abr")

        if duration and bitrate:
            return estimate_file_size(duration, bitrate)

        return None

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
            duration=cls._parse_duration(entry),
            view_count=cls._parse_view_count(entry),
        )

    @classmethod
    def _empty_to_none(cls, value: str | None) -> str | None:
        if value is None or value.strip().lower() in ("", "none"):
            return None

        return value
