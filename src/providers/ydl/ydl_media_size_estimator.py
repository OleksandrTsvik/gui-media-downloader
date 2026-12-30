import yt_dlp

from models import MediaFormat, MediaInfo, MediaOptions, MediaType

from .ydl_info_parser import YdlInfoParser
from .ydl_opts_builder import YdlOptsBuilder


class YdlMediaSizeEstimator:
    _info: MediaInfo

    def __init__(self, info: MediaInfo):
        self._info = info

    def estimate(self, options: MediaOptions) -> int:
        ydl_opts = YdlOptsBuilder.build_from_options(options)

        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            processed = ydl.process_ie_result(self._info.original_info, download=False)

        requested_formats = processed.get("requested_formats") or [processed]
        filesize = 0

        for requested_format in requested_formats:
            format = YdlInfoParser.parse_format(self._info.original_info, requested_format)

            if format and format.filesize and self._is_included_in_estimate(options.media_type, format):
                filesize += format.filesize

        return filesize

    def _is_included_in_estimate(self, media_type: MediaType, format: MediaFormat) -> bool:
        match media_type:
            case MediaType.VIDEO:
                return True
            case MediaType.AUDIO:
                return format.is_audio()

        return False
