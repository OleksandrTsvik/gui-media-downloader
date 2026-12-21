class DownloadProgress:
    total_bytes: float | None
    downloaded_bytes: float | None
    speed: float | None
    eta: float | None

    total_entries: int | None
    current_entry: int | None

    def __init__(
        self,
        total_bytes: float | None = 0,
        downloaded_bytes: float | None = 0,
        speed: float | None = 0,
        eta: float | None = 0,
        total_entries: int | None = None,
        current_entry: int | None = None,
    ):
        self.total_bytes = total_bytes
        self.downloaded_bytes = downloaded_bytes
        self.speed = speed
        self.eta = eta
        self.total_entries = total_entries
        self.current_entry = current_entry

    @property
    def percent(self) -> int:
        if not self.total_bytes or not self.downloaded_bytes:
            return 0

        percent = int(self.downloaded_bytes / self.total_bytes * 100)

        return max(0, min(100, percent))
