VIDEO_QUALITY_TO_BITRATE = {
    144: 300,
    240: 700,
    360: 1_500,
    480: 4_000,
    720: 7_500,
    1080: 12_000,
    1440: 24_000,
    2160: 60_000,
    4320: 180_000,
}


def estimate_video_size(duration: float, quality: int, audio_bitrate: float = 128) -> int:
    nearest_quality = min(VIDEO_QUALITY_TO_BITRATE, key=lambda video_quality: abs(video_quality - quality))

    return estimate_file_size(duration, VIDEO_QUALITY_TO_BITRATE[nearest_quality] + audio_bitrate)


def estimate_file_size(duration: float, bitrate: float) -> int:
    if not duration or not bitrate:
        return 0

    return round(duration * bitrate * 1000 / 8)
