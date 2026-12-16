from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.gpa import Gpa


T = TypeVar("T", bound="GpaOrderScope")


@_attrs_define
class GpaOrderScope:
    """Defines the balance threshold and reload amounts.

    Attributes:
        gpa (Gpa | Unset): Defines the type of order.
    """

    gpa: Gpa | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        gpa: dict[str, Any] | Unset = UNSET
        if not isinstance(self.gpa, Unset):
            gpa = self.gpa.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if gpa is not UNSET:
            field_dict["gpa"] = gpa

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.gpa import Gpa

        d = dict(src_dict)
        _gpa = d.pop("gpa", UNSET)
        gpa: Gpa | Unset
        if isinstance(_gpa, Unset):
            gpa = UNSET
        else:
            gpa = Gpa.from_dict(_gpa)

        gpa_order_scope = cls(
            gpa=gpa,
        )

        gpa_order_scope.additional_properties = d
        return gpa_order_scope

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
