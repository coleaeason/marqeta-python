from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.web_push_provisioning_apple_pay_jws_model import WebPushProvisioningApplePayJWSModel


T = TypeVar("T", bound="WebPushProvisioningApplePayJWTResponse")


@_attrs_define
class WebPushProvisioningApplePayJWTResponse:
    """
    Attributes:
        jws (WebPushProvisioningApplePayJWSModel): Object containing JSON Web Signature (JWS) data.
        state (str): Unique state associated with the digital wallet token.
            The Marqeta platform returns a universally unique identifier (UUID) in this field. Example:
            e2675f06-7e4d-11ec-90d6-0242ac120003.
    """

    jws: WebPushProvisioningApplePayJWSModel
    state: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        jws = self.jws.to_dict()

        state = self.state

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "jws": jws,
                "state": state,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.web_push_provisioning_apple_pay_jws_model import WebPushProvisioningApplePayJWSModel

        d = dict(src_dict)
        jws = WebPushProvisioningApplePayJWSModel.from_dict(d.pop("jws"))

        state = d.pop("state")

        web_push_provisioning_apple_pay_jwt_response = cls(
            jws=jws,
            state=state,
        )

        web_push_provisioning_apple_pay_jwt_response.additional_properties = d
        return web_push_provisioning_apple_pay_jwt_response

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
