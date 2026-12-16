from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="RealTimeStandinCriteria")


@_attrs_define
class RealTimeStandinCriteria:
    """
    Attributes:
        enabled (bool | Unset):  Default: False.
        include_application_errors (bool | Unset):  Default: False.
        include_connection_errors (bool | Unset):  Default: False.
        include_response_timeouts (bool | Unset):  Default: False.
    """

    enabled: bool | Unset = False
    include_application_errors: bool | Unset = False
    include_connection_errors: bool | Unset = False
    include_response_timeouts: bool | Unset = False
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        enabled = self.enabled

        include_application_errors = self.include_application_errors

        include_connection_errors = self.include_connection_errors

        include_response_timeouts = self.include_response_timeouts

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if enabled is not UNSET:
            field_dict["enabled"] = enabled
        if include_application_errors is not UNSET:
            field_dict["include_application_errors"] = include_application_errors
        if include_connection_errors is not UNSET:
            field_dict["include_connection_errors"] = include_connection_errors
        if include_response_timeouts is not UNSET:
            field_dict["include_response_timeouts"] = include_response_timeouts

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        enabled = d.pop("enabled", UNSET)

        include_application_errors = d.pop("include_application_errors", UNSET)

        include_connection_errors = d.pop("include_connection_errors", UNSET)

        include_response_timeouts = d.pop("include_response_timeouts", UNSET)

        real_time_standin_criteria = cls(
            enabled=enabled,
            include_application_errors=include_application_errors,
            include_connection_errors=include_connection_errors,
            include_response_timeouts=include_response_timeouts,
        )

        real_time_standin_criteria.additional_properties = d
        return real_time_standin_criteria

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
