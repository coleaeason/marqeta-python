from enum import Enum


class FraudFeedbackRequestStatus(str, Enum):
    CONFIRMED = "CONFIRMED"
    DISPUTED = "DISPUTED"

    def __str__(self) -> str:
        return str(self.value)
