from enum import Enum


class StatementInterestChargeBalanceType(str, Enum):
    PURCHASE = "PURCHASE"

    def __str__(self) -> str:
        return str(self.value)
