from enum import Enum


class AdsContactInfoType(str, Enum):
    DIRECTORY_ALIASID = "DIRECTORY_ALIASID"
    EMAIL = "EMAIL"
    PHONE = "PHONE"

    def __str__(self) -> str:
        return str(self.value)
