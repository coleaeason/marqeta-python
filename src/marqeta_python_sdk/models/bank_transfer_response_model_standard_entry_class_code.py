from enum import Enum


class BankTransferResponseModelStandardEntryClassCode(str, Enum):
    CCD = "CCD"
    PPD = "PPD"
    WEB = "WEB"

    def __str__(self) -> str:
        return str(self.value)
