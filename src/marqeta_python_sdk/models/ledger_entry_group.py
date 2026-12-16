from enum import Enum


class LedgerEntryGroup(str, Enum):
    ADJUSTMENT = "ADJUSTMENT"
    BALANCE_REFUND = "BALANCE_REFUND"
    BALANCE_TRANSFER = "BALANCE_TRANSFER"
    CASH_ADVANCE = "CASH_ADVANCE"
    FEE = "FEE"
    INTEREST = "INTEREST"
    INTERNAL = "INTERNAL"
    ORIGINAL_CREDIT = "ORIGINAL_CREDIT"
    PAYMENT = "PAYMENT"
    PURCHASE = "PURCHASE"
    REWARD = "REWARD"

    def __str__(self) -> str:
        return str(self.value)
