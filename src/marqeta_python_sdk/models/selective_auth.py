from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.selective_auth_dmd_location_sensitivity import SelectiveAuthDmdLocationSensitivity
from ..models.selective_auth_sa_mode import SelectiveAuthSaMode
from ..types import UNSET, Unset

T = TypeVar("T", bound="SelectiveAuth")


@_attrs_define
class SelectiveAuth:
    """
    Attributes:
        dmd_location_sensitivity (SelectiveAuthDmdLocationSensitivity | Unset):  Default:
            SelectiveAuthDmdLocationSensitivity.VALUE_0.
        enable_regex_search_chain (bool | Unset):  Default: False.
        sa_mode (SelectiveAuthSaMode | Unset):  Default: SelectiveAuthSaMode.VALUE_1.
    """

    dmd_location_sensitivity: SelectiveAuthDmdLocationSensitivity | Unset = SelectiveAuthDmdLocationSensitivity.VALUE_0
    enable_regex_search_chain: bool | Unset = False
    sa_mode: SelectiveAuthSaMode | Unset = SelectiveAuthSaMode.VALUE_1
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        dmd_location_sensitivity: int | Unset = UNSET
        if not isinstance(self.dmd_location_sensitivity, Unset):
            dmd_location_sensitivity = self.dmd_location_sensitivity.value

        enable_regex_search_chain = self.enable_regex_search_chain

        sa_mode: int | Unset = UNSET
        if not isinstance(self.sa_mode, Unset):
            sa_mode = self.sa_mode.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if dmd_location_sensitivity is not UNSET:
            field_dict["dmd_location_sensitivity"] = dmd_location_sensitivity
        if enable_regex_search_chain is not UNSET:
            field_dict["enable_regex_search_chain"] = enable_regex_search_chain
        if sa_mode is not UNSET:
            field_dict["sa_mode"] = sa_mode

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _dmd_location_sensitivity = d.pop("dmd_location_sensitivity", UNSET)
        dmd_location_sensitivity: SelectiveAuthDmdLocationSensitivity | Unset
        if isinstance(_dmd_location_sensitivity, Unset):
            dmd_location_sensitivity = UNSET
        else:
            dmd_location_sensitivity = SelectiveAuthDmdLocationSensitivity(_dmd_location_sensitivity)

        enable_regex_search_chain = d.pop("enable_regex_search_chain", UNSET)

        _sa_mode = d.pop("sa_mode", UNSET)
        sa_mode: SelectiveAuthSaMode | Unset
        if isinstance(_sa_mode, Unset):
            sa_mode = UNSET
        else:
            sa_mode = SelectiveAuthSaMode(_sa_mode)

        selective_auth = cls(
            dmd_location_sensitivity=dmd_location_sensitivity,
            enable_regex_search_chain=enable_regex_search_chain,
            sa_mode=sa_mode,
        )

        selective_auth.additional_properties = d
        return selective_auth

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
