from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="AchVerificationModel")


@_attrs_define
class AchVerificationModel:
    """
    Attributes:
        active (bool | Unset):  Default: False.
        verify_amount1 (float | Unset):
        verify_amount2 (float | Unset):
    """

    active: bool | Unset = False
    verify_amount1: float | Unset = UNSET
    verify_amount2: float | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        active = self.active

        verify_amount1 = self.verify_amount1

        verify_amount2 = self.verify_amount2

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if active is not UNSET:
            field_dict["active"] = active
        if verify_amount1 is not UNSET:
            field_dict["verify_amount1"] = verify_amount1
        if verify_amount2 is not UNSET:
            field_dict["verify_amount2"] = verify_amount2

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        active = d.pop("active", UNSET)

        verify_amount1 = d.pop("verify_amount1", UNSET)

        verify_amount2 = d.pop("verify_amount2", UNSET)

        ach_verification_model = cls(
            active=active,
            verify_amount1=verify_amount1,
            verify_amount2=verify_amount2,
        )

        ach_verification_model.additional_properties = d
        return ach_verification_model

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
