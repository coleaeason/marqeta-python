from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="PolicyFeePeriodic")


@_attrs_define
class PolicyFeePeriodic:
    """Contains information on a specific periodic fee in a fee policy.

    Attributes:
        exclude_from_interest_calc (bool | Unset): Whether the periodic fee is excluded from interest calculation.
        fee_amount (float | Unset): Amount of the fee.
        number_of_days_post_activation (float | Unset): Number of days after an account is activated that the initial
            fee is charged.
            For example, if the value in this field is `30`, then the initial fee is charged 30 days after an account is
            activated.
    """

    exclude_from_interest_calc: bool | Unset = UNSET
    fee_amount: float | Unset = UNSET
    number_of_days_post_activation: float | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        exclude_from_interest_calc = self.exclude_from_interest_calc

        fee_amount = self.fee_amount

        number_of_days_post_activation = self.number_of_days_post_activation

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if exclude_from_interest_calc is not UNSET:
            field_dict["exclude_from_interest_calc"] = exclude_from_interest_calc
        if fee_amount is not UNSET:
            field_dict["fee_amount"] = fee_amount
        if number_of_days_post_activation is not UNSET:
            field_dict["number_of_days_post_activation"] = number_of_days_post_activation

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        exclude_from_interest_calc = d.pop("exclude_from_interest_calc", UNSET)

        fee_amount = d.pop("fee_amount", UNSET)

        number_of_days_post_activation = d.pop("number_of_days_post_activation", UNSET)

        policy_fee_periodic = cls(
            exclude_from_interest_calc=exclude_from_interest_calc,
            fee_amount=fee_amount,
            number_of_days_post_activation=number_of_days_post_activation,
        )

        policy_fee_periodic.additional_properties = d
        return policy_fee_periodic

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
