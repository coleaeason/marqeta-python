from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.program_gateway_custom_header_response import ProgramGatewayCustomHeaderResponse


T = TypeVar("T", bound="ProgramGatewayResponse")


@_attrs_define
class ProgramGatewayResponse:
    """Contains information relevant to a Credit Program Gateway.

    Attributes:
        active (bool | Unset): Indicates whether the Program Gateway is active. Default: True.
        basic_auth_password (str | Unset): Basic Authentication password for authenticating your environment.
        basic_auth_username (str | Unset): Basic Authentication username for authenticating your environment.
        created_time (datetime.datetime | Unset): Date and time when the Program Gateway was created on Marqeta's credit
            platform, in UTC.
        custom_header (ProgramGatewayCustomHeaderResponse | Unset): Additional custom information included in the HTTP
            header.
        mtls (bool | Unset): Indicates whether the Program Gateway uses mutual Transport Layer Security (mTLS).
        name (str | Unset): Name of the Program Gateway.
        timeout_millis (int | Unset): Total timeout for Program Gateway calls, in milliseconds.
        token (str | Unset): Unique identifier of the Program Gateway.
        updated_time (datetime.datetime | Unset): Date and time when the Program Gateway was last updated on Marqeta's
            credit platform, in UTC.
        url (str | Unset): URL of the Program Gateway endpoint hosted in your environment and configured to receive
            authorization requests made by the Marqeta platform.
    """

    active: bool | Unset = True
    basic_auth_password: str | Unset = UNSET
    basic_auth_username: str | Unset = UNSET
    created_time: datetime.datetime | Unset = UNSET
    custom_header: ProgramGatewayCustomHeaderResponse | Unset = UNSET
    mtls: bool | Unset = UNSET
    name: str | Unset = UNSET
    timeout_millis: int | Unset = UNSET
    token: str | Unset = UNSET
    updated_time: datetime.datetime | Unset = UNSET
    url: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        active = self.active

        basic_auth_password = self.basic_auth_password

        basic_auth_username = self.basic_auth_username

        created_time: str | Unset = UNSET
        if not isinstance(self.created_time, Unset):
            created_time = self.created_time.isoformat()

        custom_header: dict[str, Any] | Unset = UNSET
        if not isinstance(self.custom_header, Unset):
            custom_header = self.custom_header.to_dict()

        mtls = self.mtls

        name = self.name

        timeout_millis = self.timeout_millis

        token = self.token

        updated_time: str | Unset = UNSET
        if not isinstance(self.updated_time, Unset):
            updated_time = self.updated_time.isoformat()

        url = self.url

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if active is not UNSET:
            field_dict["active"] = active
        if basic_auth_password is not UNSET:
            field_dict["basic_auth_password"] = basic_auth_password
        if basic_auth_username is not UNSET:
            field_dict["basic_auth_username"] = basic_auth_username
        if created_time is not UNSET:
            field_dict["created_time"] = created_time
        if custom_header is not UNSET:
            field_dict["custom_header"] = custom_header
        if mtls is not UNSET:
            field_dict["mtls"] = mtls
        if name is not UNSET:
            field_dict["name"] = name
        if timeout_millis is not UNSET:
            field_dict["timeout_millis"] = timeout_millis
        if token is not UNSET:
            field_dict["token"] = token
        if updated_time is not UNSET:
            field_dict["updated_time"] = updated_time
        if url is not UNSET:
            field_dict["url"] = url

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.program_gateway_custom_header_response import ProgramGatewayCustomHeaderResponse

        d = dict(src_dict)
        active = d.pop("active", UNSET)

        basic_auth_password = d.pop("basic_auth_password", UNSET)

        basic_auth_username = d.pop("basic_auth_username", UNSET)

        _created_time = d.pop("created_time", UNSET)
        created_time: datetime.datetime | Unset
        if isinstance(_created_time, Unset):
            created_time = UNSET
        else:
            created_time = datetime.datetime.fromisoformat(_created_time)

        _custom_header = d.pop("custom_header", UNSET)
        custom_header: ProgramGatewayCustomHeaderResponse | Unset
        if isinstance(_custom_header, Unset):
            custom_header = UNSET
        else:
            custom_header = ProgramGatewayCustomHeaderResponse.from_dict(_custom_header)

        mtls = d.pop("mtls", UNSET)

        name = d.pop("name", UNSET)

        timeout_millis = d.pop("timeout_millis", UNSET)

        token = d.pop("token", UNSET)

        _updated_time = d.pop("updated_time", UNSET)
        updated_time: datetime.datetime | Unset
        if isinstance(_updated_time, Unset):
            updated_time = UNSET
        else:
            updated_time = datetime.datetime.fromisoformat(_updated_time)

        url = d.pop("url", UNSET)

        program_gateway_response = cls(
            active=active,
            basic_auth_password=basic_auth_password,
            basic_auth_username=basic_auth_username,
            created_time=created_time,
            custom_header=custom_header,
            mtls=mtls,
            name=name,
            timeout_millis=timeout_millis,
            token=token,
            updated_time=updated_time,
            url=url,
        )

        program_gateway_response.additional_properties = d
        return program_gateway_response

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
