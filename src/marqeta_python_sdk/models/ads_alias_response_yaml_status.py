from enum import Enum


class AdsAliasResponseYamlStatus(str, Enum):
    ACTIVE = "ACTIVE"
    BLOCKED = "BLOCKED"
    DISABLED = "DISABLED"
    EXPIRED = "EXPIRED"

    def __str__(self) -> str:
        return str(self.value)
