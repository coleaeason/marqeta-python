from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.gateway_program_funding_source_update_request_custom_header import (
        GatewayProgramFundingSourceUpdateRequestCustomHeader,
    )
    from ..models.oauth_token_provider import OauthTokenProvider


T = TypeVar("T", bound="GatewayProgramFundingSourceUpdateRequest")


@_attrs_define
class GatewayProgramFundingSourceUpdateRequest:
    """
    Attributes:
        basic_auth_password (str): Required if URL is present; must contain upper and lowercase letters, numbers, and
            symbols
        basic_auth_username (str): Required if URL is present
        url (str): Empty string (disabled); must be HTTPS
        active (bool | Unset):
        custom_header (GatewayProgramFundingSourceUpdateRequestCustomHeader | Unset): Custom headers
        name (str | Unset):
        oauth_token_provider (OauthTokenProvider | Unset):
        timeout_millis (int | Unset): Total timeout in milliseconds for gateway processing
        use_mtls (bool | Unset): Use MTLS for funding request Default: False.
    """

    basic_auth_password: str
    basic_auth_username: str
    url: str
    active: bool | Unset = UNSET
    custom_header: GatewayProgramFundingSourceUpdateRequestCustomHeader | Unset = UNSET
    name: str | Unset = UNSET
    oauth_token_provider: OauthTokenProvider | Unset = UNSET
    timeout_millis: int | Unset = UNSET
    use_mtls: bool | Unset = False
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        basic_auth_password = self.basic_auth_password

        basic_auth_username = self.basic_auth_username

        url = self.url

        active = self.active

        custom_header: dict[str, Any] | Unset = UNSET
        if not isinstance(self.custom_header, Unset):
            custom_header = self.custom_header.to_dict()

        name = self.name

        oauth_token_provider: dict[str, Any] | Unset = UNSET
        if not isinstance(self.oauth_token_provider, Unset):
            oauth_token_provider = self.oauth_token_provider.to_dict()

        timeout_millis = self.timeout_millis

        use_mtls = self.use_mtls

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "basic_auth_password": basic_auth_password,
                "basic_auth_username": basic_auth_username,
                "url": url,
            }
        )
        if active is not UNSET:
            field_dict["active"] = active
        if custom_header is not UNSET:
            field_dict["custom_header"] = custom_header
        if name is not UNSET:
            field_dict["name"] = name
        if oauth_token_provider is not UNSET:
            field_dict["oauth_token_provider"] = oauth_token_provider
        if timeout_millis is not UNSET:
            field_dict["timeout_millis"] = timeout_millis
        if use_mtls is not UNSET:
            field_dict["use_mtls"] = use_mtls

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.gateway_program_funding_source_update_request_custom_header import (
            GatewayProgramFundingSourceUpdateRequestCustomHeader,
        )
        from ..models.oauth_token_provider import OauthTokenProvider

        d = dict(src_dict)
        basic_auth_password = d.pop("basic_auth_password")

        basic_auth_username = d.pop("basic_auth_username")

        url = d.pop("url")

        active = d.pop("active", UNSET)

        _custom_header = d.pop("custom_header", UNSET)
        custom_header: GatewayProgramFundingSourceUpdateRequestCustomHeader | Unset
        if isinstance(_custom_header, Unset):
            custom_header = UNSET
        else:
            custom_header = GatewayProgramFundingSourceUpdateRequestCustomHeader.from_dict(_custom_header)

        name = d.pop("name", UNSET)

        _oauth_token_provider = d.pop("oauth_token_provider", UNSET)
        oauth_token_provider: OauthTokenProvider | Unset
        if isinstance(_oauth_token_provider, Unset):
            oauth_token_provider = UNSET
        else:
            oauth_token_provider = OauthTokenProvider.from_dict(_oauth_token_provider)

        timeout_millis = d.pop("timeout_millis", UNSET)

        use_mtls = d.pop("use_mtls", UNSET)

        gateway_program_funding_source_update_request = cls(
            basic_auth_password=basic_auth_password,
            basic_auth_username=basic_auth_username,
            url=url,
            active=active,
            custom_header=custom_header,
            name=name,
            oauth_token_provider=oauth_token_provider,
            timeout_millis=timeout_millis,
            use_mtls=use_mtls,
        )

        gateway_program_funding_source_update_request.additional_properties = d
        return gateway_program_funding_source_update_request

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
