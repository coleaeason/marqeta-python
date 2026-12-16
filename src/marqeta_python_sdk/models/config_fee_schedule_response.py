from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.account_product_fee_type import AccountProductFeeType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.config_fee_schedule_entry import ConfigFeeScheduleEntry


T = TypeVar("T", bound="ConfigFeeScheduleResponse")


@_attrs_define
class ConfigFeeScheduleResponse:
    """Contains information returned when configuring fees.

    Attributes:
        active (bool | Unset): Whether the fee is active.
        created_date (datetime.datetime | Unset): Date and time when the fee was created on Marqeta's credit platform,
            in UTC.
        schedule (list[ConfigFeeScheduleEntry] | Unset): Contains one or more fee schedules.
        type_ (AccountProductFeeType | Unset): Type of fee.
        updated_date (datetime.datetime | Unset): Date and time when the fee was last updated on Marqeta's credit
            platform, in UTC.
    """

    active: bool | Unset = UNSET
    created_date: datetime.datetime | Unset = UNSET
    schedule: list[ConfigFeeScheduleEntry] | Unset = UNSET
    type_: AccountProductFeeType | Unset = UNSET
    updated_date: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        active = self.active

        created_date: str | Unset = UNSET
        if not isinstance(self.created_date, Unset):
            created_date = self.created_date.isoformat()

        schedule: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.schedule, Unset):
            schedule = []
            for schedule_item_data in self.schedule:
                schedule_item = schedule_item_data.to_dict()
                schedule.append(schedule_item)

        type_: str | Unset = UNSET
        if not isinstance(self.type_, Unset):
            type_ = self.type_.value

        updated_date: str | Unset = UNSET
        if not isinstance(self.updated_date, Unset):
            updated_date = self.updated_date.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if active is not UNSET:
            field_dict["active"] = active
        if created_date is not UNSET:
            field_dict["created_date"] = created_date
        if schedule is not UNSET:
            field_dict["schedule"] = schedule
        if type_ is not UNSET:
            field_dict["type"] = type_
        if updated_date is not UNSET:
            field_dict["updated_date"] = updated_date

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.config_fee_schedule_entry import ConfigFeeScheduleEntry

        d = dict(src_dict)
        active = d.pop("active", UNSET)

        _created_date = d.pop("created_date", UNSET)
        created_date: datetime.datetime | Unset
        if isinstance(_created_date, Unset):
            created_date = UNSET
        else:
            created_date = datetime.datetime.fromisoformat(_created_date)

        _schedule = d.pop("schedule", UNSET)
        schedule: list[ConfigFeeScheduleEntry] | Unset = UNSET
        if _schedule is not UNSET:
            schedule = []
            for schedule_item_data in _schedule:
                schedule_item = ConfigFeeScheduleEntry.from_dict(schedule_item_data)

                schedule.append(schedule_item)

        _type_ = d.pop("type", UNSET)
        type_: AccountProductFeeType | Unset
        if isinstance(_type_, Unset):
            type_ = UNSET
        else:
            type_ = AccountProductFeeType(_type_)

        _updated_date = d.pop("updated_date", UNSET)
        updated_date: datetime.datetime | Unset
        if isinstance(_updated_date, Unset):
            updated_date = UNSET
        else:
            updated_date = datetime.datetime.fromisoformat(_updated_date)

        config_fee_schedule_response = cls(
            active=active,
            created_date=created_date,
            schedule=schedule,
            type_=type_,
            updated_date=updated_date,
        )

        config_fee_schedule_response.additional_properties = d
        return config_fee_schedule_response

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
