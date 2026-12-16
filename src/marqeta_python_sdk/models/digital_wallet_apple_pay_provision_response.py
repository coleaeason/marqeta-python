from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="DigitalWalletApplePayProvisionResponse")


@_attrs_define
class DigitalWalletApplePayProvisionResponse:
    """
    Attributes:
        activation_data (str): Cryptographic one-time passcode conforming to the payment network operator or service
            provider specifications.
        card_token (str): Unique identifier of the card resource to use for the provisioning request.
        created_time (datetime.datetime): Date and time when the digital wallet provisioning request was created, in
            UTC.
        encrypted_pass_data (str): Payload encrypted with a shared key derived from the Apple Public Certificates and
            the generated ephemeral private key.
        ephemeral_public_key (str): Ephemeral public key used for the provisioning attempt.
        last_modified_time (datetime.datetime): Date and time when the digital wallet token provisioning request was
            last updated, in UTC.
    """

    activation_data: str
    card_token: str
    created_time: datetime.datetime
    encrypted_pass_data: str
    ephemeral_public_key: str
    last_modified_time: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        activation_data = self.activation_data

        card_token = self.card_token

        created_time = self.created_time.isoformat()

        encrypted_pass_data = self.encrypted_pass_data

        ephemeral_public_key = self.ephemeral_public_key

        last_modified_time = self.last_modified_time.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "activation_data": activation_data,
                "card_token": card_token,
                "created_time": created_time,
                "encrypted_pass_data": encrypted_pass_data,
                "ephemeral_public_key": ephemeral_public_key,
                "last_modified_time": last_modified_time,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        activation_data = d.pop("activation_data")

        card_token = d.pop("card_token")

        created_time = datetime.datetime.fromisoformat(d.pop("created_time"))

        encrypted_pass_data = d.pop("encrypted_pass_data")

        ephemeral_public_key = d.pop("ephemeral_public_key")

        last_modified_time = datetime.datetime.fromisoformat(d.pop("last_modified_time"))

        digital_wallet_apple_pay_provision_response = cls(
            activation_data=activation_data,
            card_token=card_token,
            created_time=created_time,
            encrypted_pass_data=encrypted_pass_data,
            ephemeral_public_key=ephemeral_public_key,
            last_modified_time=last_modified_time,
        )

        digital_wallet_apple_pay_provision_response.additional_properties = d
        return digital_wallet_apple_pay_provision_response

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
