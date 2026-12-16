from enum import Enum


class AdsCardDetailsRequestPreferredForItem(str, Enum):
    PAYING = "PAYING"
    RECEIVE = "RECEIVE"
    SEND = "SEND"

    def __str__(self) -> str:
        return str(self.value)
