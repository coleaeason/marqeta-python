from enum import Enum


class AdsPreferredForType(str, Enum):
    PAY = "PAY"
    RECEIVE = "RECEIVE"
    SEND = "SEND"

    def __str__(self) -> str:
        return str(self.value)
