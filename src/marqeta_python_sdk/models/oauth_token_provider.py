from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.oauth_token_provider_authentication_method import OauthTokenProviderAuthenticationMethod
from ..types import UNSET, Unset

T = TypeVar("T", bound="OauthTokenProvider")


@_attrs_define
class OauthTokenProvider:
    """
    Attributes:
        authentication_method (OauthTokenProviderAuthenticationMethod): authentication_method
        client_id (str): OAuth client ID – write-only, persisted to Secrets Manager
        url (str): Token endpoint URL for the OAuth provider
        audience (str | Unset): OAuth audience claim sent in the client-credentials token request
        client_secret (str | Unset): OAuth client secret – write-only, never returned in GET responses
        scope (str | Unset): OAuth scope(s) to request from the token endpoint
        token_max_life_minutes (int | Unset): Maximum lifetime in minutes for cached access tokens; uses service default
            when omitted
    """

    authentication_method: OauthTokenProviderAuthenticationMethod
    client_id: str
    url: str
    audience: str | Unset = UNSET
    client_secret: str | Unset = UNSET
    scope: str | Unset = UNSET
    token_max_life_minutes: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        authentication_method = self.authentication_method.value

        client_id = self.client_id

        url = self.url

        audience = self.audience

        client_secret = self.client_secret

        scope = self.scope

        token_max_life_minutes = self.token_max_life_minutes

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "authentication_method": authentication_method,
                "client_id": client_id,
                "url": url,
            }
        )
        if audience is not UNSET:
            field_dict["audience"] = audience
        if client_secret is not UNSET:
            field_dict["client_secret"] = client_secret
        if scope is not UNSET:
            field_dict["scope"] = scope
        if token_max_life_minutes is not UNSET:
            field_dict["token_max_life_minutes"] = token_max_life_minutes

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        authentication_method = OauthTokenProviderAuthenticationMethod(d.pop("authentication_method"))

        client_id = d.pop("client_id")

        url = d.pop("url")

        audience = d.pop("audience", UNSET)

        client_secret = d.pop("client_secret", UNSET)

        scope = d.pop("scope", UNSET)

        token_max_life_minutes = d.pop("token_max_life_minutes", UNSET)

        oauth_token_provider = cls(
            authentication_method=authentication_method,
            client_id=client_id,
            url=url,
            audience=audience,
            client_secret=client_secret,
            scope=scope,
            token_max_life_minutes=token_max_life_minutes,
        )

        oauth_token_provider.additional_properties = d
        return oauth_token_provider

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
