from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.digital_wallet_apple_pay_provision_request_device_type import (
    DigitalWalletApplePayProvisionRequestDeviceType,
)

T = TypeVar("T", bound="DigitalWalletApplePayProvisionRequest")


@_attrs_define
class DigitalWalletApplePayProvisionRequest:
    """
    Attributes:
        card_token (str): Unique identifier of the card resource to use for the provisioning request.
        certificates (list[str]): Base64-encoded leaf and sub-CA certificates provided by Apple.

            The first element of the array should be the leaf certificate, followed by the sub-CA.
        device_type (DigitalWalletApplePayProvisionRequestDeviceType): Type of device into which the digital wallet
            token will be provisioned.
        nonce (str): One-time-use nonce provided by Apple for security purposes.
        nonce_signature (str): Apple-provided signature to the nonce.
        provisioning_app_version (str): Version of the application making the provisioning request.
            Used for debugging and fraud prevention.
    """

    card_token: str
    certificates: list[str]
    device_type: DigitalWalletApplePayProvisionRequestDeviceType
    nonce: str
    nonce_signature: str
    provisioning_app_version: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        card_token = self.card_token

        certificates = self.certificates

        device_type = self.device_type.value

        nonce = self.nonce

        nonce_signature = self.nonce_signature

        provisioning_app_version = self.provisioning_app_version

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "card_token": card_token,
                "certificates": certificates,
                "device_type": device_type,
                "nonce": nonce,
                "nonce_signature": nonce_signature,
                "provisioning_app_version": provisioning_app_version,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        card_token = d.pop("card_token")

        certificates = cast(list[str], d.pop("certificates"))

        device_type = DigitalWalletApplePayProvisionRequestDeviceType(d.pop("device_type"))

        nonce = d.pop("nonce")

        nonce_signature = d.pop("nonce_signature")

        provisioning_app_version = d.pop("provisioning_app_version")

        digital_wallet_apple_pay_provision_request = cls(
            card_token=card_token,
            certificates=certificates,
            device_type=device_type,
            nonce=nonce,
            nonce_signature=nonce_signature,
            provisioning_app_version=provisioning_app_version,
        )

        digital_wallet_apple_pay_provision_request.additional_properties = d
        return digital_wallet_apple_pay_provision_request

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
