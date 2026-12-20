import os

from config import YDL_DEFAULT_OPTS
from models import MediaOptions, MediaType


VIDEO_OUTTMPL = "%(title)s.%(ext)s"
AUDIO_OUTTMPL = "%(track,title)s - %(artist,uploader)s.%(ext)s"


class YdlOptsBuilder:
    @classmethod
    def build(cls, options: MediaOptions) -> dict:
        ydl_opts = {**YDL_DEFAULT_OPTS}

        match options.media_type:
            case MediaType.VIDEO:
                cls._apply_video_options(options, ydl_opts)
            case MediaType.AUDIO:
                cls._apply_audio_options(options, ydl_opts)

        return ydl_opts

    @classmethod
    def _apply_video_options(cls, options: MediaOptions, ydl_opts: dict):
        ydl_opts["outtmpl"] = cls._outtmpl(options.output_dir, VIDEO_OUTTMPL)

        height = cls._filter("height", "<=", options.video.quality)
        vcodec = cls._filter("vcodec", "^=", options.video.codec)

        acodec = cls._filter("acodec", "^=", options.audio.codec)
        anote = "[format_note*=original]"

        ydl_opts["format"] = (
            f"(bv{height}{vcodec}/bv{height}/bv{vcodec}/bv)+(ba{anote}{acodec}/ba{anote}/ba{acodec}/ba)"
            f"/bv*{height}{vcodec}"
            f"/bv*{height}"
            f"/bv*{vcodec}"
            "/bv*+ba"
            "/bv+ba"
            "/b"
        )

        ydl_opts["merge_output_format"] = options.video.extension

    @classmethod
    def _apply_audio_options(cls, options: MediaOptions, ydl_opts: dict):
        ydl_opts["outtmpl"] = cls._outtmpl(options.output_dir, AUDIO_OUTTMPL)

        acodec = cls._filter("acodec", "^=", options.audio.codec)

        ydl_opts["format"] = f"ba{acodec}/ba/b"

        ydl_opts["writethumbnail"] = True

        ydl_opts["postprocessors"] = [
            {
                "key": "FFmpegExtractAudio",
                "preferredcodec": options.audio.extension,
                "preferredquality": str(options.audio.bitrate),
            },
            {
                "key": "FFmpegMetadata",
                "add_metadata": True,
            },
            {
                "key": "EmbedThumbnail",
            },
        ]

    @staticmethod
    def _outtmpl(output_dir: str, template: str) -> str:
        return os.path.join(output_dir, template)

    @staticmethod
    def _filter(field: str, operator: str, value: str | None) -> str:
        if not value:
            return ""

        return f"[{field}{operator}{value}]"
