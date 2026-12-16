from enum import Enum


class IdentificationResponseModelType(str, Enum):
    BUSINESS_NUMBER = "BUSINESS_NUMBER"
    BUSINESS_TAX_ID = "BUSINESS_TAX_ID"
    DRIVERS_LICENSE = "DRIVERS_LICENSE"
    NIN = "NIN"
    PASSPORT_NUMBER = "PASSPORT_NUMBER"
    SIN = "SIN"
    SSN = "SSN"
    TAXPAYER_REFERENCE = "TAXPAYER_REFERENCE"
    TIN = "TIN"

    def __str__(self) -> str:
        return str(self.value)
