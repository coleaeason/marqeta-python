from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.visa_click_to_pay_card import VisaClickToPayCard
    from ..models.visa_click_to_pay_user import VisaClickToPayUser


T = TypeVar("T", bound="VisaClickToPayEnrollRequest")


@_attrs_define
class VisaClickToPayEnrollRequest:
    """Request to enroll a new cardholder and card.

    Attributes:
        card (VisaClickToPayCard): Card information for Visa Click to Pay.
        user (VisaClickToPayUser): User's email address, mobile phone number without country code, first name, last
            name, locale, and country.
    """

    card: VisaClickToPayCard
    user: VisaClickToPayUser
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        card = self.card.to_dict()

        user = self.user.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "card": card,
                "user": user,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.visa_click_to_pay_card import VisaClickToPayCard
        from ..models.visa_click_to_pay_user import VisaClickToPayUser

        d = dict(src_dict)
        card = VisaClickToPayCard.from_dict(d.pop("card"))

        user = VisaClickToPayUser.from_dict(d.pop("user"))

        visa_click_to_pay_enroll_request = cls(
            card=card,
            user=user,
        )

        visa_click_to_pay_enroll_request.additional_properties = d
        return visa_click_to_pay_enroll_request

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
