from enum import Enum


class DirectDepositAccountRequestType(str, Enum):
    CHECKING = "CHECKING"
    DEPOSIT_ACCOUNT = "DEPOSIT_ACCOUNT"
    INTEREST_BEARING = "INTEREST_BEARING"
    SAVINGS = "SAVINGS"

    def __str__(self) -> str:
        return str(self.value)
