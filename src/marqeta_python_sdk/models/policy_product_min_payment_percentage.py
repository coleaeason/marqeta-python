from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="PolicyProductMinPaymentPercentage")


@_attrs_define
class PolicyProductMinPaymentPercentage:
    """Contains information used to calculate the minimum payment amount when expressed as a percentage.

    Attributes:
        include_interest_charged (bool): Whether to include the amount of interest charged when calculating the minimum
            payment.
        percentage_of_balance (float): Minimum payment, expressed as a percentage of the total statement balance, due on
            the payment due day.
        include_all_fees_charged (bool | Unset): Whether to include all fees charged when calculating the minimum
            payment.
    """

    include_interest_charged: bool
    percentage_of_balance: float
    include_all_fees_charged: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        include_interest_charged = self.include_interest_charged

        percentage_of_balance = self.percentage_of_balance

        include_all_fees_charged = self.include_all_fees_charged

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "include_interest_charged": include_interest_charged,
                "percentage_of_balance": percentage_of_balance,
            }
        )
        if include_all_fees_charged is not UNSET:
            field_dict["include_all_fees_charged"] = include_all_fees_charged

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        include_interest_charged = d.pop("include_interest_charged")

        percentage_of_balance = d.pop("percentage_of_balance")

        include_all_fees_charged = d.pop("include_all_fees_charged", UNSET)

        policy_product_min_payment_percentage = cls(
            include_interest_charged=include_interest_charged,
            percentage_of_balance=percentage_of_balance,
            include_all_fees_charged=include_all_fees_charged,
        )

        policy_product_min_payment_percentage.additional_properties = d
        return policy_product_min_payment_percentage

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
