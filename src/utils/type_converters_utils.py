def parse_int(text: str, default: int = 0) -> int:
    try:
        return int(text)
    except Exception:
        return default


def parse_float(text: str, default: float = 0.0) -> float:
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

    if minutes:
        return f"{minutes:02}:{seconds:02}"

    return seconds


def humanize_byte_rate(bytes_per_second: float, default: str = "", *, use_si_units: bool = False) -> str:
    if bytes_per_second is None:
        return default

    base = 1000.0 if use_si_units else 1024.0
    units = ["B/s", "kB/s", "MB/s", "GB/s", "TB/s"] if use_si_units else ["B/s", "KiB/s", "MiB/s", "GiB/s", "TiB/s"]

    value = float(bytes_per_second)

    for unit in units[:-1]:
        if abs(value) < base:
            return f"{value:.2f} {unit}"

        value /= base

    return f"{value:.2f} {units[-1]}"
