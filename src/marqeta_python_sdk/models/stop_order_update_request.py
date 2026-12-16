from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.stop_order_update_request_duration_unit import StopOrderUpdateRequestDurationUnit
from ..models.stop_order_update_request_status import StopOrderUpdateRequestStatus
from ..models.stop_order_update_request_update_reason import StopOrderUpdateRequestUpdateReason
from ..types import UNSET, Unset

T = TypeVar("T", bound="StopOrderUpdateRequest")


@_attrs_define
class StopOrderUpdateRequest:
    """
    Attributes:
        update_reason (StopOrderUpdateRequestUpdateReason): Reason for updating stop order(DURATION_CHANGED,
            ISSUED_IN_ERROR, CARDHOLDER_REQUEST, MERCHANT_RESOLVED)
        duration (int | Unset): Duration value (default: 13, max: 60 for months, 5 for years)
        duration_unit (StopOrderUpdateRequestDurationUnit | Unset): Duration unit (MONTH or YEAR, default: MONTH)
        reason_description (str | Unset): Optional description for the reason
        status (StopOrderUpdateRequestStatus | Unset): Stop order status(ACTIVE,CANCELLED,EXPIRED)
    """

    update_reason: StopOrderUpdateRequestUpdateReason
    duration: int | Unset = UNSET
    duration_unit: StopOrderUpdateRequestDurationUnit | Unset = UNSET
    reason_description: str | Unset = UNSET
    status: StopOrderUpdateRequestStatus | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        update_reason = self.update_reason.value

        duration = self.duration

        duration_unit: str | Unset = UNSET
        if not isinstance(self.duration_unit, Unset):
            duration_unit = self.duration_unit.value

        reason_description = self.reason_description

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "update_reason": update_reason,
            }
        )
        if duration is not UNSET:
            field_dict["duration"] = duration
        if duration_unit is not UNSET:
            field_dict["duration_unit"] = duration_unit
        if reason_description is not UNSET:
            field_dict["reason_description"] = reason_description
        if status is not UNSET:
            field_dict["status"] = status

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        update_reason = StopOrderUpdateRequestUpdateReason(d.pop("update_reason"))

        duration = d.pop("duration", UNSET)

        _duration_unit = d.pop("duration_unit", UNSET)
        duration_unit: StopOrderUpdateRequestDurationUnit | Unset
        if isinstance(_duration_unit, Unset):
            duration_unit = UNSET
        else:
            duration_unit = StopOrderUpdateRequestDurationUnit(_duration_unit)

        reason_description = d.pop("reason_description", UNSET)

        _status = d.pop("status", UNSET)
        status: StopOrderUpdateRequestStatus | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = StopOrderUpdateRequestStatus(_status)

        stop_order_update_request = cls(
            update_reason=update_reason,
            duration=duration,
            duration_unit=duration_unit,
            reason_description=reason_description,
            status=status,
        )

        stop_order_update_request.additional_properties = d
        return stop_order_update_request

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
