import os


def getenv(key: str, default: str | None = None) -> str | None:
    return os.getenv(key) or default


def getenv_int(key: str, default: int | None = None) -> int | None:
    value = os.getenv(key)
    return int(value) if value else default


def getenv_float(key: str, default: float | None = None) -> float | None:
    value = os.getenv(key)
    return float(value) if value else default


def getenv_bool(key: str, default: bool | None = None) -> bool | None:
    value = os.getenv(key)
    return value.lower() == "true" if value else default
