from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="GetAliasIdByValueBody")


@_attrs_define
class GetAliasIdByValueBody:
    """
    Attributes:
        alias_value (str | Unset): Visa Alias value, which can be an email, a phone number, ID of an alias directory, or
            a payname.

            If a phone number is used for the Visa Alias, it must follow ITU-T E.164 (2010) number structure.
            *NOTE:* In the E.164 format, the "+" sign is not included.
    """

    alias_value: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        alias_value = self.alias_value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if alias_value is not UNSET:
            field_dict["aliasValue"] = alias_value

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        alias_value = d.pop("aliasValue", UNSET)

        get_alias_id_by_value_body = cls(
            alias_value=alias_value,
        )

        get_alias_id_by_value_body.additional_properties = d
        return get_alias_id_by_value_body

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
