from enum import Enum


class FlexAction(str, Enum):
    ADVICE = "advice"
    INQUIRY = "inquiry"

    def __str__(self) -> str:
        return str(self.value)
