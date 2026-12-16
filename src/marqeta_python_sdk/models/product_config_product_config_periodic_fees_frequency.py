from enum import Enum


class ProductConfigProductConfigPeriodicFeesFrequency(str, Enum):
    ANNUAL = "ANNUAL"
    MONTHLY = "MONTHLY"

    def __str__(self) -> str:
        return str(self.value)
