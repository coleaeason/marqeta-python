from enum import Enum


class BalanceType(str, Enum):
    PURCHASE = "PURCHASE"

    def __str__(self) -> str:
        return str(self.value)
