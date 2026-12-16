from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.max_apr_schedules_response_reason import MaxAPRSchedulesResponseReason
from ..types import UNSET, Unset

T = TypeVar("T", bound="MaxAPRSchedulesResponse")


@_attrs_define
class MaxAPRSchedulesResponse:
    """
    Attributes:
        reason (MaxAPRSchedulesResponseReason): Reason for the override APR.
        start_date (datetime.datetime): Date and time when the override APR goes into effect, in UTC.
        value (float): The APR percentage value.
            This is the value of the fixed rate during the override period.
            The APR value must adhere to the constraints of the main schedule, such as maximum allowable values.
        end_date (datetime.datetime | Unset): Date and time when the override APR ends, in UTC.
    """

    reason: MaxAPRSchedulesResponseReason
    start_date: datetime.datetime
    value: float
    end_date: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        reason = self.reason.value

        start_date = self.start_date.isoformat()

        value = self.value

        end_date: str | Unset = UNSET
        if not isinstance(self.end_date, Unset):
            end_date = self.end_date.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "reason": reason,
                "start_date": start_date,
                "value": value,
            }
        )
        if end_date is not UNSET:
            field_dict["end_date"] = end_date

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        reason = MaxAPRSchedulesResponseReason(d.pop("reason"))

        start_date = datetime.datetime.fromisoformat(d.pop("start_date"))

        value = d.pop("value")

        _end_date = d.pop("end_date", UNSET)
        end_date: datetime.datetime | Unset
        if isinstance(_end_date, Unset):
            end_date = UNSET
        else:
            end_date = datetime.datetime.fromisoformat(_end_date)

        max_apr_schedules_response = cls(
            reason=reason,
            start_date=start_date,
            value=value,
            end_date=end_date,
        )

        max_apr_schedules_response.additional_properties = d
        return max_apr_schedules_response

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
