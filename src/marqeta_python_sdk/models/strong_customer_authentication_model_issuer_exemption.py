from enum import Enum


class StrongCustomerAuthenticationModelIssuerExemption(str, Enum):
    LOW_VALUE_PAYMENT = "LOW_VALUE_PAYMENT"

    def __str__(self) -> str:
        return str(self.value)
