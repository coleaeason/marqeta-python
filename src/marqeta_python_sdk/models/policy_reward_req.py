from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.policy_reward_accrual_type import PolicyRewardAccrualType
from ..models.policy_reward_redemption_strategy import PolicyRewardRedemptionStrategy
from ..models.policy_reward_rounding_strategy import PolicyRewardRoundingStrategy
from ..models.policy_reward_settlement_type import PolicyRewardSettlementType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.policy_reward_conversion import PolicyRewardConversion
    from ..models.policy_reward_exclusions import PolicyRewardExclusions
    from ..models.policy_reward_platform_rule import PolicyRewardPlatformRule


T = TypeVar("T", bound="PolicyRewardReq")


@_attrs_define
class PolicyRewardReq:
    """Request details for a reward policy.

    Attributes:
        conversions (list[PolicyRewardConversion]): List of one or more reward conversions.
        exclusions (PolicyRewardExclusions): Defines what merchant category codes (MCCs) are excluded from earning
            rewards.
            MCCs must be a four-digit number, or a range of two four-digit numbers separated by a hyphen.
        name (str): Name of the reward policy.
        rules (list[PolicyRewardPlatformRule]): List of one or more reward rules.
        settlement_strategy (PolicyRewardSettlementType): Reward settlement strategy for a credit program.
        accrual_strategy (PolicyRewardAccrualType | Unset): Reward accrual strategy for a credit program.
            If no value for `accrual_strategy` is set, the default value of this field is `DEFAULT`.
        description (str | Unset): Description of the reward policy.
        redemption_strategy (PolicyRewardRedemptionStrategy | Unset): Redemption strategy for reward redemption
            behavior.
            If no value for `redemption_strategy` is set, then the default value of this field is `MANUAL`.

            Available options:

            * `AUTO`: Automatically redeem rewards when conditions are met.
            * `MANUAL`: Require manual intervention for reward redemption (default).
        rounding_strategy (PolicyRewardRoundingStrategy | Unset): Rounding strategy for reward accrual calculations.
            If no value for `rounding_strategy` is set, then the default value of this field is `ROUND_HALF_EVEN`.

            Available options:

            * `ROUND_UP`: Always rounds away from zero to whole numbers.
            * `ROUND_DOWN`: Always rounds towards zero to whole numbers.
            * `ROUND_HALF_EVEN`: Rounds to two decimal places using half-even logic (default).
            * `ROUND_HALF_EVEN_WHOLE`: Rounds to whole numbers using half-even logic.
        token (str | Unset): Unique identifier of the reward policy.
    """

    conversions: list[PolicyRewardConversion]
    exclusions: PolicyRewardExclusions
    name: str
    rules: list[PolicyRewardPlatformRule]
    settlement_strategy: PolicyRewardSettlementType
    accrual_strategy: PolicyRewardAccrualType | Unset = UNSET
    description: str | Unset = UNSET
    redemption_strategy: PolicyRewardRedemptionStrategy | Unset = UNSET
    rounding_strategy: PolicyRewardRoundingStrategy | Unset = UNSET
    token: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        conversions = []
        for conversions_item_data in self.conversions:
            conversions_item = conversions_item_data.to_dict()
            conversions.append(conversions_item)

        exclusions = self.exclusions.to_dict()

        name = self.name

        rules = []
        for rules_item_data in self.rules:
            rules_item = rules_item_data.to_dict()
            rules.append(rules_item)

        settlement_strategy = self.settlement_strategy.value

        accrual_strategy: str | Unset = UNSET
        if not isinstance(self.accrual_strategy, Unset):
            accrual_strategy = self.accrual_strategy.value

        description = self.description

        redemption_strategy: str | Unset = UNSET
        if not isinstance(self.redemption_strategy, Unset):
            redemption_strategy = self.redemption_strategy.value

        rounding_strategy: str | Unset = UNSET
        if not isinstance(self.rounding_strategy, Unset):
            rounding_strategy = self.rounding_strategy.value

        token = self.token

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "conversions": conversions,
                "exclusions": exclusions,
                "name": name,
                "rules": rules,
                "settlement_strategy": settlement_strategy,
            }
        )
        if accrual_strategy is not UNSET:
            field_dict["accrual_strategy"] = accrual_strategy
        if description is not UNSET:
            field_dict["description"] = description
        if redemption_strategy is not UNSET:
            field_dict["redemption_strategy"] = redemption_strategy
        if rounding_strategy is not UNSET:
            field_dict["rounding_strategy"] = rounding_strategy
        if token is not UNSET:
            field_dict["token"] = token

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.policy_reward_conversion import PolicyRewardConversion
        from ..models.policy_reward_exclusions import PolicyRewardExclusions
        from ..models.policy_reward_platform_rule import PolicyRewardPlatformRule

        d = dict(src_dict)
        conversions = []
        _conversions = d.pop("conversions")
        for conversions_item_data in _conversions:
            conversions_item = PolicyRewardConversion.from_dict(conversions_item_data)

            conversions.append(conversions_item)

        exclusions = PolicyRewardExclusions.from_dict(d.pop("exclusions"))

        name = d.pop("name")

        rules = []
        _rules = d.pop("rules")
        for rules_item_data in _rules:
            rules_item = PolicyRewardPlatformRule.from_dict(rules_item_data)

            rules.append(rules_item)

        settlement_strategy = PolicyRewardSettlementType(d.pop("settlement_strategy"))

        _accrual_strategy = d.pop("accrual_strategy", UNSET)
        accrual_strategy: PolicyRewardAccrualType | Unset
        if isinstance(_accrual_strategy, Unset):
            accrual_strategy = UNSET
        else:
            accrual_strategy = PolicyRewardAccrualType(_accrual_strategy)

        description = d.pop("description", UNSET)

        _redemption_strategy = d.pop("redemption_strategy", UNSET)
        redemption_strategy: PolicyRewardRedemptionStrategy | Unset
        if isinstance(_redemption_strategy, Unset):
            redemption_strategy = UNSET
        else:
            redemption_strategy = PolicyRewardRedemptionStrategy(_redemption_strategy)

        _rounding_strategy = d.pop("rounding_strategy", UNSET)
        rounding_strategy: PolicyRewardRoundingStrategy | Unset
        if isinstance(_rounding_strategy, Unset):
            rounding_strategy = UNSET
        else:
            rounding_strategy = PolicyRewardRoundingStrategy(_rounding_strategy)

        token = d.pop("token", UNSET)

        policy_reward_req = cls(
            conversions=conversions,
            exclusions=exclusions,
            name=name,
            rules=rules,
            settlement_strategy=settlement_strategy,
            accrual_strategy=accrual_strategy,
            description=description,
            redemption_strategy=redemption_strategy,
            rounding_strategy=rounding_strategy,
            token=token,
        )

        policy_reward_req.additional_properties = d
        return policy_reward_req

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
