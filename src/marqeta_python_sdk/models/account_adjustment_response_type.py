from enum import Enum


class AccountAdjustmentResponseType(str, Enum):
    FEE = "FEE"
    GENERAL = "GENERAL"
    INTEREST = "INTEREST"
    PURCHASE = "PURCHASE"
    REWARD = "REWARD"

    def __str__(self) -> str:
        return str(self.value)
