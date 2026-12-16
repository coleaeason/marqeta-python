from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.statement_interest_charge_apr_type import StatementInterestChargeAprType
from ..models.statement_interest_charge_balance_type import StatementInterestChargeBalanceType
from ..types import UNSET, Unset

T = TypeVar("T", bound="StatementInterestCharge")


@_attrs_define
class StatementInterestCharge:
    """Contains information on statement interest charges.

    Attributes:
        amount (float | Unset): Amount of interest calculated for the billing period.
        apr_type (StatementInterestChargeAprType | Unset): Type of APR.
        apr_value (float | Unset): Annual percentage rate.
        balance_subject_to_interest_rate (float | Unset): Average daily balance used to calculate interest.
        balance_type (StatementInterestChargeBalanceType | Unset): Type of balance.

            * `PURCHASE` - The balance on purchases.
    """

    amount: float | Unset = UNSET
    apr_type: StatementInterestChargeAprType | Unset = UNSET
    apr_value: float | Unset = UNSET
    balance_subject_to_interest_rate: float | Unset = UNSET
    balance_type: StatementInterestChargeBalanceType | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        amount = self.amount

        apr_type: str | Unset = UNSET
        if not isinstance(self.apr_type, Unset):
            apr_type = self.apr_type.value

        apr_value = self.apr_value

        balance_subject_to_interest_rate = self.balance_subject_to_interest_rate

        balance_type: str | Unset = UNSET
        if not isinstance(self.balance_type, Unset):
            balance_type = self.balance_type.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if amount is not UNSET:
            field_dict["amount"] = amount
        if apr_type is not UNSET:
            field_dict["apr_type"] = apr_type
        if apr_value is not UNSET:
            field_dict["apr_value"] = apr_value
        if balance_subject_to_interest_rate is not UNSET:
            field_dict["balance_subject_to_interest_rate"] = balance_subject_to_interest_rate
        if balance_type is not UNSET:
            field_dict["balance_type"] = balance_type

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        amount = d.pop("amount", UNSET)

        _apr_type = d.pop("apr_type", UNSET)
        apr_type: StatementInterestChargeAprType | Unset
        if isinstance(_apr_type, Unset):
            apr_type = UNSET
        else:
            apr_type = StatementInterestChargeAprType(_apr_type)

        apr_value = d.pop("apr_value", UNSET)

        balance_subject_to_interest_rate = d.pop("balance_subject_to_interest_rate", UNSET)

        _balance_type = d.pop("balance_type", UNSET)
        balance_type: StatementInterestChargeBalanceType | Unset
        if isinstance(_balance_type, Unset):
            balance_type = UNSET
        else:
            balance_type = StatementInterestChargeBalanceType(_balance_type)

        statement_interest_charge = cls(
            amount=amount,
            apr_type=apr_type,
            apr_value=apr_value,
            balance_subject_to_interest_rate=balance_subject_to_interest_rate,
            balance_type=balance_type,
        )

        statement_interest_charge.additional_properties = d
        return statement_interest_charge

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
