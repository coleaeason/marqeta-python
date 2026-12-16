from enum import Enum


class CardProductFulfillmentFulfillmentProvider(str, Enum):
    ALLPAY = "ALLPAY"
    ARROWEYE = "ARROWEYE"
    GEMALTO = "GEMALTO"
    IDEMIA = "IDEMIA"
    IDEMIA_APAC = "IDEMIA_APAC"
    IDEMIA_AU = "IDEMIA_AU"
    IDEMIA_CZ = "IDEMIA_CZ"
    IDEMIA_FR = "IDEMIA_FR"
    IDEMIA_LA = "IDEMIA_LA"
    IDEMIA_PL = "IDEMIA_PL"
    IDEMIA_UK = "IDEMIA_UK"
    NITECREST = "NITECREST"
    OBERTHUR = "OBERTHUR"
    PERFECTPLASTIC = "PERFECTPLASTIC"

    def __str__(self) -> str:
        return str(self.value)
