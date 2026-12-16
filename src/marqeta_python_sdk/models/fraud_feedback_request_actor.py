from enum import Enum


class FraudFeedbackRequestActor(str, Enum):
    CARD_USER_FRAUD = "CARD_USER_FRAUD"
    THIRD_PARTY_FRAUD = "THIRD_PARTY_FRAUD"
    UNKNOWN = "UNKNOWN"

    def __str__(self) -> str:
        return str(self.value)
