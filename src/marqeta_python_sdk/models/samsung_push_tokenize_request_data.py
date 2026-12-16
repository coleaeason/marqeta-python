from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="SamsungPushTokenizeRequestData")


@_attrs_define
class SamsungPushTokenizeRequestData:
    """Contains details about a card tokenization push request.

    Attributes:
        card_type (str | Unset): Specifies the type of card.
        display_name (str | Unset): Name of the card as displayed in the digital wallet, typically showing the card
            brand and last four digits of the primary account number (PAN).
            `Visa 5678`, for example.
        extra_provision_payload (str | Unset): Encrypted card or cardholder details.
        last_digits (str | Unset): Last four digits of the primary account number of the physical or virtual card.
        network (str | Unset): Specifies the card network of the physical or virtual card.
        token_service_provider (str | Unset): Specifies the network that provides the digital wallet token service, as
            determined by the Samsung Wallet library.
    """

    card_type: str | Unset = UNSET
    display_name: str | Unset = UNSET
    extra_provision_payload: str | Unset = UNSET
    last_digits: str | Unset = UNSET
    network: str | Unset = UNSET
    token_service_provider: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        card_type = self.card_type

        display_name = self.display_name

        extra_provision_payload = self.extra_provision_payload

        last_digits = self.last_digits

        network = self.network

        token_service_provider = self.token_service_provider

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if card_type is not UNSET:
            field_dict["card_type"] = card_type
        if display_name is not UNSET:
            field_dict["display_name"] = display_name
        if extra_provision_payload is not UNSET:
            field_dict["extra_provision_payload"] = extra_provision_payload
        if last_digits is not UNSET:
            field_dict["last_digits"] = last_digits
        if network is not UNSET:
            field_dict["network"] = network
        if token_service_provider is not UNSET:
            field_dict["token_service_provider"] = token_service_provider

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        card_type = d.pop("card_type", UNSET)

        display_name = d.pop("display_name", UNSET)

        extra_provision_payload = d.pop("extra_provision_payload", UNSET)

        last_digits = d.pop("last_digits", UNSET)

        network = d.pop("network", UNSET)

        token_service_provider = d.pop("token_service_provider", UNSET)

        samsung_push_tokenize_request_data = cls(
            card_type=card_type,
            display_name=display_name,
            extra_provision_payload=extra_provision_payload,
            last_digits=last_digits,
            network=network,
            token_service_provider=token_service_provider,
        )

        samsung_push_tokenize_request_data.additional_properties = d
        return samsung_push_tokenize_request_data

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
