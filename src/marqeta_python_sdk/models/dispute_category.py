from enum import Enum


class DisputeCategory(str, Enum):
    AUTH = "AUTH"
    CONSUMER_DISPUTE = "CONSUMER_DISPUTE"
    FRAUD = "FRAUD"
    PROCESSING_ERROR = "PROCESSING_ERROR"

    def __str__(self) -> str:
        return str(self.value)
