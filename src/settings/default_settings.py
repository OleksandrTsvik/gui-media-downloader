import os

from PySide6.QtCore import QPoint, QSize

from .setting_keys import SettingKey


DEFAULT_SETTINGS = {
    SettingKey.Window.IS_MAXIMIZED: False,
    SettingKey.Window.SIZE: QSize(800, 670),
    SettingKey.Window.POSITION: QPoint(100, 100),
    SettingKey.Sidebar.IS_COLLAPSED: True,
    SettingKey.Download.DEFAULT_OUTPUT_DIR: os.path.join(os.path.expanduser("~"), "Downloads"),
    SettingKey.YtDlp.USE_DOWNLOAD_THROTTLING: False,
    SettingKey.YtDlp.SLEEP_INTERVAL: 15.0,
    SettingKey.YtDlp.MAX_SLEEP_INTERVAL: 35.0,
    SettingKey.YtDlp.SLEEP_INTERVAL_REQUESTS: 1.5,
    SettingKey.YtDlp.RATE_LIMIT: 1_500_000.0,
    SettingKey.YtDlp.USE_COOKIES_FROM_BROWSER: False,
    SettingKey.YtDlp.COOKIES_FROM_BROWSER: "firefox",
}
