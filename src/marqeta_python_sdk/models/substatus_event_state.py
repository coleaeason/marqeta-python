from enum import Enum


class SubstatusEventState(str, Enum):
    ACTIVE = "ACTIVE"
    BANKRUPTCY_FILED = "BANKRUPTCY_FILED"
    DECEASED_REPORTED = "DECEASED_REPORTED"
    FRAUD_REPORTED = "FRAUD_REPORTED"

    def __str__(self) -> str:
        return str(self.value)
