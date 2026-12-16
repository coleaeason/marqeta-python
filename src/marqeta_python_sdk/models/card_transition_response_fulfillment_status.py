from enum import Enum


class CardTransitionResponseFulfillmentStatus(str, Enum):
    DELIVERED = "DELIVERED"
    DIGITALLY_PRESENTED = "DIGITALLY_PRESENTED"
    ISSUED = "ISSUED"
    ORDERED = "ORDERED"
    REJECTED = "REJECTED"
    SHIPPED = "SHIPPED"

    def __str__(self) -> str:
        return str(self.value)
