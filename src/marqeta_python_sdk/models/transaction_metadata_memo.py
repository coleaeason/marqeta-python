from enum import Enum


class TransactionMetadataMemo(str, Enum):
    CREDIT_ADJUSTMENT = "CREDIT_ADJUSTMENT"
    DEBIT_ADJUSTMENT = "DEBIT_ADJUSTMENT"

    def __str__(self) -> str:
        return str(self.value)
