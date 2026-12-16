from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.transaction_object import TransactionObject


T = TypeVar("T", bound="TransactionModelListResponse")


@_attrs_define
class TransactionModelListResponse:
    """
    Attributes:
        count (int | Unset): The number of resources to retrieve.

            This field is returned if there are resources in your returned array.
        data (list[TransactionObject] | Unset): An array of transaction objects.
            See the <</core-api/transactions/#transaction_model, Transaction object>> description at the top of this page.

            Objects are returned as appropriate to your query.
        end_index (int | Unset): The sort order index of the last resource in the returned array.

            This field is returned if there are resources in your returned array.
        is_more (bool | Unset): A value of `true` indicates that more unreturned resources exist.
            A value of `false` indicates that no more unreturned resources exist.

            This field is returned if there are resources in your returned array. Default: False.
        start_index (int | Unset): The sort order index of the first resource in the returned array.

            This field is returned if there are resources in your returned array.
    """

    count: int | Unset = UNSET
    data: list[TransactionObject] | Unset = UNSET
    end_index: int | Unset = UNSET
    is_more: bool | Unset = False
    start_index: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        count = self.count

        data: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.data, Unset):
            data = []
            for data_item_data in self.data:
                data_item = data_item_data.to_dict()
                data.append(data_item)

        end_index = self.end_index

        is_more = self.is_more

        start_index = self.start_index

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if count is not UNSET:
            field_dict["count"] = count
        if data is not UNSET:
            field_dict["data"] = data
        if end_index is not UNSET:
            field_dict["end_index"] = end_index
        if is_more is not UNSET:
            field_dict["is_more"] = is_more
        if start_index is not UNSET:
            field_dict["start_index"] = start_index

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.transaction_object import TransactionObject

        d = dict(src_dict)
        count = d.pop("count", UNSET)

        _data = d.pop("data", UNSET)
        data: list[TransactionObject] | Unset = UNSET
        if _data is not UNSET:
            data = []
            for data_item_data in _data:
                data_item = TransactionObject.from_dict(data_item_data)

                data.append(data_item)

        end_index = d.pop("end_index", UNSET)

        is_more = d.pop("is_more", UNSET)

        start_index = d.pop("start_index", UNSET)

        transaction_model_list_response = cls(
            count=count,
            data=data,
            end_index=end_index,
            is_more=is_more,
            start_index=start_index,
        )

        transaction_model_list_response.additional_properties = d
        return transaction_model_list_response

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
