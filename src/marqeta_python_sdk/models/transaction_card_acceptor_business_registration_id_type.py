from enum import Enum


class TransactionCardAcceptorBusinessRegistrationIdType(str, Enum):
    COMPANY_REGISTRATION_IDENTIFICATION = "company_registration_identification"
    DEFAULT_VALUE = "default_value"
    NATIONAL_IDENTIFICATION = "national_identification"
    PASSPORT = "passport"
    TAX_REGISTRATION_IDENTIFICATION = "tax_registration_identification"
    UNSPECIFIED = "unspecified"

    def __str__(self) -> str:
        return str(self.value)
