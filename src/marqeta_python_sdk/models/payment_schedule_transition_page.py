from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.payment_schedule_transition_response import PaymentScheduleTransitionResponse


T = TypeVar("T", bound="PaymentScheduleTransitionPage")


@_attrs_define
class PaymentScheduleTransitionPage:
    """Returns paginated information for multiple payment schedule transitions.

    Attributes:
        count (int): Number of resources returned.
        data (list[PaymentScheduleTransitionResponse]): List of payment schedule transitions.
        end_index (int): Sort order index of the last resource in the returned array.
        is_more (bool): A value of `true` indicates that more unreturned resources exist.
        start_index (int): Sort order index of the first resource in the returned array.
    """

    count: int
    data: list[PaymentScheduleTransitionResponse]
    end_index: int
    is_more: bool
    start_index: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        count = self.count

        data = []
        for data_item_data in self.data:
            data_item = data_item_data.to_dict()
            data.append(data_item)

        end_index = self.end_index

        is_more = self.is_more

        start_index = self.start_index

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "count": count,
                "data": data,
                "end_index": end_index,
                "is_more": is_more,
                "start_index": start_index,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.payment_schedule_transition_response import PaymentScheduleTransitionResponse

        d = dict(src_dict)
        count = d.pop("count")

        data = []
        _data = d.pop("data")
        for data_item_data in _data:
            data_item = PaymentScheduleTransitionResponse.from_dict(data_item_data)

            data.append(data_item)

        end_index = d.pop("end_index")

        is_more = d.pop("is_more")

        start_index = d.pop("start_index")

        payment_schedule_transition_page = cls(
            count=count,
            data=data,
            end_index=end_index,
            is_more=is_more,
            start_index=start_index,
        )

        payment_schedule_transition_page.additional_properties = d
        return payment_schedule_transition_page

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
