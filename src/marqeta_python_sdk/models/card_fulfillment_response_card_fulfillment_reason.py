from enum import Enum


class CardFulfillmentResponseCardFulfillmentReason(str, Enum):
    EXPIRED = "EXPIRED"
    LOST_STOLEN = "LOST_STOLEN"
    NEW = "NEW"

    def __str__(self) -> str:
        return str(self.value)
