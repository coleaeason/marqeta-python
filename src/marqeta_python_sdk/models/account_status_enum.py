from enum import Enum


class AccountStatusEnum(str, Enum):
    ACTIVE = "ACTIVE"
    CHARGE_OFF = "CHARGE_OFF"
    SUSPENDED = "SUSPENDED"
    TERMINATED = "TERMINATED"
    UNACTIVATED = "UNACTIVATED"

    def __str__(self) -> str:
        return str(self.value)
