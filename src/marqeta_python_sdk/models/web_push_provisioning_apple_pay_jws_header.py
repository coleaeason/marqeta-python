from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="WebPushProvisioningApplePayJWSHeader")


@_attrs_define
class WebPushProvisioningApplePayJWSHeader:
    """Contains header data for the JWS object.

    Attributes:
        kid (str): Unique identifier of the JSON Web Signature (JWS) public key of the key pair used to generate the
            signature. Example: 8dc7aed4-29e3-41e4-9cdb-673a05e6615c.
    """

    kid: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        kid = self.kid

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "kid": kid,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        kid = d.pop("kid")

        web_push_provisioning_apple_pay_jws_header = cls(
            kid=kid,
        )

        web_push_provisioning_apple_pay_jws_header.additional_properties = d
        return web_push_provisioning_apple_pay_jws_header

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
