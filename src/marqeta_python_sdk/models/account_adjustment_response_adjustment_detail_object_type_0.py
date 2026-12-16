from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="AccountAdjustmentResponseAdjustmentDetailObjectType0")


@_attrs_define
class AccountAdjustmentResponseAdjustmentDetailObjectType0:
    """Contains the adjustment's full details.

    The fields returned in this object depend on the adjustment type.

    Interest returns interest details.
    For the specific fields returned, see the `detail_object` fields marked "Returned for interest journal entries" in
    the <</core-api/credit-account-journal-entries#getAccountJournalEntry, account journal entry response fields>>.

    Disputes return dispute details.
    For the specific fields returned, see the <</core-api/credit-account-disputes#retrieveDispute, dispute response
    fields>>.

    """

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        account_adjustment_response_adjustment_detail_object_type_0 = cls()

        account_adjustment_response_adjustment_detail_object_type_0.additional_properties = d
        return account_adjustment_response_adjustment_detail_object_type_0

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
