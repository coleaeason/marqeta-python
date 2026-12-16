from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.delinquency_transition_response import DelinquencyTransitionResponse


T = TypeVar("T", bound="DelinquencyTransitionsResponsePage")


@_attrs_define
class DelinquencyTransitionsResponsePage:
    """Returns paginated information for multiple delinquency state transitions.

    Attributes:
        count (int): Number of resources returned.
        data (list[DelinquencyTransitionResponse]): List of delinquency state transitions.
        end_index (int): Sort order index of the last resource in the returned array.
        is_more (bool): A value of `true` indicates that more unreturned resources exist.
        start_index (int): Sort order index of the first resource in the returned array.
    """

    count: int
    data: list[DelinquencyTransitionResponse]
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
        from ..models.delinquency_transition_response import DelinquencyTransitionResponse

        d = dict(src_dict)
        count = d.pop("count")

        data = []
        _data = d.pop("data")
        for data_item_data in _data:
            data_item = DelinquencyTransitionResponse.from_dict(data_item_data)

            data.append(data_item)

        end_index = d.pop("end_index")

        is_more = d.pop("is_more")

        start_index = d.pop("start_index")

        delinquency_transitions_response_page = cls(
            count=count,
            data=data,
            end_index=end_index,
            is_more=is_more,
            start_index=start_index,
        )

        delinquency_transitions_response_page.additional_properties = d
        return delinquency_transitions_response_page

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
