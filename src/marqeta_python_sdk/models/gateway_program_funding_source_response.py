from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.gateway_program_funding_source_response_custom_header import (
        GatewayProgramFundingSourceResponseCustomHeader,
    )
    from ..models.oauth_token_provider import OauthTokenProvider


T = TypeVar("T", bound="GatewayProgramFundingSourceResponse")


@_attrs_define
class GatewayProgramFundingSourceResponse:
    """
    Attributes:
        account (str):
        basic_auth_password (str): 50 char max. Required if URL is present. Minimum 20 chars with upper and lowercase
            letters, numbers, and symbols
        basic_auth_username (str): 50 char max. Required if URL is present
        created_time (datetime.datetime):
        custom_header (GatewayProgramFundingSourceResponseCustomHeader): Custom headers to be passed along with request
        last_modified_time (datetime.datetime):
        name (str):
        timeout_millis (int): Total timeout in milliseconds for gateway processing
        token (str):
        url (str): 250 char max. Empty string (disabled). Must be HTTPS.
        use_mtls (bool): Use MTLS for funding request Default: False.
        version (str):
        active (bool | Unset):
        oauth_token_provider (OauthTokenProvider | Unset):
    """

    account: str
    basic_auth_password: str
    basic_auth_username: str
    created_time: datetime.datetime
    custom_header: GatewayProgramFundingSourceResponseCustomHeader
    last_modified_time: datetime.datetime
    name: str
    timeout_millis: int
    token: str
    url: str
    version: str
    use_mtls: bool = False
    active: bool | Unset = UNSET
    oauth_token_provider: OauthTokenProvider | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        account = self.account

        basic_auth_password = self.basic_auth_password

        basic_auth_username = self.basic_auth_username

        created_time = self.created_time.isoformat()

        custom_header = self.custom_header.to_dict()

        last_modified_time = self.last_modified_time.isoformat()

        name = self.name

        timeout_millis = self.timeout_millis

        token = self.token

        url = self.url

        use_mtls = self.use_mtls

        version = self.version

        active = self.active

        oauth_token_provider: dict[str, Any] | Unset = UNSET
        if not isinstance(self.oauth_token_provider, Unset):
            oauth_token_provider = self.oauth_token_provider.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "account": account,
                "basic_auth_password": basic_auth_password,
                "basic_auth_username": basic_auth_username,
                "created_time": created_time,
                "custom_header": custom_header,
                "last_modified_time": last_modified_time,
                "name": name,
                "timeout_millis": timeout_millis,
                "token": token,
                "url": url,
                "use_mtls": use_mtls,
                "version": version,
            }
        )
        if active is not UNSET:
            field_dict["active"] = active
        if oauth_token_provider is not UNSET:
            field_dict["oauth_token_provider"] = oauth_token_provider

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.gateway_program_funding_source_response_custom_header import (
            GatewayProgramFundingSourceResponseCustomHeader,
        )
        from ..models.oauth_token_provider import OauthTokenProvider

        d = dict(src_dict)
        account = d.pop("account")

        basic_auth_password = d.pop("basic_auth_password")

        basic_auth_username = d.pop("basic_auth_username")

        created_time = datetime.datetime.fromisoformat(d.pop("created_time"))

        custom_header = GatewayProgramFundingSourceResponseCustomHeader.from_dict(d.pop("custom_header"))

        last_modified_time = datetime.datetime.fromisoformat(d.pop("last_modified_time"))

        name = d.pop("name")

        timeout_millis = d.pop("timeout_millis")

        token = d.pop("token")

        url = d.pop("url")

        use_mtls = d.pop("use_mtls")

        version = d.pop("version")

        active = d.pop("active", UNSET)

        _oauth_token_provider = d.pop("oauth_token_provider", UNSET)
        oauth_token_provider: OauthTokenProvider | Unset
        if isinstance(_oauth_token_provider, Unset):
            oauth_token_provider = UNSET
        else:
            oauth_token_provider = OauthTokenProvider.from_dict(_oauth_token_provider)

        gateway_program_funding_source_response = cls(
            account=account,
            basic_auth_password=basic_auth_password,
            basic_auth_username=basic_auth_username,
            created_time=created_time,
            custom_header=custom_header,
            last_modified_time=last_modified_time,
            name=name,
            timeout_millis=timeout_millis,
            token=token,
            url=url,
            use_mtls=use_mtls,
            version=version,
            active=active,
            oauth_token_provider=oauth_token_provider,
        )

        gateway_program_funding_source_response.additional_properties = d
        return gateway_program_funding_source_response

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
