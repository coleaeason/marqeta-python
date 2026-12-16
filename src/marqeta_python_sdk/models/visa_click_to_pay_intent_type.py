from enum import Enum


class VisaClickToPayIntentType(str, Enum):
    PRODUCT_CODE = "PRODUCT_CODE"

    def __str__(self) -> str:
        return str(self.value)
