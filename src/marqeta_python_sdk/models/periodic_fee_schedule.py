from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.periodic_fee_schedule_type import PeriodicFeeScheduleType
from ..types import UNSET, Unset

T = TypeVar("T", bound="PeriodicFeeSchedule")


@_attrs_define
class PeriodicFeeSchedule:
    """periodic fee schedules on account

    Attributes:
        amount (float | Unset): fee amount
        effective_date (datetime.date | Unset): date the fee becomes effective
        next_fee_impact_date (datetime.date | Unset): date of the next time fee will be charged
        type_ (PeriodicFeeScheduleType | Unset): type of fee to be charged
    """

    amount: float | Unset = UNSET
    effective_date: datetime.date | Unset = UNSET
    next_fee_impact_date: datetime.date | Unset = UNSET
    type_: PeriodicFeeScheduleType | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        amount = self.amount

        effective_date: str | Unset = UNSET
        if not isinstance(self.effective_date, Unset):
            effective_date = self.effective_date.isoformat()

        next_fee_impact_date: str | Unset = UNSET
        if not isinstance(self.next_fee_impact_date, Unset):
            next_fee_impact_date = self.next_fee_impact_date.isoformat()

        type_: str | Unset = UNSET
        if not isinstance(self.type_, Unset):
            type_ = self.type_.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if amount is not UNSET:
            field_dict["amount"] = amount
        if effective_date is not UNSET:
            field_dict["effective_date"] = effective_date
        if next_fee_impact_date is not UNSET:
            field_dict["next_fee_impact_date"] = next_fee_impact_date
        if type_ is not UNSET:
            field_dict["type"] = type_

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        amount = d.pop("amount", UNSET)

        _effective_date = d.pop("effective_date", UNSET)
        effective_date: datetime.date | Unset
        if isinstance(_effective_date, Unset):
            effective_date = UNSET
        else:
            effective_date = datetime.date.fromisoformat(_effective_date)

        _next_fee_impact_date = d.pop("next_fee_impact_date", UNSET)
        next_fee_impact_date: datetime.date | Unset
        if isinstance(_next_fee_impact_date, Unset):
            next_fee_impact_date = UNSET
        else:
            next_fee_impact_date = datetime.date.fromisoformat(_next_fee_impact_date)

        _type_ = d.pop("type", UNSET)
        type_: PeriodicFeeScheduleType | Unset
        if isinstance(_type_, Unset):
            type_ = UNSET
        else:
            type_ = PeriodicFeeScheduleType(_type_)

        periodic_fee_schedule = cls(
            amount=amount,
            effective_date=effective_date,
            next_fee_impact_date=next_fee_impact_date,
            type_=type_,
        )

        periodic_fee_schedule.additional_properties = d
        return periodic_fee_schedule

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
