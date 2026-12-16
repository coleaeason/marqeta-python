from enum import Enum


class AdsCardResponseYamlStatus(str, Enum):
    ACTIVE = "ACTIVE"
    BLOCKED = "BLOCKED"
    DISABLED = "DISABLED"
    EXPIRED = "EXPIRED"

    def __str__(self) -> str:
        return str(self.value)
