from enum import Enum


class CardTransitionResponseState(str, Enum):
    ACTIVE = "ACTIVE"
    SUSPENDED = "SUSPENDED"
    TERMINATED = "TERMINATED"
    UNACTIVATED = "UNACTIVATED"

    def __str__(self) -> str:
        return str(self.value)
