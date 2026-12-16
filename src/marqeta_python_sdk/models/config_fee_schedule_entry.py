from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.fee_method import FeeMethod
from ..types import UNSET, Unset

T = TypeVar("T", bound="ConfigFeeScheduleEntry")


@_attrs_define
class ConfigFeeScheduleEntry:
    """Contains information on a fee schedule.

    Attributes:
        method (FeeMethod): Method used to calculate the fee value.
        value (float): Amount of the fee.
        effective_date (datetime.datetime | Unset): Date and time when the fee goes into effect, in UTC.
    """

    method: FeeMethod
    value: float
    effective_date: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        method = self.method.value

        value = self.value

        effective_date: str | Unset = UNSET
        if not isinstance(self.effective_date, Unset):
            effective_date = self.effective_date.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "method": method,
                "value": value,
            }
        )
        if effective_date is not UNSET:
            field_dict["effective_date"] = effective_date

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        method = FeeMethod(d.pop("method"))

        value = d.pop("value")

        _effective_date = d.pop("effective_date", UNSET)
        effective_date: datetime.datetime | Unset
        if isinstance(_effective_date, Unset):
            effective_date = UNSET
        else:
            effective_date = datetime.datetime.fromisoformat(_effective_date)

        config_fee_schedule_entry = cls(
            method=method,
            value=value,
            effective_date=effective_date,
        )

        config_fee_schedule_entry.additional_properties = d
        return config_fee_schedule_entry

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
