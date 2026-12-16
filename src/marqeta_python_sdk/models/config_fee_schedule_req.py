from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.account_product_fee_type import AccountProductFeeType

if TYPE_CHECKING:
    from ..models.config_fee_schedule_entry import ConfigFeeScheduleEntry


T = TypeVar("T", bound="ConfigFeeScheduleReq")


@_attrs_define
class ConfigFeeScheduleReq:
    """Contains information relevant to configuring fees.

    Attributes:
        schedule (list[ConfigFeeScheduleEntry]): Contains one or more fee schedules.
        type_ (AccountProductFeeType): Type of fee.
    """

    schedule: list[ConfigFeeScheduleEntry]
    type_: AccountProductFeeType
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
        from ..models.config_fee_schedule_entry import ConfigFeeScheduleEntry

        d = dict(src_dict)
        schedule = []
        _schedule = d.pop("schedule")
        for schedule_item_data in _schedule:
            schedule_item = ConfigFeeScheduleEntry.from_dict(schedule_item_data)

            schedule.append(schedule_item)

        type_ = AccountProductFeeType(d.pop("type"))

        config_fee_schedule_req = cls(
            schedule=schedule,
            type_=type_,
        )

        config_fee_schedule_req.additional_properties = d
        return config_fee_schedule_req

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
