from enum import Enum


class AccountConfigResponseCardLevel(str, Enum):
    NA = "NA"
    PREMIUM = "PREMIUM"
    TRADITIONAL = "TRADITIONAL"

    def __str__(self) -> str:
        return str(self.value)
