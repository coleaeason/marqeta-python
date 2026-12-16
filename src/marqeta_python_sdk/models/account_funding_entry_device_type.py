from enum import Enum


class AccountFundingEntryDeviceType(str, Enum):
    OFF_THE_SHELF_MOBILE_CONSUMER = "OFF_THE_SHELF_MOBILE_CONSUMER"

    def __str__(self) -> str:
        return str(self.value)
