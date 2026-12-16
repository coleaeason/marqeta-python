from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="AvsControlOptions")


@_attrs_define
class AvsControlOptions:
    """
    Attributes:
        decline_on_address_number_mismatch (bool | Unset):  Default: False.
        decline_on_postal_code_mismatch (bool | Unset):  Default: True.
        validate (bool | Unset):  Default: True.
    """

    decline_on_address_number_mismatch: bool | Unset = False
    decline_on_postal_code_mismatch: bool | Unset = True
    validate: bool | Unset = True
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        decline_on_address_number_mismatch = self.decline_on_address_number_mismatch

        decline_on_postal_code_mismatch = self.decline_on_postal_code_mismatch

        validate = self.validate

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if decline_on_address_number_mismatch is not UNSET:
            field_dict["decline_on_address_number_mismatch"] = decline_on_address_number_mismatch
        if decline_on_postal_code_mismatch is not UNSET:
            field_dict["decline_on_postal_code_mismatch"] = decline_on_postal_code_mismatch
        if validate is not UNSET:
            field_dict["validate"] = validate

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        decline_on_address_number_mismatch = d.pop("decline_on_address_number_mismatch", UNSET)

        decline_on_postal_code_mismatch = d.pop("decline_on_postal_code_mismatch", UNSET)

        validate = d.pop("validate", UNSET)

        avs_control_options = cls(
            decline_on_address_number_mismatch=decline_on_address_number_mismatch,
            decline_on_postal_code_mismatch=decline_on_postal_code_mismatch,
            validate=validate,
        )

        avs_control_options.additional_properties = d
        return avs_control_options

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
