from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ImagesCarrier")


@_attrs_define
class ImagesCarrier:
    """Specifies personalized images that appear on the card carrier.

    Attributes:
        message_1 (str | Unset): Specifies a custom message that appears on the card carrier.
        name (str | Unset): Specifies a PNG image to display on the card carrier.
    """

    message_1: str | Unset = UNSET
    name: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        message_1 = self.message_1

        name = self.name

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if message_1 is not UNSET:
            field_dict["message_1"] = message_1
        if name is not UNSET:
            field_dict["name"] = name

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        message_1 = d.pop("message_1", UNSET)

        name = d.pop("name", UNSET)

        images_carrier = cls(
            message_1=message_1,
            name=name,
        )

        images_carrier.additional_properties = d
        return images_carrier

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
