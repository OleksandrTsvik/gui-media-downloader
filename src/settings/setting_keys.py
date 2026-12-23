class SettingKey:
    class Window:
        IS_MAXIMIZED = "window/is_maximized"
        SIZE = "window/size"
        POSITION = "window/position"

    class Sidebar:
        IS_COLLAPSED = "sidebar/is_collapsed"

    class Download:
        DEFAULT_OUTPUT_DIR = "download/default_output_dir"

    class YtDlp:
        USE_DOWNLOAD_THROTTLING = "yt-dlp/use_download_throttling"
        SLEEP_INTERVAL = "yt-dlp/sleep_interval"
        MAX_SLEEP_INTERVAL = "yt-dlp/max_sleep_interval"
        SLEEP_INTERVAL_REQUESTS = "yt-dlp/sleep_interval_requests"
        RATE_LIMIT = "yt-dlp/ratelimit"

        USE_COOKIES_FROM_BROWSER = "yt-dlp/use_cookies_from_browser"
        COOKIES_FROM_BROWSER = "yt-dlp/cookiesfrombrowser"
