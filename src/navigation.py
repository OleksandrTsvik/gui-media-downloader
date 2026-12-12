from models import NavItem
from ui import QIcons
from ui.pages import DownloadsPage, HistoryPage


NAVIGATION_ITEMS = [
    NavItem(qicon=QIcons.DOWNLOAD, title="Downloads", page=DownloadsPage),
    NavItem(qicon=QIcons.HISTORY, title="History", page=HistoryPage),
]
