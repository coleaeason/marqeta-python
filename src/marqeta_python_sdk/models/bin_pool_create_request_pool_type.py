from enum import Enum


class BinPoolCreateRequestPoolType(str, Enum):
    GOOGLE_VCN = "GOOGLE_VCN"
    STANDARD = "STANDARD"

    def __str__(self) -> str:
        return str(self.value)
