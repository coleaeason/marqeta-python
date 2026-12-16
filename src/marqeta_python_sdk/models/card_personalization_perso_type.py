from enum import Enum


class CardPersonalizationPersoType(str, Enum):
    EMBOSS = "EMBOSS"
    FLAT = "FLAT"
    LASER = "LASER"

    def __str__(self) -> str:
        return str(self.value)
