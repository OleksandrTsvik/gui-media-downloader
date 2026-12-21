from dataclasses import dataclass

from PySide6.QtCore import Qt, Signal
from PySide6.QtGui import QIcon
from PySide6.QtWidgets import QButtonGroup, QFrame, QHBoxLayout, QToolButton


@dataclass
class SegmentedOption[TValue]:
    label: str
    value: TValue
    icon: QIcon | None = None


class Segmented[TValue](QFrame):
    valueChanged = Signal(object)

    def __init__(
        self,
        options: list[SegmentedOption[TValue]] | None = None,
        default_value: TValue | None = None,
        parent=None,
    ):
        super().__init__(parent)

        self._init_state()
        self._init_widget()
        self._init_ui()

        self.set_options(options, default_value)

    def _init_widget(self) -> None:
        self.setObjectName("segmented")

    def _init_state(self):
        self._options: list[SegmentedOption[TValue]] = []
        self._buttons: list[QToolButton] = []
        self._current_value = None

    def _init_ui(self) -> None:
        self._layout = QHBoxLayout(self)
        self._layout.setContentsMargins(2, 2, 2, 2)
        self._layout.setSpacing(2)

        self._button_group = QButtonGroup(self)
        self._button_group.setExclusive(True)

        self._button_group.idClicked.connect(self._on_button_clicked)

    def set_options(self, options: list[SegmentedOption[TValue]], default_value: TValue | None = None) -> None:
        if not options:
            return

        self._clear_options()
        self._options = options

        for index, option in enumerate(options):
            button = self._create_button(option)

            self._button_group.addButton(button, index)
            self._layout.addWidget(button)

            self._buttons.append(button)

        if not options:
            self._current_value = None
            return

        selected_value = default_value

        if not any(option.value == selected_value for option in options):
            selected_value = options[0].value

        self.set_current_value(selected_value, emit=False)

    def _create_button(self, option: SegmentedOption[TValue]) -> QToolButton:
        button = QToolButton()

        button.setObjectName("segmented__button")
        button.setText(option.label)
        button.setCheckable(True)
        button.setCursor(Qt.CursorShape.PointingHandCursor)

        if option.icon:
            button.setIcon(option.icon)
            button.setToolButtonStyle(Qt.ToolButtonStyle.ToolButtonTextBesideIcon)
        else:
            button.setToolButtonStyle(Qt.ToolButtonStyle.ToolButtonTextOnly)

        return button

    def _clear_options(self) -> None:
        for button in self._buttons:
            self._button_group.removeButton(button)
            self._layout.removeWidget(button)
            button.deleteLater()

        self._buttons.clear()
        self._options.clear()

    def _on_button_clicked(self, button_id: int) -> None:
        if button_id < 0 or button_id >= len(self._options):
            return

        value = self._options[button_id].value

        self._current_value = value
        self.valueChanged.emit(value)

    def current_value(self) -> TValue:
        return self._current_value

    def set_current_value(self, value: TValue, emit=True) -> None:
        for index, option in enumerate(self._options):
            if option.value == value:
                self._buttons[index].setChecked(True)
                self._current_value = value

                if emit:
                    self.valueChanged.emit(value)

                return
