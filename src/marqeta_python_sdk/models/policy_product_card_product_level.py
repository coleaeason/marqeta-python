from enum import Enum


class PolicyProductCardProductLevel(str, Enum):
    PREMIUM = "PREMIUM"
    TRADITIONAL = "TRADITIONAL"

    def __str__(self) -> str:
        return str(self.value)
