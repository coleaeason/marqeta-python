from enum import Enum


class AdsCreateCardDetailsResponseType(str, Enum):
    BANK = "BANK"
    CARD = "CARD"

    def __str__(self) -> str:
        return str(self.value)
