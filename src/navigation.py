from models import NavItem
from ui import QIcons
from ui.pages import DownloadsPage, HistoryPage, VideoPage


NAVIGATION_ITEMS = [
    NavItem(qicon=QIcons.DOWNLOAD, title="Downloads", page=DownloadsPage),
    NavItem(qicon=QIcons.HISTORY, title="History", page=HistoryPage),
    NavItem(qicon=QIcons.VIDEO, title="Video", page=VideoPage),
    NavItem(qicon=QIcons.MUSIC, title="Music", page=VideoPage),
    NavItem(qicon=QIcons.YOUTUBE, title="YouTube", page=VideoPage),
    NavItem(qicon=QIcons.TIKTOK, title="TikTok", page=HistoryPage),
]
