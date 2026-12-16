from enum import Enum


class AchPartnerRequestModelPartner(str, Enum):
    PLAID = "PLAID"

    def __str__(self) -> str:
        return str(self.value)
