from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.images_card import ImagesCard
    from ..models.images_carrier import ImagesCarrier
    from ..models.images_carrier_return_window import ImagesCarrierReturnWindow
    from ..models.images_signature import ImagesSignature


T = TypeVar("T", bound="Images")


@_attrs_define
class Images:
    """Specifies personalized images that appear on the card.

    Attributes:
        card (ImagesCard | Unset): Specifies personalized images that appear on the card.
        carrier (ImagesCarrier | Unset): Specifies personalized images that appear on the card carrier.
        carrier_return_window (ImagesCarrierReturnWindow | Unset): Specifies a custom image to display in the return
            address window of the card carrier envelope.
        signature (ImagesSignature | Unset): Specifies an image of the cardholder's signature.
    """

    card: ImagesCard | Unset = UNSET
    carrier: ImagesCarrier | Unset = UNSET
    carrier_return_window: ImagesCarrierReturnWindow | Unset = UNSET
    signature: ImagesSignature | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        card: dict[str, Any] | Unset = UNSET
        if not isinstance(self.card, Unset):
            card = self.card.to_dict()

        carrier: dict[str, Any] | Unset = UNSET
        if not isinstance(self.carrier, Unset):
            carrier = self.carrier.to_dict()

        carrier_return_window: dict[str, Any] | Unset = UNSET
        if not isinstance(self.carrier_return_window, Unset):
            carrier_return_window = self.carrier_return_window.to_dict()

        signature: dict[str, Any] | Unset = UNSET
        if not isinstance(self.signature, Unset):
            signature = self.signature.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if card is not UNSET:
            field_dict["card"] = card
        if carrier is not UNSET:
            field_dict["carrier"] = carrier
        if carrier_return_window is not UNSET:
            field_dict["carrier_return_window"] = carrier_return_window
        if signature is not UNSET:
            field_dict["signature"] = signature

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.images_card import ImagesCard
        from ..models.images_carrier import ImagesCarrier
        from ..models.images_carrier_return_window import ImagesCarrierReturnWindow
        from ..models.images_signature import ImagesSignature

        d = dict(src_dict)
        _card = d.pop("card", UNSET)
        card: ImagesCard | Unset
        if isinstance(_card, Unset):
            card = UNSET
        else:
            card = ImagesCard.from_dict(_card)

        _carrier = d.pop("carrier", UNSET)
        carrier: ImagesCarrier | Unset
        if isinstance(_carrier, Unset):
            carrier = UNSET
        else:
            carrier = ImagesCarrier.from_dict(_carrier)

        _carrier_return_window = d.pop("carrier_return_window", UNSET)
        carrier_return_window: ImagesCarrierReturnWindow | Unset
        if isinstance(_carrier_return_window, Unset):
            carrier_return_window = UNSET
        else:
            carrier_return_window = ImagesCarrierReturnWindow.from_dict(_carrier_return_window)

        _signature = d.pop("signature", UNSET)
        signature: ImagesSignature | Unset
        if isinstance(_signature, Unset):
            signature = UNSET
        else:
            signature = ImagesSignature.from_dict(_signature)

        images = cls(
            card=card,
            carrier=carrier,
            carrier_return_window=carrier_return_window,
            signature=signature,
        )

        images.additional_properties = d
        return images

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
