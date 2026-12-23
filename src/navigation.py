from models import NavItem
from ui import QIcons
from ui.pages import DownloadsPage, SettingsPage


NAVIGATION_ITEMS = [
    NavItem(qicon=QIcons.DOWNLOAD, title="Downloads", page=DownloadsPage),
    # NavItem(qicon=QIcons.HISTORY, title="History", page=HistoryPage),
    None,
    NavItem(qicon=QIcons.SETTINGS, title="Settings", page=SettingsPage),
]
