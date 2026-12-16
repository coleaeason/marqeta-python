from enum import Enum


class BankTransferResponseModelType(str, Enum):
    PULL = "PULL"
    PUSH = "PUSH"

    def __str__(self) -> str:
        return str(self.value)
