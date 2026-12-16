from enum import Enum


class PinRevealRequestCardholderVerificationMethod(str, Enum):
    BIOMETRIC_FACE = "BIOMETRIC_FACE"
    BIOMETRIC_FINGERPRINT = "BIOMETRIC_FINGERPRINT"
    EXP_CVV = "EXP_CVV"
    LOGIN = "LOGIN"
    OTHER = "OTHER"
    OTP = "OTP"
    OTP_CVV = "OTP_CVV"

    def __str__(self) -> str:
        return str(self.value)
