from enum import Enum


class TransactionMetadataMotoIndicator(str, Enum):
    INSTALLMENT = "INSTALLMENT"
    MANUAL = "MANUAL"
    OTHERS = "OTHERS"
    RECURRING = "RECURRING"
    UNKNOWN = "UNKNOWN"

    def __str__(self) -> str:
        return str(self.value)
