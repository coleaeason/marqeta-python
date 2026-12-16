from enum import Enum


class ChargebackTransitionResponseChannel(str, Enum):
    GATEWAY = "GATEWAY"
    GATEWAY_AUTOMATED = "GATEWAY_AUTOMATED"
    ISSUER = "ISSUER"
    ISSUER_AUTOMATED = "ISSUER_AUTOMATED"

    def __str__(self) -> str:
        return str(self.value)
