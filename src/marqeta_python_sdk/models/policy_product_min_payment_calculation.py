from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.policy_product_min_payment_percentage import PolicyProductMinPaymentPercentage


T = TypeVar("T", bound="PolicyProductMinPaymentCalculation")


@_attrs_define
class PolicyProductMinPaymentCalculation:
    """Contains information used to calculate the minimum payment amount on a credit product policy.

    Attributes:
        include_overlimit_amount (bool): Whether to include the overlimit amount when calculating the minimum payment.
        include_past_due_amount (bool): Whether to include the past due amount when calculating the minimum payment.
        min_payment_flat_amount (float | Unset): Minimum payment, expressed as a flat amount, due on the payment due
            day.
        min_payment_percentage (PolicyProductMinPaymentPercentage | Unset): Contains information used to calculate the
            minimum payment amount when expressed as a percentage.
    """

    include_overlimit_amount: bool
    include_past_due_amount: bool
    min_payment_flat_amount: float | Unset = UNSET
    min_payment_percentage: PolicyProductMinPaymentPercentage | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        include_overlimit_amount = self.include_overlimit_amount

        include_past_due_amount = self.include_past_due_amount

        min_payment_flat_amount = self.min_payment_flat_amount

        min_payment_percentage: dict[str, Any] | Unset = UNSET
        if not isinstance(self.min_payment_percentage, Unset):
            min_payment_percentage = self.min_payment_percentage.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "include_overlimit_amount": include_overlimit_amount,
                "include_past_due_amount": include_past_due_amount,
            }
        )
        if min_payment_flat_amount is not UNSET:
            field_dict["min_payment_flat_amount"] = min_payment_flat_amount
        if min_payment_percentage is not UNSET:
            field_dict["min_payment_percentage"] = min_payment_percentage

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.policy_product_min_payment_percentage import PolicyProductMinPaymentPercentage

        d = dict(src_dict)
        include_overlimit_amount = d.pop("include_overlimit_amount")

        include_past_due_amount = d.pop("include_past_due_amount")

        min_payment_flat_amount = d.pop("min_payment_flat_amount", UNSET)

        _min_payment_percentage = d.pop("min_payment_percentage", UNSET)
        min_payment_percentage: PolicyProductMinPaymentPercentage | Unset
        if isinstance(_min_payment_percentage, Unset):
            min_payment_percentage = UNSET
        else:
            min_payment_percentage = PolicyProductMinPaymentPercentage.from_dict(_min_payment_percentage)

        policy_product_min_payment_calculation = cls(
            include_overlimit_amount=include_overlimit_amount,
            include_past_due_amount=include_past_due_amount,
            min_payment_flat_amount=min_payment_flat_amount,
            min_payment_percentage=min_payment_percentage,
        )

        policy_product_min_payment_calculation.additional_properties = d
        return policy_product_min_payment_calculation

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
