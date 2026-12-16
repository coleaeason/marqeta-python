from enum import Enum


class RefundStatus(str, Enum):
    CANCELLED = "CANCELLED"
    COMPLETED = "COMPLETED"
    INITIATED = "INITIATED"
    PENDING = "PENDING"
    PROCESSING = "PROCESSING"
    RETURNED = "RETURNED"
    SUBMITTED = "SUBMITTED"

    def __str__(self) -> str:
        return str(self.value)
