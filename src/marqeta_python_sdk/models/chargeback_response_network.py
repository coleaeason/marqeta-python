from enum import Enum


class ChargebackResponseNetwork(str, Enum):
    AMERICANEXPRESS = "AMERICANEXPRESS"
    DISCOVER = "DISCOVER"
    MARQETA = "MARQETA"
    MASTERCARD = "MASTERCARD"
    PULSE = "PULSE"
    VISA = "VISA"

    def __str__(self) -> str:
        return str(self.value)
