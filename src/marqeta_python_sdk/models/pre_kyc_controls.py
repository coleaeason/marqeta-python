from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="PreKycControls")


@_attrs_define
class PreKycControls:
    """
    Attributes:
        balance_max (float | Unset): Minimum is 0
        cash_access_enabled (bool | Unset):  Default: False.
        enable_non_program_loads (bool | Unset):  Default: False.
        international_enabled (bool | Unset):  Default: False.
        is_reloadable_pre_kyc (bool | Unset):  Default: False.
    """

    balance_max: float | Unset = UNSET
    cash_access_enabled: bool | Unset = False
    enable_non_program_loads: bool | Unset = False
    international_enabled: bool | Unset = False
    is_reloadable_pre_kyc: bool | Unset = False
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        balance_max = self.balance_max

        cash_access_enabled = self.cash_access_enabled

        enable_non_program_loads = self.enable_non_program_loads

        international_enabled = self.international_enabled

        is_reloadable_pre_kyc = self.is_reloadable_pre_kyc

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if balance_max is not UNSET:
            field_dict["balance_max"] = balance_max
        if cash_access_enabled is not UNSET:
            field_dict["cash_access_enabled"] = cash_access_enabled
        if enable_non_program_loads is not UNSET:
            field_dict["enable_non_program_loads"] = enable_non_program_loads
        if international_enabled is not UNSET:
            field_dict["international_enabled"] = international_enabled
        if is_reloadable_pre_kyc is not UNSET:
            field_dict["is_reloadable_pre_kyc"] = is_reloadable_pre_kyc

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        balance_max = d.pop("balance_max", UNSET)

        cash_access_enabled = d.pop("cash_access_enabled", UNSET)

        enable_non_program_loads = d.pop("enable_non_program_loads", UNSET)

        international_enabled = d.pop("international_enabled", UNSET)

        is_reloadable_pre_kyc = d.pop("is_reloadable_pre_kyc", UNSET)

        pre_kyc_controls = cls(
            balance_max=balance_max,
            cash_access_enabled=cash_access_enabled,
            enable_non_program_loads=enable_non_program_loads,
            international_enabled=international_enabled,
            is_reloadable_pre_kyc=is_reloadable_pre_kyc,
        )

        pre_kyc_controls.additional_properties = d
        return pre_kyc_controls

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
