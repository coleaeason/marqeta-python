from enum import Enum


class BankTransferRequestModelTransferSpeed(str, Enum):
    SAME_DAY = "SAME_DAY"
    STANDARD = "STANDARD"

    def __str__(self) -> str:
        return str(self.value)
