from enum import Enum


class FleetDataPurchaseType(str, Enum):
    FUEL = "fuel"
    FUEL_AND_NON_FUEL = "fuel_and_non_fuel"
    NON_FUEL = "non-fuel"

    def __str__(self) -> str:
        return str(self.value)
