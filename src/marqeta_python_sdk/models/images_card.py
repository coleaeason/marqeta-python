from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ImagesCard")


@_attrs_define
class ImagesCard:
    """Specifies personalized images that appear on the card.

    Attributes:
        name (str | Unset): Specifies a PNG image to display on the card.
        thermal_color (str | Unset): Specifies the color of the image displayed on the card.
    """

    name: str | Unset = UNSET
    thermal_color: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        thermal_color = self.thermal_color

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if name is not UNSET:
            field_dict["name"] = name
        if thermal_color is not UNSET:
            field_dict["thermal_color"] = thermal_color

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name", UNSET)

        thermal_color = d.pop("thermal_color", UNSET)

        images_card = cls(
            name=name,
            thermal_color=thermal_color,
        )

        images_card.additional_properties = d
        return images_card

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
