from enum import Enum


class AdsCardResponseStatus(str, Enum):
    ACTIVE = "ACTIVE"
    BLOCKED = "BLOCKED"
    DISABLED = "DISABLED"
    EXPIRED = "EXPIRED"

    def __str__(self) -> str:
        return str(self.value)
