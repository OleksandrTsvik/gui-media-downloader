def estimate_file_size(duration: float, bitrate: float) -> int:
    if not duration or not bitrate:
        return 0

    return round(duration * bitrate * 1000 / 8)
