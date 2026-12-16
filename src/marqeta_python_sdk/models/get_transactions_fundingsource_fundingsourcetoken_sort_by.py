from enum import Enum


class GetTransactionsFundingsourceFundingsourcetokenSortBy(str, Enum):
    CREATED_TIME = "created_time"
    USER_TRANSACTION_TIME = "user_transaction_time"
    VALUE_0 = "-created_time"
    VALUE_2 = "-user_transaction_time"

    def __str__(self) -> str:
        return str(self.value)
