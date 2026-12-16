from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.stop_order_request_duration_unit import StopOrderRequestDurationUnit
from ..models.stop_order_request_stop_reason import StopOrderRequestStopReason
from ..types import UNSET, Unset

T = TypeVar("T", bound="StopOrderRequest")


@_attrs_define
class StopOrderRequest:
    """
    Attributes:
        stop_reason (StopOrderRequestStopReason): Reason for stop order (CANCELLED_SUBSCRIPTION, TRIAL_ENDED,
            UNRECOGNIZED_CHARGE, BILLING_ISSUE, MERCHANT_UNRESPONSIVE, PRICE_CHANGE, SUSPECTED_FRAUD, CARD_LOST_OR_REPLACED,
            OTHER)
        transaction_token (str): Transaction token from tranlog
        duration (int | Unset): Duration value (default: 13, max: 60 for months, 5 for years)
        duration_unit (StopOrderRequestDurationUnit | Unset): Duration unit (MONTH or YEAR, default: MONTH)
        reason_description (str | Unset): Optional description for the reason
    """

    stop_reason: StopOrderRequestStopReason
    transaction_token: str
    duration: int | Unset = UNSET
    duration_unit: StopOrderRequestDurationUnit | Unset = UNSET
    reason_description: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        stop_reason = self.stop_reason.value

        transaction_token = self.transaction_token

        duration = self.duration

        duration_unit: str | Unset = UNSET
        if not isinstance(self.duration_unit, Unset):
            duration_unit = self.duration_unit.value

        reason_description = self.reason_description

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "stop_reason": stop_reason,
                "transaction_token": transaction_token,
            }
        )
        if duration is not UNSET:
            field_dict["duration"] = duration
        if duration_unit is not UNSET:
            field_dict["duration_unit"] = duration_unit
        if reason_description is not UNSET:
            field_dict["reason_description"] = reason_description

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        stop_reason = StopOrderRequestStopReason(d.pop("stop_reason"))

        transaction_token = d.pop("transaction_token")

        duration = d.pop("duration", UNSET)

        _duration_unit = d.pop("duration_unit", UNSET)
        duration_unit: StopOrderRequestDurationUnit | Unset
        if isinstance(_duration_unit, Unset):
            duration_unit = UNSET
        else:
            duration_unit = StopOrderRequestDurationUnit(_duration_unit)

        reason_description = d.pop("reason_description", UNSET)

        stop_order_request = cls(
            stop_reason=stop_reason,
            transaction_token=transaction_token,
            duration=duration,
            duration_unit=duration_unit,
            reason_description=reason_description,
        )

        stop_order_request.additional_properties = d
        return stop_order_request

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
