from enum import Enum


class DelinquencyTransitionTriggerReason(str, Enum):
    CREDIT = "CREDIT"
    MINIMUM_PAYMENT_OVERRIDE = "MINIMUM_PAYMENT_OVERRIDE"
    PAST_MIN_PAYMENT_DUE = "PAST_MIN_PAYMENT_DUE"
    PAYMENT = "PAYMENT"
    PAYMENT_VOID = "PAYMENT_VOID"
    REAGE = "REAGE"
    STATEMENT_AMENDMENT = "STATEMENT_AMENDMENT"
    STATEMENT_GENERATION = "STATEMENT_GENERATION"

    def __str__(self) -> str:
        return str(self.value)
