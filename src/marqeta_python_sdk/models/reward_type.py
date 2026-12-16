from enum import Enum


class RewardType(str, Enum):
    AUTO_CASH_BACK = "AUTO_CASH_BACK"
    CASH_BACK = "CASH_BACK"
    STATEMENT_CREDIT = "STATEMENT_CREDIT"

    def __str__(self) -> str:
        return str(self.value)
