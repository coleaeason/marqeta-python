from enum import Enum


class InterestCalculationMethod(str, Enum):
    AVG_DAILY_BALANCE_WITH_NEW_TRANSACTIONS = "AVG_DAILY_BALANCE_WITH_NEW_TRANSACTIONS"

    def __str__(self) -> str:
        return str(self.value)
