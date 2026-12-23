from PySide6.QtWidgets import QDoubleSpinBox

from settings import settings
from ui.widgets import Switch

from ..base_page import BasePage
from .cookies_from_browser import CookiesFromBrowser
from .default_output_dir import DefaultOutputDir
from .setting_wrapper import SettingWrapper


class SettingsPage(BasePage):
    SPACING = 16
    GROUP_SPACING = 20

    def __init__(self, parent=None):
        super().__init__(parent)

        self._init_ui()
        self._init_events()
        self._init_spinboxes()

        self._load_settings()

    def _init_ui(self) -> None:
        self.content_layout.setSpacing(self.SPACING)

        self.default_output_dir = DefaultOutputDir()

        self.use_cookies_from_browser = SettingWrapper(Switch(), "Use browser cookies")
        self.cookies_from_browser = SettingWrapper(CookiesFromBrowser(), "Browser")

        self.use_download_throttling = SettingWrapper(Switch(), "Use download throttling")
        self.sleep_interval = SettingWrapper(QDoubleSpinBox(), "Minimum sleep interval (s)")
        self.max_sleep_interval = SettingWrapper(QDoubleSpinBox(), "Maximum sleep interval (s)")
        self.sleep_interval_requests = SettingWrapper(QDoubleSpinBox(), "Sleep interval between requests (s)")
        self.rate_limit = SettingWrapper(QDoubleSpinBox(), "Maximum download speed (B/s)")

        self.content_layout.addWidget(self.default_output_dir)

        self.content_layout.addSpacing(self.GROUP_SPACING)
        self.content_layout.addLayout(self.use_cookies_from_browser)
        self.content_layout.addLayout(self.cookies_from_browser)

        self.content_layout.addSpacing(self.GROUP_SPACING)
        self.content_layout.addLayout(self.use_download_throttling)
        self.content_layout.addLayout(self.sleep_interval)
        self.content_layout.addLayout(self.max_sleep_interval)
        self.content_layout.addLayout(self.sleep_interval_requests)
        self.content_layout.addLayout(self.rate_limit)

    def _load_settings(self) -> None:
        self.default_output_dir.set_directory(settings.default_output_dir)

        self._toggle_use_cookies_from_browser(settings.use_cookies_from_browser)
        self.cookies_from_browser.component.set_browser(settings.cookies_from_browser)

        self._toggle_use_download_throttling(settings.use_download_throttling)
        self.sleep_interval.component.setValue(settings.sleep_interval)
        self.max_sleep_interval.component.setValue(settings.max_sleep_interval)
        self.sleep_interval_requests.component.setValue(settings.sleep_interval_requests)
        self.rate_limit.component.setValue(settings.rate_limit)

    def _init_events(self) -> None:
        self.default_output_dir.changed.connect(self._on_default_output_dir_changed)

        self.use_cookies_from_browser.component.toggled.connect(self._toggle_use_cookies_from_browser)
        self.cookies_from_browser.component.changed.connect(self._on_cookies_from_browser_changed)

        self.use_download_throttling.component.toggled.connect(self._toggle_use_download_throttling)
        self.sleep_interval.component.valueChanged.connect(self._on_sleep_interval_changed)
        self.max_sleep_interval.component.valueChanged.connect(self._on_max_sleep_interval_changed)
        self.sleep_interval_requests.component.valueChanged.connect(self._on_sleep_interval_requests_changed)
        self.rate_limit.component.valueChanged.connect(self._on_rate_limit_changed)

    def _on_default_output_dir_changed(self, directory: str) -> None:
        settings.default_output_dir = directory

    def _toggle_use_cookies_from_browser(self, checked: bool) -> None:
        self.use_cookies_from_browser.component.setChecked(checked)
        self.cookies_from_browser.setEnabled(checked)

        settings.use_cookies_from_browser = checked

    def _toggle_use_download_throttling(self, checked: bool) -> None:
        self.use_download_throttling.component.setChecked(checked)

        self.sleep_interval.setEnabled(checked)
        self.max_sleep_interval.setEnabled(checked)
        self.sleep_interval_requests.setEnabled(checked)
        self.rate_limit.setEnabled(checked)

        settings.use_download_throttling = checked

    def _on_sleep_interval_changed(self, value: float) -> None:
        settings.sleep_interval = value

    def _on_max_sleep_interval_changed(self, value: float) -> None:
        settings.max_sleep_interval = value

    def _on_sleep_interval_requests_changed(self, value: float) -> None:
        settings.sleep_interval_requests = value

    def _on_rate_limit_changed(self, value: float) -> None:
        settings.rate_limit = value

    def _on_cookies_from_browser_changed(self, browser: str) -> None:
        settings.cookies_from_browser = browser

    def _init_spinboxes(self) -> None:
        for spinbox in self.findChildren(QDoubleSpinBox):
            spinbox.lineEdit().setTextMargins(10, 0, 0, 0)
            spinbox.setRange(0, float("inf"))
