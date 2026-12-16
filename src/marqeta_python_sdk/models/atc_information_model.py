from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ATCInformationModel")


@_attrs_define
class ATCInformationModel:
    """
    Attributes:
        atc_discrepancy_indicator (str | Unset):
        atc_discrepancy_value (float | Unset):
        atc_value (float | Unset):
    """

    atc_discrepancy_indicator: str | Unset = UNSET
    atc_discrepancy_value: float | Unset = UNSET
    atc_value: float | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        atc_discrepancy_indicator = self.atc_discrepancy_indicator

        atc_discrepancy_value = self.atc_discrepancy_value

        atc_value = self.atc_value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if atc_discrepancy_indicator is not UNSET:
            field_dict["atc_discrepancy_indicator"] = atc_discrepancy_indicator
        if atc_discrepancy_value is not UNSET:
            field_dict["atc_discrepancy_value"] = atc_discrepancy_value
        if atc_value is not UNSET:
            field_dict["atc_value"] = atc_value

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        atc_discrepancy_indicator = d.pop("atc_discrepancy_indicator", UNSET)

        atc_discrepancy_value = d.pop("atc_discrepancy_value", UNSET)

        atc_value = d.pop("atc_value", UNSET)

        atc_information_model = cls(
            atc_discrepancy_indicator=atc_discrepancy_indicator,
            atc_discrepancy_value=atc_discrepancy_value,
            atc_value=atc_value,
        )

        atc_information_model.additional_properties = d
        return atc_information_model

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
