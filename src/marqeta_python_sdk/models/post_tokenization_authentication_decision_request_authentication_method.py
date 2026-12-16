from enum import Enum


class PostTokenizationAuthenticationDecisionRequestAuthenticationMethod(str, Enum):
    ISSUER_APPLICATION = "Issuer Application"
    WEB_PORTAL = "Web Portal"

    def __str__(self) -> str:
        return str(self.value)
