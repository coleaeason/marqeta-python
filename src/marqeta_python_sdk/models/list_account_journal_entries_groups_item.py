from enum import Enum


class ListAccountJournalEntriesGroupsItem(str, Enum):
    ADJUSTMENT = "ADJUSTMENT"
    BALANCE_REFUND = "BALANCE_REFUND"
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
