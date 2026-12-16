from enum import Enum


class ProductClassification(str, Enum):
    CONSUMER = "CONSUMER"
    SMALL_AND_MEDIUM_BUSINESS = "SMALL_AND_MEDIUM_BUSINESS"

    def __str__(self) -> str:
        return str(self.value)
