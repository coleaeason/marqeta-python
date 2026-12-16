from enum import Enum


class PolicyProductPaymentConfigurationBillingCycleDayStrategy(str, Enum):
    MANUAL = "MANUAL"

    def __str__(self) -> str:
        return str(self.value)
