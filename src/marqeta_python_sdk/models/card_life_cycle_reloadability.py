from enum import Enum


class CardLifeCycleReloadability(str, Enum):
    NON_RELOADABLE = "NON_RELOADABLE"
    RELOADABLE = "RELOADABLE"
    SINGLE_USE_VIRTUAL = "SINGLE_USE_VIRTUAL"

    def __str__(self) -> str:
        return str(self.value)
