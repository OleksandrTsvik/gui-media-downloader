from pyqttoast import Toast, ToastPreset
from PySide6.QtGui import QColor, QFont


class ToastNotification:
    @staticmethod
    def success(title: str, text: str, duration: int = 6000) -> None:
        ToastNotification.show(ToastPreset.SUCCESS, title, text, duration)

    @staticmethod
    def information(title: str, text: str, duration: int = 6000) -> None:
        ToastNotification.show(ToastPreset.INFORMATION, title, text, duration)

    @staticmethod
    def warning(title: str, text: str, duration: int = 10_000) -> None:
        ToastNotification.show(ToastPreset.WARNING, title, text, duration)

    @staticmethod
    def error(title: str, text: str, duration: int = 0) -> None:
        ToastNotification.show(ToastPreset.ERROR, title, text, duration)

    @staticmethod
    def show(preset: ToastPreset, title: str, text: str, duration: int = 6000) -> None:
        toast = Toast()

        toast.applyPreset(preset)

        toast.setTitleFont(QFont("Arial", 12, QFont.Weight.Bold))
        toast.setTextFont(QFont("Arial", 11))

        toast.setTitle(title)
        toast.setText(text)

        toast.setBackgroundColor(QColor("#171320"))
        toast.setTitleColor(QColor("#F4F0FA"))
        toast.setTextColor(QColor("#A49AAF"))
        toast.setIconSeparatorColor(QColor("#332A42"))
        toast.setCloseButtonIconColor(QColor("#71677F"))

        toast.setBorderRadius(8)

        toast.setMinimumWidth(380)
        toast.setMaximumWidth(380)
        toast.setMinimumHeight(50)
        toast.setMaximumHeight(150)

        toast.setAlwaysOnMainScreen(False)

        toast.setDuration(duration)
        toast.setShowDurationBar(bool(duration))

        toast.show()
