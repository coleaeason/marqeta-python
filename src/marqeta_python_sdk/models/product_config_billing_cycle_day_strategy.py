from enum import Enum


class ProductConfigBillingCycleDayStrategy(str, Enum):
    MANUAL = "MANUAL"

    def __str__(self) -> str:
        return str(self.value)
