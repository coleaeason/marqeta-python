from enum import Enum


class OauthTokenProviderAuthenticationMethod(str, Enum):
    CLIENT_SECRET_POST = "CLIENT_SECRET_POST"

    def __str__(self) -> str:
        return str(self.value)
