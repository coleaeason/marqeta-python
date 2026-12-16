from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.program_gateway_custom_header_create_req import ProgramGatewayCustomHeaderCreateReq


T = TypeVar("T", bound="ProgramGatewayCreateReq")


@_attrs_define
class ProgramGatewayCreateReq:
    """Contains information relevant to creating a Credit Program Gateway.

    Attributes:
        basic_auth_password (str): Basic Authentication password for authenticating your environment.
        basic_auth_username (str): Basic Authentication username for authenticating your environment.
        name (str): Name of the Program Gateway.
        url (str): URL of the Program Gateway endpoint hosted in your environment and configured to receive
            authorization requests made by the Marqeta platform.
            Must be HTTPS.
        active (bool | Unset): Indicates whether the Program Gateway is active. Default: True.
        custom_header (ProgramGatewayCustomHeaderCreateReq | Unset): Additional custom information included in the HTTP
            header.
            For example, this might contain security information, along with Basic Authentication, when making a Program
            Gateway request.
            Custom headers also appear in the associated webhook's notifications.
        mtls (bool | Unset): Indicates whether the Program Gateway uses mutual Transport Layer Security (mTLS). Default:
            False.
        timeout_millis (int | Unset): Total timeout for Program Gateway calls, in milliseconds. Default: 2000.
        token (str | Unset): Unique identifier of the Program Gateway.

            If you do not include a token, the system generates one automatically.
            As this token is necessary for use in other calls, it is recommended that you define a simple and easy to
            remember string rather than letting the system generate a token for you.
            This value cannot be updated.
    """

    basic_auth_password: str
    basic_auth_username: str
    name: str
    url: str
    active: bool | Unset = True
    custom_header: ProgramGatewayCustomHeaderCreateReq | Unset = UNSET
    mtls: bool | Unset = False
    timeout_millis: int | Unset = 2000
    token: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        basic_auth_password = self.basic_auth_password

        basic_auth_username = self.basic_auth_username

        name = self.name

        url = self.url

        active = self.active

        custom_header: dict[str, Any] | Unset = UNSET
        if not isinstance(self.custom_header, Unset):
            custom_header = self.custom_header.to_dict()

        mtls = self.mtls

        timeout_millis = self.timeout_millis

        token = self.token

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "basic_auth_password": basic_auth_password,
                "basic_auth_username": basic_auth_username,
                "name": name,
                "url": url,
            }
        )
        if active is not UNSET:
            field_dict["active"] = active
        if custom_header is not UNSET:
            field_dict["custom_header"] = custom_header
        if mtls is not UNSET:
            field_dict["mtls"] = mtls
        if timeout_millis is not UNSET:
            field_dict["timeout_millis"] = timeout_millis
        if token is not UNSET:
            field_dict["token"] = token

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.program_gateway_custom_header_create_req import ProgramGatewayCustomHeaderCreateReq

        d = dict(src_dict)
        basic_auth_password = d.pop("basic_auth_password")

        basic_auth_username = d.pop("basic_auth_username")

        name = d.pop("name")

        url = d.pop("url")

        active = d.pop("active", UNSET)

        _custom_header = d.pop("custom_header", UNSET)
        custom_header: ProgramGatewayCustomHeaderCreateReq | Unset
        if isinstance(_custom_header, Unset):
            custom_header = UNSET
        else:
            custom_header = ProgramGatewayCustomHeaderCreateReq.from_dict(_custom_header)

        mtls = d.pop("mtls", UNSET)

        timeout_millis = d.pop("timeout_millis", UNSET)

        token = d.pop("token", UNSET)

        program_gateway_create_req = cls(
            basic_auth_password=basic_auth_password,
            basic_auth_username=basic_auth_username,
            name=name,
            url=url,
            active=active,
            custom_header=custom_header,
            mtls=mtls,
            timeout_millis=timeout_millis,
            token=token,
        )

        program_gateway_create_req.additional_properties = d
        return program_gateway_create_req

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
