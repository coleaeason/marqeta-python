from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.visa_click_to_pay_billing_address import VisaClickToPayBillingAddress


T = TypeVar("T", bound="VisaClickToPayCard")


@_attrs_define
class VisaClickToPayCard:
    """Card information for Visa Click to Pay.

    Attributes:
        billing_address (VisaClickToPayBillingAddress): Billing address for Visa Click to Pay.
        card_token (str): Unique identifier of the card.
        name_on_card (str): Name of the cardholder that appears on the card.
    """

    billing_address: VisaClickToPayBillingAddress
    card_token: str
    name_on_card: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        billing_address = self.billing_address.to_dict()

        card_token = self.card_token

        name_on_card = self.name_on_card

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "billingAddress": billing_address,
                "cardToken": card_token,
                "nameOnCard": name_on_card,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.visa_click_to_pay_billing_address import VisaClickToPayBillingAddress

        d = dict(src_dict)
        billing_address = VisaClickToPayBillingAddress.from_dict(d.pop("billingAddress"))

        card_token = d.pop("cardToken")

        name_on_card = d.pop("nameOnCard")

        visa_click_to_pay_card = cls(
            billing_address=billing_address,
            card_token=card_token,
            name_on_card=name_on_card,
        )

        visa_click_to_pay_card.additional_properties = d
        return visa_click_to_pay_card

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
