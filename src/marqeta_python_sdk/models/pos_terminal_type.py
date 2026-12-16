from enum import Enum


class PosTerminalType(str, Enum):
    AUTO_DISPENSER_WITH_PIN = "AUTO_DISPENSER_WITH_PIN"
    ECOMMERCE = "ECOMMERCE"
    IN_FLIGHT = "IN_FLIGHT"
    LIMITED_AMOUNT = "LIMITED_AMOUNT"
    SELF_SERVICE = "SELF_SERVICE"
    TRANSPONDER = "TRANSPONDER"

    def __str__(self) -> str:
        return str(self.value)
