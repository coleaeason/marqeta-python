from enum import Enum


class PosPinEntryMode(str, Enum):
    DEFECTIVE = "DEFECTIVE"
    FALSE = "FALSE"
    TRUE = "TRUE"
    UNKNOWN = "UNKNOWN"

    def __str__(self) -> str:
        return str(self.value)
