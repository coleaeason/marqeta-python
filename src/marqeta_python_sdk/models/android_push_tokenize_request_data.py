from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.android_push_token_request_address import AndroidPushTokenRequestAddress


T = TypeVar("T", bound="AndroidPushTokenizeRequestData")


@_attrs_define
class AndroidPushTokenizeRequestData:
    """Contains details about a card tokenization push request.

    Attributes:
        display_name (str | Unset): Name of the card as displayed in the digital wallet, typically showing the card
            brand and last four digits of the primary account number (PAN).
            `Visa 5678`, for example.
        last_digits (str | Unset): Last four digits of the primary account number of the physical or virtual card.
        network (str | Unset): Specifies the card network of the physical or virtual card.
        opaque_payment_card (str | Unset): Encrypted data field created by the issuer and passed to Google Wallet during
            the push provisioning process.
        token_service_provider (str | Unset): Specifies the network that provides the digital wallet token service.
        user_address (AndroidPushTokenRequestAddress | Unset): Specifies the cardholder address.
    """

    display_name: str | Unset = UNSET
    last_digits: str | Unset = UNSET
    network: str | Unset = UNSET
    opaque_payment_card: str | Unset = UNSET
    token_service_provider: str | Unset = UNSET
    user_address: AndroidPushTokenRequestAddress | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        display_name = self.display_name

        last_digits = self.last_digits

        network = self.network

        opaque_payment_card = self.opaque_payment_card

        token_service_provider = self.token_service_provider

        user_address: dict[str, Any] | Unset = UNSET
        if not isinstance(self.user_address, Unset):
            user_address = self.user_address.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if display_name is not UNSET:
            field_dict["display_name"] = display_name
        if last_digits is not UNSET:
            field_dict["last_digits"] = last_digits
        if network is not UNSET:
            field_dict["network"] = network
        if opaque_payment_card is not UNSET:
            field_dict["opaque_payment_card"] = opaque_payment_card
        if token_service_provider is not UNSET:
            field_dict["token_service_provider"] = token_service_provider
        if user_address is not UNSET:
            field_dict["user_address"] = user_address

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.android_push_token_request_address import AndroidPushTokenRequestAddress

        d = dict(src_dict)
        display_name = d.pop("display_name", UNSET)

        last_digits = d.pop("last_digits", UNSET)

        network = d.pop("network", UNSET)

        opaque_payment_card = d.pop("opaque_payment_card", UNSET)

        token_service_provider = d.pop("token_service_provider", UNSET)

        _user_address = d.pop("user_address", UNSET)
        user_address: AndroidPushTokenRequestAddress | Unset
        if isinstance(_user_address, Unset):
            user_address = UNSET
        else:
            user_address = AndroidPushTokenRequestAddress.from_dict(_user_address)

        android_push_tokenize_request_data = cls(
            display_name=display_name,
            last_digits=last_digits,
            network=network,
            opaque_payment_card=opaque_payment_card,
            token_service_provider=token_service_provider,
            user_address=user_address,
        )

        android_push_tokenize_request_data.additional_properties = d
        return android_push_tokenize_request_data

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
