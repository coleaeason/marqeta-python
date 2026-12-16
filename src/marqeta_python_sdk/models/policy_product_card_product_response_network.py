from enum import Enum


class PolicyProductCardProductResponseNetwork(str, Enum):
    MASTERCARD = "MASTERCARD"
    SANDBOX = "SANDBOX"
    VISA = "VISA"

    def __str__(self) -> str:
        return str(self.value)
