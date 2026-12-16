from enum import Enum


class DigitalWalletTokenTransitionResponseFulfillmentStatus(str, Enum):
    DECISION_GREEN = "DECISION_GREEN"
    DECISION_RED = "DECISION_RED"
    DECISION_YELLOW = "DECISION_YELLOW"
    PROVISIONED = "PROVISIONED"
    REJECTED = "REJECTED"

    def __str__(self) -> str:
        return str(self.value)
