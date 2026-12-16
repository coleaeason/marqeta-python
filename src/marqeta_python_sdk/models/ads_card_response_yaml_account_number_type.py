from enum import Enum


class AdsCardResponseYamlAccountNumberType(str, Enum):
    NIUBIZ = "NIUBIZ"
    PAN = "PAN"
    TOKEN = "TOKEN"

    def __str__(self) -> str:
        return str(self.value)
