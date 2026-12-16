from enum import Enum


class DirectDepositTransitionRequestReasonCode(str, Enum):
    R01 = "R01"
    R02 = "R02"
    R03 = "R03"
    R04 = "R04"
    R06 = "R06"
    R08 = "R08"
    R09 = "R09"
    R10 = "R10"
    R11 = "R11"
    R14 = "R14"
    R15 = "R15"
    R16 = "R16"
    R17 = "R17"
    R18 = "R18"
    R20 = "R20"
    R23 = "R23"
    R24 = "R24"
    R29 = "R29"

    def __str__(self) -> str:
        return str(self.value)
