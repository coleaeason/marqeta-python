from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.card_fulfillment_response_card_fulfillment_reason import CardFulfillmentResponseCardFulfillmentReason
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.card_personalization import CardPersonalization
    from ..models.shipping_information_response import ShippingInformationResponse


T = TypeVar("T", bound="CardFulfillmentResponse")


@_attrs_define
class CardFulfillmentResponse:
    """Determines physical characteristics of a card and shipment information.

    Attributes:
        card_personalization (CardPersonalization): Specifies personalized attributes to be added to the card.
        card_fulfillment_reason (CardFulfillmentResponseCardFulfillmentReason | Unset): Descriptive reason for the card
            fulfillment.
        shipping (ShippingInformationResponse | Unset): Specifies shipping details for the order.

            This object is returned if it exists in the resource.
    """

    card_personalization: CardPersonalization
    card_fulfillment_reason: CardFulfillmentResponseCardFulfillmentReason | Unset = UNSET
    shipping: ShippingInformationResponse | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        card_personalization = self.card_personalization.to_dict()

        card_fulfillment_reason: str | Unset = UNSET
        if not isinstance(self.card_fulfillment_reason, Unset):
            card_fulfillment_reason = self.card_fulfillment_reason.value

        shipping: dict[str, Any] | Unset = UNSET
        if not isinstance(self.shipping, Unset):
            shipping = self.shipping.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "card_personalization": card_personalization,
            }
        )
        if card_fulfillment_reason is not UNSET:
            field_dict["card_fulfillment_reason"] = card_fulfillment_reason
        if shipping is not UNSET:
            field_dict["shipping"] = shipping

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.card_personalization import CardPersonalization
        from ..models.shipping_information_response import ShippingInformationResponse

        d = dict(src_dict)
        card_personalization = CardPersonalization.from_dict(d.pop("card_personalization"))

        _card_fulfillment_reason = d.pop("card_fulfillment_reason", UNSET)
        card_fulfillment_reason: CardFulfillmentResponseCardFulfillmentReason | Unset
        if isinstance(_card_fulfillment_reason, Unset):
            card_fulfillment_reason = UNSET
        else:
            card_fulfillment_reason = CardFulfillmentResponseCardFulfillmentReason(_card_fulfillment_reason)

        _shipping = d.pop("shipping", UNSET)
        shipping: ShippingInformationResponse | Unset
        if isinstance(_shipping, Unset):
            shipping = UNSET
        else:
            shipping = ShippingInformationResponse.from_dict(_shipping)

        card_fulfillment_response = cls(
            card_personalization=card_personalization,
            card_fulfillment_reason=card_fulfillment_reason,
            shipping=shipping,
        )

        card_fulfillment_response.additional_properties = d
        return card_fulfillment_response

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
