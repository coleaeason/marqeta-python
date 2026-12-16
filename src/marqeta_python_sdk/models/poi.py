from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.other_poi import OtherPoi


T = TypeVar("T", bound="Poi")


@_attrs_define
class Poi:
    """
    Attributes:
        atm (bool | Unset): Default = false Default: False.
        ecommerce (bool | Unset):  Default: True.
        other (OtherPoi | Unset):
    """

    atm: bool | Unset = False
    ecommerce: bool | Unset = True
    other: OtherPoi | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        atm = self.atm

        ecommerce = self.ecommerce

        other: dict[str, Any] | Unset = UNSET
        if not isinstance(self.other, Unset):
            other = self.other.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if atm is not UNSET:
            field_dict["atm"] = atm
        if ecommerce is not UNSET:
            field_dict["ecommerce"] = ecommerce
        if other is not UNSET:
            field_dict["other"] = other

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.other_poi import OtherPoi

        d = dict(src_dict)
        atm = d.pop("atm", UNSET)

        ecommerce = d.pop("ecommerce", UNSET)

        _other = d.pop("other", UNSET)
        other: OtherPoi | Unset
        if isinstance(_other, Unset):
            other = UNSET
        else:
            other = OtherPoi.from_dict(_other)

        poi = cls(
            atm=atm,
            ecommerce=ecommerce,
            other=other,
        )

        poi.additional_properties = d
        return poi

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
