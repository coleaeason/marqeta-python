from enum import Enum


class AdsIdentificationType(str, Enum):
    CCD = "CCD"
    CE = "CE"
    CIE = "CIE"
    COI = "COI"
    CPF = "CPF"
    DL = "DL"
    DNI = "DNI"
    DPI = "DPI"
    FFAA = "FFAA"
    FFPP = "FFPP"
    NIDN = "NIDN"
    PASSPORT = "PASSPORT"
    PN = "PN"
    PTP = "PTP"

    def __str__(self) -> str:
        return str(self.value)
