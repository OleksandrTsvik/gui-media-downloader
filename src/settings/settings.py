from PySide6.QtCore import QPoint, QSettings, QSize

from .default_settings import DEFAULT_SETTINGS
from .setting_keys import SettingKey


class AppSettings:
    def __init__(self):
        self._settings = QSettings("MediaDownloader", "MediaDownloader")

        self._init_defaults()

    def _init_defaults(self) -> None:
        for key, default in DEFAULT_SETTINGS.items():
            if not self._settings.contains(key):
                self._settings.setValue(key, default)

    @property
    def window_is_maximized(self) -> bool:
        return self._settings.value(
            SettingKey.Window.IS_MAXIMIZED,
            defaultValue=DEFAULT_SETTINGS[SettingKey.Window.IS_MAXIMIZED],
            type=bool,
        )

    @window_is_maximized.setter
    def window_is_maximized(self, value: bool) -> None:
        self._settings.setValue(SettingKey.Window.IS_MAXIMIZED, value)

    @property
    def window_size(self) -> QSize:
        return self._settings.value(
            SettingKey.Window.SIZE,
            defaultValue=DEFAULT_SETTINGS[SettingKey.Window.SIZE],
            type=QSize,
        )

    @window_size.setter
    def window_size(self, value: QSize) -> None:
        self._settings.setValue(SettingKey.Window.SIZE, value)

    @property
    def window_position(self) -> QPoint:
        return self._settings.value(
            SettingKey.Window.POSITION,
            defaultValue=DEFAULT_SETTINGS[SettingKey.Window.POSITION],
            type=QPoint,
        )

    @window_position.setter
    def window_position(self, value: QPoint) -> None:
        self._settings.setValue(SettingKey.Window.POSITION, value)

    @property
    def sidebar_is_collapsed(self) -> bool:
        return self._settings.value(
            SettingKey.Sidebar.IS_COLLAPSED,
            defaultValue=DEFAULT_SETTINGS[SettingKey.Sidebar.IS_COLLAPSED],
            type=bool,
        )

    @sidebar_is_collapsed.setter
    def sidebar_is_collapsed(self, value: bool) -> None:
        self._settings.setValue(SettingKey.Sidebar.IS_COLLAPSED, value)

    @property
    def default_output_dir(self) -> str:
        return self._settings.value(
            SettingKey.Download.DEFAULT_OUTPUT_DIR,
            defaultValue=DEFAULT_SETTINGS[SettingKey.Download.DEFAULT_OUTPUT_DIR],
            type=str,
        )

    @default_output_dir.setter
    def default_output_dir(self, value: str) -> None:
        self._settings.setValue(SettingKey.Download.DEFAULT_OUTPUT_DIR, value)

    @property
    def use_download_throttling(self) -> bool:
        return self._settings.value(
            SettingKey.YtDlp.USE_DOWNLOAD_THROTTLING,
            defaultValue=DEFAULT_SETTINGS[SettingKey.YtDlp.USE_DOWNLOAD_THROTTLING],
            type=bool,
        )

    @use_download_throttling.setter
    def use_download_throttling(self, value: bool) -> None:
        self._settings.setValue(SettingKey.YtDlp.USE_DOWNLOAD_THROTTLING, value)

    @property
    def sleep_interval(self) -> float:
        return self._settings.value(
            SettingKey.YtDlp.SLEEP_INTERVAL,
            defaultValue=DEFAULT_SETTINGS[SettingKey.YtDlp.SLEEP_INTERVAL],
            type=float,
        )

    @sleep_interval.setter
    def sleep_interval(self, value: float) -> None:
        self._settings.setValue(SettingKey.YtDlp.SLEEP_INTERVAL, value)

    @property
    def max_sleep_interval(self) -> float:
        return self._settings.value(
            SettingKey.YtDlp.MAX_SLEEP_INTERVAL,
            defaultValue=DEFAULT_SETTINGS[SettingKey.YtDlp.MAX_SLEEP_INTERVAL],
            type=float,
        )

    @max_sleep_interval.setter
    def max_sleep_interval(self, value: float) -> None:
        self._settings.setValue(SettingKey.YtDlp.MAX_SLEEP_INTERVAL, value)

    @property
    def sleep_interval_requests(self) -> float:
        return self._settings.value(
            SettingKey.YtDlp.SLEEP_INTERVAL_REQUESTS,
            defaultValue=DEFAULT_SETTINGS[SettingKey.YtDlp.SLEEP_INTERVAL_REQUESTS],
            type=float,
        )

    @sleep_interval_requests.setter
    def sleep_interval_requests(self, value: float) -> None:
        self._settings.setValue(SettingKey.YtDlp.SLEEP_INTERVAL_REQUESTS, value)

    @property
    def rate_limit(self) -> float:
        return self._settings.value(
            SettingKey.YtDlp.RATE_LIMIT,
            defaultValue=DEFAULT_SETTINGS[SettingKey.YtDlp.RATE_LIMIT],
            type=float,
        )

    @rate_limit.setter
    def rate_limit(self, value: float) -> None:
        self._settings.setValue(SettingKey.YtDlp.RATE_LIMIT, value)

    @property
    def use_cookies_from_browser(self) -> bool:
        return self._settings.value(
            SettingKey.YtDlp.USE_COOKIES_FROM_BROWSER,
            defaultValue=DEFAULT_SETTINGS[SettingKey.YtDlp.USE_COOKIES_FROM_BROWSER],
            type=bool,
        )

    @use_cookies_from_browser.setter
    def use_cookies_from_browser(self, value: bool) -> None:
        self._settings.setValue(SettingKey.YtDlp.USE_COOKIES_FROM_BROWSER, value)

    @property
    def cookies_from_browser(self) -> str:
        return self._settings.value(
            SettingKey.YtDlp.COOKIES_FROM_BROWSER,
            defaultValue=DEFAULT_SETTINGS[SettingKey.YtDlp.COOKIES_FROM_BROWSER],
            type=str,
        )

    @cookies_from_browser.setter
    def cookies_from_browser(self, value: str) -> None:
        self._settings.setValue(SettingKey.YtDlp.COOKIES_FROM_BROWSER, value)


settings = AppSettings()
