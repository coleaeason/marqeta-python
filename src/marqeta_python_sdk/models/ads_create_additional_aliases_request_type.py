from enum import Enum


class AdsCreateAdditionalAliasesRequestType(str, Enum):
    EMAIL = "EMAIL"
    PHONE = "PHONE"

    def __str__(self) -> str:
        return str(self.value)
