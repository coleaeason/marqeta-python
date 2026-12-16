from enum import Enum


class ListSubStatusesSubstatusesItem(str, Enum):
    BANKRUPTCY = "BANKRUPTCY"
    BLOCKED = "BLOCKED"
    CEASE_AND_DESIST = "CEASE_AND_DESIST"
    DECEASED = "DECEASED"
    FRAUD = "FRAUD"
    HARDSHIP = "HARDSHIP"
    MLA = "MLA"
    OPT_OUT = "OPT_OUT"
    POWER_OF_ATTORNEY = "POWER_OF_ATTORNEY"
    SCRA = "SCRA"

    def __str__(self) -> str:
        return str(self.value)
