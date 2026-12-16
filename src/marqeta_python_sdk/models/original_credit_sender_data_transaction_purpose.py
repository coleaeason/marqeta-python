from enum import Enum


class OriginalCreditSenderDataTransactionPurpose(str, Enum):
    CRYPTO_CURRENCY = "crypto_currency"
    EDUCATION = "education"
    EMERGENCY_NEED = "emergency_need"
    FAMILY_SUPPORT = "family_support"
    GIFTS = "gifts"
    LABOR_TRANSFERS = "labor_transfers"
    LENDING = "lending"
    MEDICAL_TREATMENT = "medical_treatment"
    OTHER = "other"
    SALARY = "salary"
    SAVINGS = "savings"
    TRAVEL = "travel"

    def __str__(self) -> str:
        return str(self.value)
