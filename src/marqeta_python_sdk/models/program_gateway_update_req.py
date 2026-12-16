from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.program_gateway_custom_header_create_req import ProgramGatewayCustomHeaderCreateReq


T = TypeVar("T", bound="ProgramGatewayUpdateReq")


@_attrs_define
class ProgramGatewayUpdateReq:
    """Contains information relevant to updating a Program Gateway.

    Attributes:
        active (bool | Unset): Indicates whether the Program Gateway is active. Default: True.
        basic_auth_password (str | Unset): Basic Authentication password for authenticating your environment.
        basic_auth_username (str | Unset): Basic Authentication username for authenticating your environment.
        custom_header (ProgramGatewayCustomHeaderCreateReq | Unset): Additional custom information included in the HTTP
            header.
            For example, this might contain security information, along with Basic Authentication, when making a Program
            Gateway request.
            Custom headers also appear in the associated webhook's notifications.
        mtls (bool | Unset): Indicates whether the Program Gateway uses mutual Transport Layer Security (mTLS). Default:
            False.
        name (str | Unset): Name of the Program Gateway.
        timeout_millis (int | Unset): Total timeout for Program Gateway calls, in milliseconds.
        token (str | Unset): Unique identifier of the Program Gateway.
        url (str | Unset): URL of the Program Gateway endpoint hosted in your environment and configured to receive
            authorization requests made by the Marqeta platform.
            Must be HTTPS.
    """

    active: bool | Unset = True
    basic_auth_password: str | Unset = UNSET
    basic_auth_username: str | Unset = UNSET
    custom_header: ProgramGatewayCustomHeaderCreateReq | Unset = UNSET
    mtls: bool | Unset = False
    name: str | Unset = UNSET
    timeout_millis: int | Unset = UNSET
    token: str | Unset = UNSET
    url: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        active = self.active

        basic_auth_password = self.basic_auth_password

        basic_auth_username = self.basic_auth_username

        custom_header: dict[str, Any] | Unset = UNSET
        if not isinstance(self.custom_header, Unset):
            custom_header = self.custom_header.to_dict()

        mtls = self.mtls

        name = self.name

        timeout_millis = self.timeout_millis

        token = self.token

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
        if url is not UNSET:
            field_dict["url"] = url

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.program_gateway_custom_header_create_req import ProgramGatewayCustomHeaderCreateReq

        d = dict(src_dict)
        active = d.pop("active", UNSET)

        basic_auth_password = d.pop("basic_auth_password", UNSET)

        basic_auth_username = d.pop("basic_auth_username", UNSET)

        _custom_header = d.pop("custom_header", UNSET)
        custom_header: ProgramGatewayCustomHeaderCreateReq | Unset
        if isinstance(_custom_header, Unset):
            custom_header = UNSET
        else:
            custom_header = ProgramGatewayCustomHeaderCreateReq.from_dict(_custom_header)

        mtls = d.pop("mtls", UNSET)

        name = d.pop("name", UNSET)

        timeout_millis = d.pop("timeout_millis", UNSET)

        token = d.pop("token", UNSET)

        url = d.pop("url", UNSET)

        program_gateway_update_req = cls(
            active=active,
            basic_auth_password=basic_auth_password,
            basic_auth_username=basic_auth_username,
            custom_header=custom_header,
            mtls=mtls,
            name=name,
            timeout_millis=timeout_millis,
            token=token,
            url=url,
        )

        program_gateway_update_req.additional_properties = d
        return program_gateway_update_req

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
