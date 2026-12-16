from enum import Enum


class ClearingAndSettlementOverdraftDestination(str, Enum):
    GLOBAL_OVERDRAFT_ACCOUNT = "GLOBAL_OVERDRAFT_ACCOUNT"
    GPA = "GPA"
    MERCHANT_CAMPAIGN_ACCOUNT = "MERCHANT_CAMPAIGN_ACCOUNT"
    MSA = "MSA"

    def __str__(self) -> str:
        return str(self.value)
