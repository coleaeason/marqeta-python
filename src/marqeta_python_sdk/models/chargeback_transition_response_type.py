from enum import Enum


class ChargebackTransitionResponseType(str, Enum):
    ARBITRATION = "arbitration"
    CASE_LOST = "case.lost"
    CASE_WON = "case.won"
    INITIATED = "initiated"
    NETWORK_REJECTED = "network.rejected"
    PREARBITRATION = "prearbitration"
    REPRESENTMENT = "representment"
    WRITTEN_OFF_ISSUER = "written.off.issuer"
    WRITTEN_OFF_PROGRAM = "written.off.program"

    def __str__(self) -> str:
        return str(self.value)
