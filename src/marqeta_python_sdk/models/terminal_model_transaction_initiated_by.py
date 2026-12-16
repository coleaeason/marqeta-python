from enum import Enum


class TerminalModelTransactionInitiatedBy(str, Enum):
    CONSUMER = "CONSUMER"
    MARQETA = "MARQETA"
    MERCHANT = "MERCHANT"
    NETWORK = "NETWORK"
    UNKNOWN = "UNKNOWN"

    def __str__(self) -> str:
        return str(self.value)
