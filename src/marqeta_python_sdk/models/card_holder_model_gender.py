from enum import Enum


class CardHolderModelGender(str, Enum):
    F = "F"
    M = "M"

    def __str__(self) -> str:
        return str(self.value)
