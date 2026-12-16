from enum import Enum


class ClickToPayEnrollRequestCallbackAuthenticationType(str, Enum):
    BASIC_AUTH = "BASIC_AUTH"
    OAUTH_BEARER_TOKEN = "OAUTH_BEARER_TOKEN"

    def __str__(self) -> str:
        return str(self.value)
