from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.policy_reward_platform_rule_calculation_type import PolicyRewardPlatformRuleCalculationType
from ..models.policy_reward_platform_rule_type import PolicyRewardPlatformRuleType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.policy_reward_rule_attributes import PolicyRewardRuleAttributes


T = TypeVar("T", bound="PolicyRewardPlatformRule")


@_attrs_define
class PolicyRewardPlatformRule:
    """Defines the rules intended for a reward policy.

    Attributes:
        description (str): The description of the rule.
        type_ (PolicyRewardPlatformRuleType): Type of rule.
        amount (float | None | Unset): The static amount to reward if the rule conditions are met.
        attributes (PolicyRewardRuleAttributes | Unset): Additional properties for which the rule can be used to
            determine reward accrual eligibility for a transaction.
        calculation_type (PolicyRewardPlatformRuleCalculationType | Unset): Type of calculation to use to evaluate if a
            rule has been satisfied.
        multiplier (float | None | Unset): The reward multiplier to apply the transaction, where '1' means 1x
            transaction amount.
    """

    description: str
    type_: PolicyRewardPlatformRuleType
    amount: float | None | Unset = UNSET
    attributes: PolicyRewardRuleAttributes | Unset = UNSET
    calculation_type: PolicyRewardPlatformRuleCalculationType | Unset = UNSET
    multiplier: float | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        description = self.description

        type_ = self.type_.value

        amount: float | None | Unset
        if isinstance(self.amount, Unset):
            amount = UNSET
        else:
            amount = self.amount

        attributes: dict[str, Any] | Unset = UNSET
        if not isinstance(self.attributes, Unset):
            attributes = self.attributes.to_dict()

        calculation_type: str | Unset = UNSET
        if not isinstance(self.calculation_type, Unset):
            calculation_type = self.calculation_type.value

        multiplier: float | None | Unset
        if isinstance(self.multiplier, Unset):
            multiplier = UNSET
        else:
            multiplier = self.multiplier

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "description": description,
                "type": type_,
            }
        )
        if amount is not UNSET:
            field_dict["amount"] = amount
        if attributes is not UNSET:
            field_dict["attributes"] = attributes
        if calculation_type is not UNSET:
            field_dict["calculation_type"] = calculation_type
        if multiplier is not UNSET:
            field_dict["multiplier"] = multiplier

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.policy_reward_rule_attributes import PolicyRewardRuleAttributes

        d = dict(src_dict)
        description = d.pop("description")

        type_ = PolicyRewardPlatformRuleType(d.pop("type"))

        def _parse_amount(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        amount = _parse_amount(d.pop("amount", UNSET))

        _attributes = d.pop("attributes", UNSET)
        attributes: PolicyRewardRuleAttributes | Unset
        if isinstance(_attributes, Unset):
            attributes = UNSET
        else:
            attributes = PolicyRewardRuleAttributes.from_dict(_attributes)

        _calculation_type = d.pop("calculation_type", UNSET)
        calculation_type: PolicyRewardPlatformRuleCalculationType | Unset
        if isinstance(_calculation_type, Unset):
            calculation_type = UNSET
        else:
            calculation_type = PolicyRewardPlatformRuleCalculationType(_calculation_type)

        def _parse_multiplier(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        multiplier = _parse_multiplier(d.pop("multiplier", UNSET))

        policy_reward_platform_rule = cls(
            description=description,
            type_=type_,
            amount=amount,
            attributes=attributes,
            calculation_type=calculation_type,
            multiplier=multiplier,
        )

        policy_reward_platform_rule.additional_properties = d
        return policy_reward_platform_rule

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
