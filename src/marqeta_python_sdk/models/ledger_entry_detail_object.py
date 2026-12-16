from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="LedgerEntryDetailObject")


@_attrs_define
class LedgerEntryDetailObject:
    """Contains the ledger entry's full details.
    The fields returned in this object vary based on the ledger entry group.

    The following lists each ledger entry group and the specific fields returned for each group.

    * Purchases and refunds: see the <</core-api/transactions#getTransactions, transactions>> response fields.

    * Disputes: see the <</core-api/credit-account-disputes#retrieveDispute, account disputes response fields.>>

    * Original credit transaction (OCT): see the <</core-api/push-to-card-payments#_create_push_to_card_disbursement,
    Push-to-Card disbursement>> fields.

    * Rewards: see the <</core-api/credit-account-rewards#createReward, account reward>> response fields.

    * Payments: see the <</core-api/credit-account-payments#retrievePayment, account payment>> response fields.

    * Balance refunds: see the <</core-api/credit-account-balance-refunds#createBalanceRefund, balance refund>> response
    fields.

    * Adjustments: see the <</core-api/credit-account-adjustments#retrieveAdjustment, account adjustment>> response
    fields.

    * Interest and fees: see fields below.

    """

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        ledger_entry_detail_object = cls()

        ledger_entry_detail_object.additional_properties = d
        return ledger_entry_detail_object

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
