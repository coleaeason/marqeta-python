from enum import Enum


class DigitalWalletSamsungPayProvisionRequestDeviceType(str, Enum):
    AUTOMOBILE_DEVICE = "AUTOMOBILE_DEVICE"
    HOUSEHOLD_DEVICE = "HOUSEHOLD_DEVICE"
    MOBILE_PHONE = "MOBILE_PHONE"
    TABLET = "TABLET"
    WATCH = "WATCH"
    WEARABLE_DEVICE = "WEARABLE_DEVICE"

    def __str__(self) -> str:
        return str(self.value)
