from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="AccountConfigMinPayment")


@_attrs_define
class AccountConfigMinPayment:
    """Contains configurations for a minimum payment override on a credit account, which overrides the minimum payment
    configurations on the associated credit product.

        Attributes:
            active (bool | Unset): Whether the minimum payment override is currently active.
            min_payment_flat_amount (float | Unset): Flat amount of the minimum payment override.
            min_payment_percentage (float | Unset): Percentage of the total statement balance used to calculate the minimum
                payment override amount.
            override_end_time (datetime.datetime | Unset): Date and time when the minimum payment override ends, in UTC.
            override_start_time (datetime.datetime | Unset): Date and time when the minimum payment override starts, in UTC.
    """

    active: bool | Unset = UNSET
    min_payment_flat_amount: float | Unset = UNSET
    min_payment_percentage: float | Unset = UNSET
    override_end_time: datetime.datetime | Unset = UNSET
    override_start_time: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        active = self.active

        min_payment_flat_amount = self.min_payment_flat_amount

        min_payment_percentage = self.min_payment_percentage

        override_end_time: str | Unset = UNSET
        if not isinstance(self.override_end_time, Unset):
            override_end_time = self.override_end_time.isoformat()

        override_start_time: str | Unset = UNSET
        if not isinstance(self.override_start_time, Unset):
            override_start_time = self.override_start_time.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if active is not UNSET:
            field_dict["active"] = active
        if min_payment_flat_amount is not UNSET:
            field_dict["min_payment_flat_amount"] = min_payment_flat_amount
        if min_payment_percentage is not UNSET:
            field_dict["min_payment_percentage"] = min_payment_percentage
        if override_end_time is not UNSET:
            field_dict["override_end_time"] = override_end_time
        if override_start_time is not UNSET:
            field_dict["override_start_time"] = override_start_time

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        active = d.pop("active", UNSET)

        min_payment_flat_amount = d.pop("min_payment_flat_amount", UNSET)

        min_payment_percentage = d.pop("min_payment_percentage", UNSET)

        _override_end_time = d.pop("override_end_time", UNSET)
        override_end_time: datetime.datetime | Unset
        if isinstance(_override_end_time, Unset):
            override_end_time = UNSET
        else:
            override_end_time = datetime.datetime.fromisoformat(_override_end_time)

        _override_start_time = d.pop("override_start_time", UNSET)
        override_start_time: datetime.datetime | Unset
        if isinstance(_override_start_time, Unset):
            override_start_time = UNSET
        else:
            override_start_time = datetime.datetime.fromisoformat(_override_start_time)

        account_config_min_payment = cls(
            active=active,
            min_payment_flat_amount=min_payment_flat_amount,
            min_payment_percentage=min_payment_percentage,
            override_end_time=override_end_time,
            override_start_time=override_start_time,
        )

        account_config_min_payment.additional_properties = d
        return account_config_min_payment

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
