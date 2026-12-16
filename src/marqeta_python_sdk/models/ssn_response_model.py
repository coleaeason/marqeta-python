from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="SsnResponseModel")


@_attrs_define
class SsnResponseModel:
    """Contains tax identification information.

    Attributes:
        nin (str | Unset): National Identification Number (NIN).
        sin (str | Unset): Social Insurance Number (SIN).
        ssn (str | Unset): United States Social Security Number (SSN) or Individual Taxpayer Identification Number
            (ITIN).
        tin (str | Unset): Taxpayer Identification Number (TIN).
    """

    nin: str | Unset = UNSET
    sin: str | Unset = UNSET
    ssn: str | Unset = UNSET
    tin: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        nin = self.nin

        sin = self.sin

        ssn = self.ssn

        tin = self.tin

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if nin is not UNSET:
            field_dict["nin"] = nin
        if sin is not UNSET:
            field_dict["sin"] = sin
        if ssn is not UNSET:
            field_dict["ssn"] = ssn
        if tin is not UNSET:
            field_dict["tin"] = tin

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        nin = d.pop("nin", UNSET)

        sin = d.pop("sin", UNSET)

        ssn = d.pop("ssn", UNSET)

        tin = d.pop("tin", UNSET)

        ssn_response_model = cls(
            nin=nin,
            sin=sin,
            ssn=ssn,
            tin=tin,
        )

        ssn_response_model.additional_properties = d
        return ssn_response_model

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
