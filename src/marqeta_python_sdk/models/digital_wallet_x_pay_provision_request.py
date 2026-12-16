from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.digital_wallet_x_pay_provision_request_device_type import DigitalWalletXPayProvisionRequestDeviceType

T = TypeVar("T", bound="DigitalWalletXPayProvisionRequest")


@_attrs_define
class DigitalWalletXPayProvisionRequest:
    """
    Attributes:
        card_token (str): Unique identifier of the card resource to use for the provisioning request.
        device_id (str): Unique identifier of the user's XPay device, as provided by XPay during the provisioning
            process.
        device_type (DigitalWalletXPayProvisionRequestDeviceType): Type of device into which the digital wallet token
            will be provisioned.
        provisioning_app_version (str): Version of the application making the provisioning request.
            Used for debugging and fraud prevention.
        token_requestor_id (str): Unique numerical identifier of the digital wallet token requestor within the card
            network.
            These ID numbers map to `token_requestor_name` field values as follows:

            *Mastercard*

            * 50110030273 – `APPLE_PAY`
            * 50120834693 – `ANDROID_PAY`
            * 50139059239 – `SAMSUNG_PAY`

            *Visa*

            * 40010030273 – `APPLE_PAY`
            * 40010075001 – `ANDROID_PAY`
            * 40010043095 – `SAMSUNG_PAY`
            * 40010075196 – `MICROSOFT_PAY`
            * 40010075338 – `VISA_CHECKOUT`
            * 40010075449 – `FACEBOOK`
            * 40010075839 – `NETFLIX`
            * 40010077056 – `FITBIT_PAY`
            * 40010069887 – `GARMIN_PAY`
        wallet_account_id (str): User's XPay account identifier, as provided by XPay during the provisioning process.
    """

    card_token: str
    device_id: str
    device_type: DigitalWalletXPayProvisionRequestDeviceType
    provisioning_app_version: str
    token_requestor_id: str
    wallet_account_id: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        card_token = self.card_token

        device_id = self.device_id

        device_type = self.device_type.value

        provisioning_app_version = self.provisioning_app_version

        token_requestor_id = self.token_requestor_id

        wallet_account_id = self.wallet_account_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "card_token": card_token,
                "device_id": device_id,
                "device_type": device_type,
                "provisioning_app_version": provisioning_app_version,
                "token_requestor_id": token_requestor_id,
                "wallet_account_id": wallet_account_id,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        card_token = d.pop("card_token")

        device_id = d.pop("device_id")

        device_type = DigitalWalletXPayProvisionRequestDeviceType(d.pop("device_type"))

        provisioning_app_version = d.pop("provisioning_app_version")

        token_requestor_id = d.pop("token_requestor_id")

        wallet_account_id = d.pop("wallet_account_id")

        digital_wallet_x_pay_provision_request = cls(
            card_token=card_token,
            device_id=device_id,
            device_type=device_type,
            provisioning_app_version=provisioning_app_version,
            token_requestor_id=token_requestor_id,
            wallet_account_id=wallet_account_id,
        )

        digital_wallet_x_pay_provision_request.additional_properties = d
        return digital_wallet_x_pay_provision_request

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
