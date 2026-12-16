from enum import Enum


class BankTransferTransitionResponseModelStatus(str, Enum):
    CANCELLED = "CANCELLED"
    COMPLETED = "COMPLETED"
    PENDING = "PENDING"
    PROCESSING = "PROCESSING"
    RETURNED = "RETURNED"
    REVERSAL_COMP = "REVERSAL_COMP"
    REVERSAL_PEND = "REVERSAL_PEND"
    SUBMITTED = "SUBMITTED"

    def __str__(self) -> str:
        return str(self.value)
