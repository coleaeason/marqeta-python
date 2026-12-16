from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.card_product_expiration_offset_unit import CardProductExpirationOffsetUnit
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.min_offset import MinOffset


T = TypeVar("T", bound="CardProductExpirationOffset")


@_attrs_define
class CardProductExpirationOffset:
    """
    Attributes:
        min_offset (MinOffset | Unset):
        unit (CardProductExpirationOffsetUnit | Unset): specify if a value is provided; default is YEARS
        value (int | Unset): specify if unit is provided; default is 4
    """

    min_offset: MinOffset | Unset = UNSET
    unit: CardProductExpirationOffsetUnit | Unset = UNSET
    value: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        min_offset: dict[str, Any] | Unset = UNSET
        if not isinstance(self.min_offset, Unset):
            min_offset = self.min_offset.to_dict()

        unit: str | Unset = UNSET
        if not isinstance(self.unit, Unset):
            unit = self.unit.value

        value = self.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if min_offset is not UNSET:
            field_dict["min_offset"] = min_offset
        if unit is not UNSET:
            field_dict["unit"] = unit
        if value is not UNSET:
            field_dict["value"] = value

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.min_offset import MinOffset

        d = dict(src_dict)
        _min_offset = d.pop("min_offset", UNSET)
        min_offset: MinOffset | Unset
        if isinstance(_min_offset, Unset):
            min_offset = UNSET
        else:
            min_offset = MinOffset.from_dict(_min_offset)

        _unit = d.pop("unit", UNSET)
        unit: CardProductExpirationOffsetUnit | Unset
        if isinstance(_unit, Unset):
            unit = UNSET
        else:
            unit = CardProductExpirationOffsetUnit(_unit)

        value = d.pop("value", UNSET)

        card_product_expiration_offset = cls(
            min_offset=min_offset,
            unit=unit,
            value=value,
        )

        card_product_expiration_offset.additional_properties = d
        return card_product_expiration_offset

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
