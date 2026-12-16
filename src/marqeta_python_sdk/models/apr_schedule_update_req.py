from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.account_apr_type import AccountAprType

if TYPE_CHECKING:
    from ..models.apr_schedule_entry_update_req import AprScheduleEntryUpdateReq


T = TypeVar("T", bound="AprScheduleUpdateReq")


@_attrs_define
class AprScheduleUpdateReq:
    """
    Attributes:
        schedule (list[AprScheduleEntryUpdateReq]): Contains one or more `schedule` objects, which contain information
            about the annual percentage rates (APRs) associated with the type of balance on the credit account and when they
            are effective.
        type_ (AccountAprType): Type of APR.

            * `GO_TO` - Default APR rate that is applicable when any promotional periods expire.
            * `PROMOTIONAL` - A temporary rate that is applicable for a specified period of time.
    """

    schedule: list[AprScheduleEntryUpdateReq]
    type_: AccountAprType
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        schedule = []
        for schedule_item_data in self.schedule:
            schedule_item = schedule_item_data.to_dict()
            schedule.append(schedule_item)

        type_ = self.type_.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "schedule": schedule,
                "type": type_,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.apr_schedule_entry_update_req import AprScheduleEntryUpdateReq

        d = dict(src_dict)
        schedule = []
        _schedule = d.pop("schedule")
        for schedule_item_data in _schedule:
            schedule_item = AprScheduleEntryUpdateReq.from_dict(schedule_item_data)

            schedule.append(schedule_item)

        type_ = AccountAprType(d.pop("type"))

        apr_schedule_update_req = cls(
            schedule=schedule,
            type_=type_,
        )

        apr_schedule_update_req.additional_properties = d
        return apr_schedule_update_req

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
