from enum import Enum


class AccountAprType(str, Enum):
    GO_TO = "GO_TO"
    PROMOTIONAL = "PROMOTIONAL"

    def __str__(self) -> str:
        return str(self.value)
