from enum import Enum


class GetTransactionsFundingsourceFundingsourcetokenPolarity(str, Enum):
    CREDIT = "CREDIT"
    DEBIT = "DEBIT"
    PENDING_CREDIT = "PENDING_CREDIT"
    PENDING_DEBIT = "PENDING_DEBIT"

    def __str__(self) -> str:
        return str(self.value)
