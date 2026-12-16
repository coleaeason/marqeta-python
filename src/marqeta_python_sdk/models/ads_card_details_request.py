from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.ads_card_details_request_preferred_for_item import AdsCardDetailsRequestPreferredForItem
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.ads_billing_address import AdsBillingAddress


T = TypeVar("T", bound="AdsCardDetailsRequest")


@_attrs_define
class AdsCardDetailsRequest:
    """Request object for creating or updating a Visa ADS card.

    Attributes:
        billing_address (AdsBillingAddress): Billing address for the payment credential.
        card_token (str): Unique identifier of the card token.
        card_type (str): Type of card for the payment credential.
        issuer_name (str): Card issuer's name for the payment credential.
        name_on_card (str): Name on the card for the payment credential.
        currency_code (str | Unset): Three-digit ISO 4217 currency code for the payment credential.
        preferred_for (list[AdsCardDetailsRequestPreferredForItem] | Unset): Indicates if a payment credential is a
            preferred Receiving, Sending, or Paying account.
    """

    billing_address: AdsBillingAddress
    card_token: str
    card_type: str
    issuer_name: str
    name_on_card: str
    currency_code: str | Unset = UNSET
    preferred_for: list[AdsCardDetailsRequestPreferredForItem] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        billing_address = self.billing_address.to_dict()

        card_token = self.card_token

        card_type = self.card_type

        issuer_name = self.issuer_name

        name_on_card = self.name_on_card

        currency_code = self.currency_code

        preferred_for: list[str] | Unset = UNSET
        if not isinstance(self.preferred_for, Unset):
            preferred_for = []
            for preferred_for_item_data in self.preferred_for:
                preferred_for_item = preferred_for_item_data.value
                preferred_for.append(preferred_for_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "billingAddress": billing_address,
                "cardToken": card_token,
                "cardType": card_type,
                "issuerName": issuer_name,
                "nameOnCard": name_on_card,
            }
        )
        if currency_code is not UNSET:
            field_dict["currencyCode"] = currency_code
        if preferred_for is not UNSET:
            field_dict["preferredFor"] = preferred_for

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.ads_billing_address import AdsBillingAddress

        d = dict(src_dict)
        billing_address = AdsBillingAddress.from_dict(d.pop("billingAddress"))

        card_token = d.pop("cardToken")

        card_type = d.pop("cardType")

        issuer_name = d.pop("issuerName")

        name_on_card = d.pop("nameOnCard")

        currency_code = d.pop("currencyCode", UNSET)

        _preferred_for = d.pop("preferredFor", UNSET)
        preferred_for: list[AdsCardDetailsRequestPreferredForItem] | Unset = UNSET
        if _preferred_for is not UNSET:
            preferred_for = []
            for preferred_for_item_data in _preferred_for:
                preferred_for_item = AdsCardDetailsRequestPreferredForItem(preferred_for_item_data)

                preferred_for.append(preferred_for_item)

        ads_card_details_request = cls(
            billing_address=billing_address,
            card_token=card_token,
            card_type=card_type,
            issuer_name=issuer_name,
            name_on_card=name_on_card,
            currency_code=currency_code,
            preferred_for=preferred_for,
        )

        ads_card_details_request.additional_properties = d
        return ads_card_details_request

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
