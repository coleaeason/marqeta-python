from enum import Enum


class PosTerminalAttendance(str, Enum):
    ATTENDED = "ATTENDED"
    MOBILE_REMOTE = "MOBILE_REMOTE"
    NO_TERMINAL = "NO_TERMINAL"
    TRANSIT_ACCESS_TERMINAL = "TRANSIT_ACCESS_TERMINAL"
    UNATTENDED = "UNATTENDED"
    UNSPECIFIED = "UNSPECIFIED"

    def __str__(self) -> str:
        return str(self.value)
