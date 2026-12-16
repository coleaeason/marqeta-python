from enum import Enum


class BusinessIncorporationIncorporationType(str, Enum):
    ASSOCIATION = "ASSOCIATION"
    CHARITY = "CHARITY"
    COOPERATIVE = "COOPERATIVE"
    CORPORATION = "CORPORATION"
    FINANCIAL_OR_CREDIT_INSTITUTION = "FINANCIAL_OR_CREDIT_INSTITUTION"
    FOUNDATION = "FOUNDATION"
    LLC = "LLC"
    OTHER = "OTHER"
    PARTNERSHIP = "PARTNERSHIP"
    SOLE_PROPRIETORSHIP = "SOLE_PROPRIETORSHIP"
    TRUST = "TRUST"

    def __str__(self) -> str:
        return str(self.value)
