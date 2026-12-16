from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="PolicyRewardRuleAttributes")


@_attrs_define
class PolicyRewardRuleAttributes:
    """Additional properties for which the rule can be used to determine reward accrual eligibility for a transaction.

    Attributes:
        max_spend (float | Unset): Maximum spend amount.
        mcc (list[str] | Unset): List of merchant category codes (MCCs).
            MCCs must be a four-digit number, or a range of two four-digit numbers separated by a hyphen.
        mid (list[str] | Unset): Comma-separated list of merchant IDs for the rule.
        min_spend (float | Unset): Minimum spend amount.
        spend_days (int | Unset): Maximum number of days since account creation within which the minimum spend
            requirements must be met to qualify for the reward (used for signup bonus rules).

            Positive integer values are allowed, with a minimum value of `1`.
        spend_total (float | Unset): Total spend amount.
    """

    max_spend: float | Unset = UNSET
    mcc: list[str] | Unset = UNSET
    mid: list[str] | Unset = UNSET
    min_spend: float | Unset = UNSET
    spend_days: int | Unset = UNSET
    spend_total: float | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        max_spend = self.max_spend

        mcc: list[str] | Unset = UNSET
        if not isinstance(self.mcc, Unset):
            mcc = self.mcc

        mid: list[str] | Unset = UNSET
        if not isinstance(self.mid, Unset):
            mid = self.mid

        min_spend = self.min_spend

        spend_days = self.spend_days

        spend_total = self.spend_total

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if max_spend is not UNSET:
            field_dict["max_spend"] = max_spend
        if mcc is not UNSET:
            field_dict["mcc"] = mcc
        if mid is not UNSET:
            field_dict["mid"] = mid
        if min_spend is not UNSET:
            field_dict["min_spend"] = min_spend
        if spend_days is not UNSET:
            field_dict["spend_days"] = spend_days
        if spend_total is not UNSET:
            field_dict["spend_total"] = spend_total

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        max_spend = d.pop("max_spend", UNSET)

        mcc = cast(list[str], d.pop("mcc", UNSET))

        mid = cast(list[str], d.pop("mid", UNSET))

        min_spend = d.pop("min_spend", UNSET)

        spend_days = d.pop("spend_days", UNSET)

        spend_total = d.pop("spend_total", UNSET)

        policy_reward_rule_attributes = cls(
            max_spend=max_spend,
            mcc=mcc,
            mid=mid,
            min_spend=min_spend,
            spend_days=spend_days,
            spend_total=spend_total,
        )

        policy_reward_rule_attributes.additional_properties = d
        return policy_reward_rule_attributes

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
