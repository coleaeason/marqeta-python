from enum import Enum


class VisaClickToPayIntentValue(str, Enum):
    CLICK_TO_PAY = "CLICK_TO_PAY"

    def __str__(self) -> str:
        return str(self.value)
