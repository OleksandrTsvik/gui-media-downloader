from dataclasses import dataclass

from PySide6.QtGui import QIcon

from settings import ICONS_DIR


def load_icon(filename: str) -> QIcon:
    path = ICONS_DIR / filename

    if not path.is_file():
        raise FileNotFoundError(f"Icon not found: {path}")

    return QIcon(str(path))


@dataclass(frozen=True)
class QIcons:
    SIDEBAR_EXPAND = load_icon("arrow-left-to-line.svg")
    SIDEBAR_COLLAPSE = load_icon("arrow-right-to-line.svg")

    DOWNLOAD = load_icon("download.svg")
    HISTORY = load_icon("history.svg")
    SETTINGS = load_icon("settings.svg")

    CLEAR = load_icon("x.svg")
    SEARCH = load_icon("search.svg")
    CLIPBOARD = load_icon("clipboard.svg")

    USER = load_icon("user.svg")
    EYE = load_icon("eye.svg")
    HEART = load_icon("heart.svg")
    CALENDAR = load_icon("calendar.svg")
    HASH = load_icon("hash.svg")

    VIDEO = load_icon("video.svg")
    AUDIO = load_icon("audio.svg")
    DOWNWARD = load_icon("downward.svg")
    FOLDER = load_icon("folder.svg")
    FOLDER_OPEN = load_icon("folder-open.svg")
    PLUS = load_icon("plus.svg")
    MINUS = load_icon("minus.svg")
    SQUARE = load_icon("square.svg")

    LOADER = load_icon("loader.svg")

    def window_icon() -> QIcon:
        return load_icon("app.ico")
