from enum import Enum


class CardResponseFulfillmentStatus(str, Enum):
    DELIVERED = "DELIVERED"
    DIGITALLY_PRESENTED = "DIGITALLY_PRESENTED"
    ISSUED = "ISSUED"
    ORDERED = "ORDERED"
    REJECTED = "REJECTED"
    REORDERED = "REORDERED"
    SHIPPED = "SHIPPED"

    def __str__(self) -> str:
        return str(self.value)
