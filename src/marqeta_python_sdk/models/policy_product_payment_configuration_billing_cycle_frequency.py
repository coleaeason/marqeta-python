from enum import Enum


class PolicyProductPaymentConfigurationBillingCycleFrequency(str, Enum):
    MONTHLY = "MONTHLY"

    def __str__(self) -> str:
        return str(self.value)
