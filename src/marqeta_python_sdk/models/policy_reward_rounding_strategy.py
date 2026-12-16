from enum import Enum


class PolicyRewardRoundingStrategy(str, Enum):
    ROUND_DOWN = "ROUND_DOWN"
    ROUND_HALF_EVEN = "ROUND_HALF_EVEN"
    ROUND_HALF_EVEN_WHOLE = "ROUND_HALF_EVEN_WHOLE"
    ROUND_UP = "ROUND_UP"

    def __str__(self) -> str:
        return str(self.value)
