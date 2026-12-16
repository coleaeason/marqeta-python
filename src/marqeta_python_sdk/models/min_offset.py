from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.min_offset_unit import MinOffsetUnit
from ..types import UNSET, Unset

T = TypeVar("T", bound="MinOffset")


@_attrs_define
class MinOffset:
    """
    Attributes:
        unit (MinOffsetUnit | Unset): specify if a value is provided; default is expiration_offset.unit
        value (int | Unset): specify if unit is provided; default is expiration_offset.value
    """

    unit: MinOffsetUnit | Unset = UNSET
    value: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        unit: str | Unset = UNSET
        if not isinstance(self.unit, Unset):
            unit = self.unit.value

        value = self.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if unit is not UNSET:
            field_dict["unit"] = unit
        if value is not UNSET:
            field_dict["value"] = value

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _unit = d.pop("unit", UNSET)
        unit: MinOffsetUnit | Unset
        if isinstance(_unit, Unset):
            unit = UNSET
        else:
            unit = MinOffsetUnit(_unit)

        value = d.pop("value", UNSET)

        min_offset = cls(
            unit=unit,
            value=value,
        )

        min_offset.additional_properties = d
        return min_offset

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
