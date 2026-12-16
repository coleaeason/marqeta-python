from enum import Enum


class PaymentScheduleCreateReqPaymentDay(str, Enum):
    PAYMENT_DUE_DAY = "PAYMENT_DUE_DAY"

    def __str__(self) -> str:
        return str(self.value)
