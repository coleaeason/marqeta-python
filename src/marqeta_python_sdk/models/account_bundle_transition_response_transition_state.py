from enum import Enum


class AccountBundleTransitionResponseTransitionState(str, Enum):
    COMPLETED = "COMPLETED"
    PROCESSING = "PROCESSING"
    REQUESTED = "REQUESTED"

    def __str__(self) -> str:
        return str(self.value)
