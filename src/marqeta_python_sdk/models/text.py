from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.text_value import TextValue


T = TypeVar("T", bound="Text")


@_attrs_define
class Text:
    """Specifies personalized text that appears on the card.

    Attributes:
        name_line_1 (TextValue):
        name_line_2 (TextValue | Unset):
        name_line_3 (TextValue | Unset):
    """

    name_line_1: TextValue
    name_line_2: TextValue | Unset = UNSET
    name_line_3: TextValue | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name_line_1 = self.name_line_1.to_dict()

        name_line_2: dict[str, Any] | Unset = UNSET
        if not isinstance(self.name_line_2, Unset):
            name_line_2 = self.name_line_2.to_dict()

        name_line_3: dict[str, Any] | Unset = UNSET
        if not isinstance(self.name_line_3, Unset):
            name_line_3 = self.name_line_3.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "name_line_1": name_line_1,
            }
        )
        if name_line_2 is not UNSET:
            field_dict["name_line_2"] = name_line_2
        if name_line_3 is not UNSET:
            field_dict["name_line_3"] = name_line_3

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.text_value import TextValue

        d = dict(src_dict)
        name_line_1 = TextValue.from_dict(d.pop("name_line_1"))

        _name_line_2 = d.pop("name_line_2", UNSET)
        name_line_2: TextValue | Unset
        if isinstance(_name_line_2, Unset):
            name_line_2 = UNSET
        else:
            name_line_2 = TextValue.from_dict(_name_line_2)

        _name_line_3 = d.pop("name_line_3", UNSET)
        name_line_3: TextValue | Unset
        if isinstance(_name_line_3, Unset):
            name_line_3 = UNSET
        else:
            name_line_3 = TextValue.from_dict(_name_line_3)

        text = cls(
            name_line_1=name_line_1,
            name_line_2=name_line_2,
            name_line_3=name_line_3,
        )

        text.additional_properties = d
        return text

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
