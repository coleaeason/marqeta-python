from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.card_personalization_perso_type import CardPersonalizationPersoType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.carrier import Carrier
    from ..models.images import Images
    from ..models.text import Text


T = TypeVar("T", bound="CardPersonalization")


@_attrs_define
class CardPersonalization:
    """Specifies personalized attributes to be added to the card.

    Attributes:
        text (Text): Specifies personalized text that appears on the card.
        carrier (Carrier | Unset): Specifies attributes of the card carrier.
        images (Images | Unset): Specifies personalized images that appear on the card.
        perso_type (CardPersonalizationPersoType | Unset): Specifies the type of card personalization.
    """

    text: Text
    carrier: Carrier | Unset = UNSET
    images: Images | Unset = UNSET
    perso_type: CardPersonalizationPersoType | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        text = self.text.to_dict()

        carrier: dict[str, Any] | Unset = UNSET
        if not isinstance(self.carrier, Unset):
            carrier = self.carrier.to_dict()

        images: dict[str, Any] | Unset = UNSET
        if not isinstance(self.images, Unset):
            images = self.images.to_dict()

        perso_type: str | Unset = UNSET
        if not isinstance(self.perso_type, Unset):
            perso_type = self.perso_type.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "text": text,
            }
        )
        if carrier is not UNSET:
            field_dict["carrier"] = carrier
        if images is not UNSET:
            field_dict["images"] = images
        if perso_type is not UNSET:
            field_dict["perso_type"] = perso_type

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.carrier import Carrier
        from ..models.images import Images
        from ..models.text import Text

        d = dict(src_dict)
        text = Text.from_dict(d.pop("text"))

        _carrier = d.pop("carrier", UNSET)
        carrier: Carrier | Unset
        if isinstance(_carrier, Unset):
            carrier = UNSET
        else:
            carrier = Carrier.from_dict(_carrier)

        _images = d.pop("images", UNSET)
        images: Images | Unset
        if isinstance(_images, Unset):
            images = UNSET
        else:
            images = Images.from_dict(_images)

        _perso_type = d.pop("perso_type", UNSET)
        perso_type: CardPersonalizationPersoType | Unset
        if isinstance(_perso_type, Unset):
            perso_type = UNSET
        else:
            perso_type = CardPersonalizationPersoType(_perso_type)

        card_personalization = cls(
            text=text,
            carrier=carrier,
            images=images,
            perso_type=perso_type,
        )

        card_personalization.additional_properties = d
        return card_personalization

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
