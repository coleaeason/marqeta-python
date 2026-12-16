from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.web_push_provisioning_apple_pay_jws_header import WebPushProvisioningApplePayJWSHeader


T = TypeVar("T", bound="WebPushProvisioningApplePayJWSModel")


@_attrs_define
class WebPushProvisioningApplePayJWSModel:
    """Object containing JSON Web Signature (JWS) data.

    Attributes:
        header (WebPushProvisioningApplePayJWSHeader): Contains header data for the JWS object.
        payload (str): JSON Web Signature (JWS) message payload.
        protected (str): Contains header parameters that are integrity-protected by the JSON Web Signature (JWS).
        signature (str): The JSON Web Signature (JWS). Example:
            5lD1znG2DD2DytqGUcSDOwJQMYbCGDCCCiXxyhpC1zOWTH1Y6jUJFAupl0jEud9nUvw3mmpuSt6zcAE1r4yb0w.
    """

    header: WebPushProvisioningApplePayJWSHeader
    payload: str
    protected: str
    signature: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        header = self.header.to_dict()

        payload = self.payload

        protected = self.protected

        signature = self.signature

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "header": header,
                "payload": payload,
                "protected": protected,
                "signature": signature,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.web_push_provisioning_apple_pay_jws_header import WebPushProvisioningApplePayJWSHeader

        d = dict(src_dict)
        header = WebPushProvisioningApplePayJWSHeader.from_dict(d.pop("header"))

        payload = d.pop("payload")

        protected = d.pop("protected")

        signature = d.pop("signature")

        web_push_provisioning_apple_pay_jws_model = cls(
            header=header,
            payload=payload,
            protected=protected,
            signature=signature,
        )

        web_push_provisioning_apple_pay_jws_model.additional_properties = d
        return web_push_provisioning_apple_pay_jws_model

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
