from enum import Enum


class ProductSubType(str, Enum):
    CREDIT_CARD = "CREDIT_CARD"
    SECURED_CARD = "SECURED_CARD"

    def __str__(self) -> str:
        return str(self.value)
