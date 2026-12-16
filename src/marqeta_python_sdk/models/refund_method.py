from enum import Enum


class RefundMethod(str, Enum):
    ACH = "ACH"
    CHECK = "CHECK"

    def __str__(self) -> str:
        return str(self.value)
