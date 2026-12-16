from enum import Enum


class AdsCardResponseYamlType(str, Enum):
    CARD = "CARD"

    def __str__(self) -> str:
        return str(self.value)
