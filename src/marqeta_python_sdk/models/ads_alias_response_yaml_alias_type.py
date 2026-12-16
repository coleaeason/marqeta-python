from enum import Enum


class AdsAliasResponseYamlAliasType(str, Enum):
    DIRECTORY_ALIASID = "DIRECTORY_ALIASID"
    EMAIL = "EMAIL"
    PAYNAME = "PAYNAME"
    PHONE = "PHONE"

    def __str__(self) -> str:
        return str(self.value)
