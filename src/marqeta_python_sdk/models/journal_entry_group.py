from enum import Enum


class JournalEntryGroup(str, Enum):
    ADJUSTMENT = "ADJUSTMENT"
    BALANCE_REFUND = "BALANCE_REFUND"
    BALANCE_TRANSFER = "BALANCE_TRANSFER"
    CASH_ADVANCE = "CASH_ADVANCE"
    DISPUTE = "DISPUTE"
    FEE = "FEE"
    INTEREST = "INTEREST"
    ORIGINAL_CREDIT = "ORIGINAL_CREDIT"
    PAYMENT = "PAYMENT"
    PURCHASE = "PURCHASE"
    REFUND = "REFUND"
    REWARD = "REWARD"

    def __str__(self) -> str:
        return str(self.value)
