from enum import Enum


class ProductType(str, Enum):
    REVOLVING = "REVOLVING"

    def __str__(self) -> str:
        return str(self.value)
