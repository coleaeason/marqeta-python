from enum import Enum


class CardTransitionResponseType(str, Enum):
    FULFILLMENT_DELIVERED = "fulfillment.delivered"
    FULFILLMENT_DIGITALLY_PRESENTED = "fulfillment.digitally_presented"
    FULFILLMENT_ISSUED = "fulfillment.issued"
    FULFILLMENT_ORDERED = "fulfillment.ordered"
    FULFILLMENT_REJECTED = "fulfillment.rejected"
    FULFILLMENT_SHIPPED = "fulfillment.shipped"
    STATE_ACTIVATED = "state.activated"
    STATE_LIMITED = "state.limited"
    STATE_REINSTATED = "state.reinstated"
    STATE_SUSPENDED = "state.suspended"
    STATE_TERMINATED = "state.terminated"

    def __str__(self) -> str:
        return str(self.value)
