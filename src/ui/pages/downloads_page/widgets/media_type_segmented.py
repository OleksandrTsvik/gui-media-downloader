from models.media_type import MediaType
from ui import QIcons
from ui.widgets import Segmented, SegmentedOption


class MediaTypeSegmented(Segmented[MediaType]):
    def __init__(self, parent=None):
        super().__init__(
            options=[
                SegmentedOption(label="Video", value=MediaType.VIDEO, icon=QIcons.VIDEO),
                SegmentedOption(label="Audio", value=MediaType.AUDIO, icon=QIcons.AUDIO),
            ],
            default_value=MediaType.VIDEO,
            parent=parent,
        )
