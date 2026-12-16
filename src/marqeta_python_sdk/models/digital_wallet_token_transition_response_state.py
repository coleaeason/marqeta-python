from enum import Enum


class DigitalWalletTokenTransitionResponseState(str, Enum):
    ACTIVE = "ACTIVE"
    REQUESTED = "REQUESTED"
    REQUEST_DECLINED = "REQUEST_DECLINED"
    SUSPENDED = "SUSPENDED"
    TERMINATED = "TERMINATED"

    def __str__(self) -> str:
        return str(self.value)
