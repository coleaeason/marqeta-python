from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.account_apr_type import AccountAprType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.apr_schedule_entry_response import AprScheduleEntryResponse


T = TypeVar("T", bound="AprScheduleResponse")


@_attrs_define
class AprScheduleResponse:
    """
    Attributes:
        schedule (list[AprScheduleEntryResponse]): Contains one or more `schedule` objects, which contain information
            about the annual percentage rates (APRs) associated with the type of balance on the credit account and when they
            are effective.
        type_ (AccountAprType): Type of APR.

            * `GO_TO` - Default APR rate that is applicable when any promotional periods expire.
            * `PROMOTIONAL` - A temporary rate that is applicable for a specified period of time.
        active (bool | Unset): Whether the APR is active.
        created_date (datetime.datetime | Unset): Date and time when the APR was created on Marqeta's credit platform,
            in UTC.
        updated_date (datetime.datetime | Unset): Date and time when the APR was last updated on Marqeta's credit
            platform, in UTC.
    """

    schedule: list[AprScheduleEntryResponse]
    type_: AccountAprType
    active: bool | Unset = UNSET
    created_date: datetime.datetime | Unset = UNSET
    updated_date: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        schedule = []
        for schedule_item_data in self.schedule:
            schedule_item = schedule_item_data.to_dict()
            schedule.append(schedule_item)

        type_ = self.type_.value

        active = self.active

        created_date: str | Unset = UNSET
        if not isinstance(self.created_date, Unset):
            created_date = self.created_date.isoformat()

        updated_date: str | Unset = UNSET
        if not isinstance(self.updated_date, Unset):
            updated_date = self.updated_date.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "schedule": schedule,
                "type": type_,
            }
        )
        if active is not UNSET:
            field_dict["active"] = active
        if created_date is not UNSET:
            field_dict["created_date"] = created_date
        if updated_date is not UNSET:
            field_dict["updated_date"] = updated_date

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.apr_schedule_entry_response import AprScheduleEntryResponse

        d = dict(src_dict)
        schedule = []
        _schedule = d.pop("schedule")
        for schedule_item_data in _schedule:
            schedule_item = AprScheduleEntryResponse.from_dict(schedule_item_data)

            schedule.append(schedule_item)

        type_ = AccountAprType(d.pop("type"))

        active = d.pop("active", UNSET)

        _created_date = d.pop("created_date", UNSET)
        created_date: datetime.datetime | Unset
        if isinstance(_created_date, Unset):
            created_date = UNSET
        else:
            created_date = datetime.datetime.fromisoformat(_created_date)

        _updated_date = d.pop("updated_date", UNSET)
        updated_date: datetime.datetime | Unset
        if isinstance(_updated_date, Unset):
            updated_date = UNSET
        else:
            updated_date = datetime.datetime.fromisoformat(_updated_date)

        apr_schedule_response = cls(
            schedule=schedule,
            type_=type_,
            active=active,
            created_date=created_date,
            updated_date=updated_date,
        )

        apr_schedule_response.additional_properties = d
        return apr_schedule_response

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
