from enum import Enum


class PostTokenizationAuthenticationDecisionRequestDecision(str, Enum):
    FAILED = "FAILED"
    SUCCESS = "SUCCESS"

    def __str__(self) -> str:
        return str(self.value)
