from enum import Enum


class CardholderVerificationResult(str, Enum):
    FAIL = "Fail"
    NOT_PRESENT = "not present"
    PASS = "Pass"

    def __str__(self) -> str:
        return str(self.value)
