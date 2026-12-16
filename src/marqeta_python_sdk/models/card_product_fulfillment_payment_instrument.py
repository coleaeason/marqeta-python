from enum import Enum


class CardProductFulfillmentPaymentInstrument(str, Enum):
    PHYSICAL_COMBO = "PHYSICAL_COMBO"
    PHYSICAL_CONTACTLESS = "PHYSICAL_CONTACTLESS"
    PHYSICAL_ICC = "PHYSICAL_ICC"
    PHYSICAL_MSR = "PHYSICAL_MSR"
    VIRTUAL_PAN = "VIRTUAL_PAN"

    def __str__(self) -> str:
        return str(self.value)
