from enum import Enum


class BinPoolCreateRequestUsageType(str, Enum):
    LEAST_EXHAUSTED = "LEAST_EXHAUSTED"
    RANDOM = "RANDOM"
    SEQUENTIAL = "SEQUENTIAL"

    def __str__(self) -> str:
        return str(self.value)
