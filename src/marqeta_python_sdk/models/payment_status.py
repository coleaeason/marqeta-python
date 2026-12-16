from enum import Enum


class PaymentStatus(str, Enum):
    ACH_ERROR = "ACH_ERROR"
    CANCELLED = "CANCELLED"
    COMPLETED = "COMPLETED"
    INITIATED = "INITIATED"
    PENDING = "PENDING"
    PROCESSING = "PROCESSING"
    REFUNDED = "REFUNDED"
    RETURNED = "RETURNED"
    SUBMITTED = "SUBMITTED"
    SYS_ERROR = "SYS_ERROR"

    def __str__(self) -> str:
        return str(self.value)
