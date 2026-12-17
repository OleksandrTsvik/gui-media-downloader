def parse_int[TValue = int](text: str, default: TValue = 0) -> int | TValue:
    try:
        return int(text)
    except Exception:
        return default


def parse_float[TValue = float](text: str, default: TValue = 0.0) -> float | TValue:
    try:
        return float(text)
    except Exception:
        return default


def time_to_seconds(time: str, default: int = 0) -> int:
    if not time:
        return default

    try:
        parts = [parse_int(part) for part in time.strip().split(":")][::-1]
        multipliers = [1, 60, 3600, 86400]

        return sum(part * mult for part, mult in zip(parts, multipliers))
    except Exception:
        return default


def seconds_to_time(seconds: float, default: str | None = None) -> str | None:
    if not seconds:
        return default

    seconds = int(seconds)

    hours, remainder = divmod(seconds, 3600)
    minutes, seconds = divmod(remainder, 60)

    if hours:
        return f"{hours:02}:{minutes:02}:{seconds:02}"

    return f"{minutes:02}:{seconds:02}"
