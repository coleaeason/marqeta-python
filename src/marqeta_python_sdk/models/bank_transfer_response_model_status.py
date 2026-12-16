from enum import Enum


class BankTransferResponseModelStatus(str, Enum):
    CANCELLED = "CANCELLED"
    COMPLETED = "COMPLETED"
    ERROR = "ERROR"
    INITIATED = "INITIATED"
    PENDING = "PENDING"
    PROCESSING = "PROCESSING"
    RETURNED = "RETURNED"
    REVERSAL_COMP = "REVERSAL_COMP"
    REVERSAL_DECL = "REVERSAL_DECL"
    REVERSAL_PEND = "REVERSAL_PEND"
    SUBMITTED = "SUBMITTED"

    def __str__(self) -> str:
        return str(self.value)
