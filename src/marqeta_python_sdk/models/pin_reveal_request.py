from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.pin_reveal_request_cardholder_verification_method import PinRevealRequestCardholderVerificationMethod

T = TypeVar("T", bound="PinRevealRequest")


@_attrs_define
class PinRevealRequest:
    """
    Attributes:
        cardholder_verification_method (PinRevealRequestCardholderVerificationMethod): The supplemental method used to
            verify the cardholder's identity before revealing the card's personal identification number (PIN).

            The possible cardholder verification methods are:

            * *BIOMETRIC_FACE:* In-app authentication via facial recognition
            * *BIOMETRIC_FINGERPRINT:* In-app authentication via biometric fingerprint
            * *EXP_CVV:* In-app authentication by entering the card's expiration date and card verification value (CVV)
            * *LOGIN:* In-app authentication by re-entering the app password
            * *OTP:* Two-factor authentication involving a one-time password (OTP)
            * *OTP_CVV:* Two-factor authentication involving the card's CVV and an OTP
            * *OTHER:* Authentication that relies on other secure methods
        control_token (str): Unique value generated as a result of issuing a `POST` request to the `/pins/controltoken`
            endpoint.
            This value cannot be updated.
    """

    cardholder_verification_method: PinRevealRequestCardholderVerificationMethod
    control_token: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        cardholder_verification_method = self.cardholder_verification_method.value

        control_token = self.control_token

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "cardholder_verification_method": cardholder_verification_method,
                "control_token": control_token,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        cardholder_verification_method = PinRevealRequestCardholderVerificationMethod(
            d.pop("cardholder_verification_method")
        )

        control_token = d.pop("control_token")

        pin_reveal_request = cls(
            cardholder_verification_method=cardholder_verification_method,
            control_token=control_token,
        )

        pin_reveal_request.additional_properties = d
        return pin_reveal_request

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
