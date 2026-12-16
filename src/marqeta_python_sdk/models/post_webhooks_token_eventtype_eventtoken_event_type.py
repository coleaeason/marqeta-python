from enum import Enum


class PostWebhooksTokenEventtypeEventtokenEventType(str, Enum):
    BUSINESSTRANSITION = "businesstransition"
    CARDTRANSITION = "cardtransition"
    CHARGEBACKTRANSITION = "chargebacktransition"
    DIGITALWALLETTOKENTRANSITION = "digitalwallettokentransition"
    THREEDSTRANSITION = "threedstransition"
    TRANSACTION = "transaction"
    USERTRANSITION = "usertransition"

    def __str__(self) -> str:
        return str(self.value)
