from __future__ import annotations

import datetime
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


T = TypeVar("T", bound="PolicyRewardResponse")


@_attrs_define
class PolicyRewardResponse:
    """Contains information on a reward policy.

    Attributes:
        accrual_strategy (PolicyRewardAccrualType | Unset): Reward accrual strategy for a credit program.
            If no value for `accrual_strategy` is set, the default value of this field is `DEFAULT`.
        conversions (list[PolicyRewardConversion] | Unset): List of one or more reward conversions.
        created_time (datetime.datetime | Unset): Date and time when the reward policy was created on Marqeta's credit
            platform, in UTC.
        description (str | Unset): Description of the reward policy.
        exclusions (PolicyRewardExclusions | Unset): Defines what merchant category codes (MCCs) are excluded from
            earning rewards.
            MCCs must be a four-digit number, or a range of two four-digit numbers separated by a hyphen.
        name (str | Unset): Name of the reward policy.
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
        rules (list[PolicyRewardPlatformRule] | Unset): A list of one or more reward rules.
        settlement_strategy (PolicyRewardSettlementType | Unset): Reward settlement strategy for a credit program.
        token (str | Unset): Unique identifier of the reward policy.
        updated_time (datetime.datetime | Unset): Date and time when the reward policy was last updated on Marqeta's
            credit platform, in UTC.
    """

    accrual_strategy: PolicyRewardAccrualType | Unset = UNSET
    conversions: list[PolicyRewardConversion] | Unset = UNSET
    created_time: datetime.datetime | Unset = UNSET
    description: str | Unset = UNSET
    exclusions: PolicyRewardExclusions | Unset = UNSET
    name: str | Unset = UNSET
    redemption_strategy: PolicyRewardRedemptionStrategy | Unset = UNSET
    rounding_strategy: PolicyRewardRoundingStrategy | Unset = UNSET
    rules: list[PolicyRewardPlatformRule] | Unset = UNSET
    settlement_strategy: PolicyRewardSettlementType | Unset = UNSET
    token: str | Unset = UNSET
    updated_time: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        accrual_strategy: str | Unset = UNSET
        if not isinstance(self.accrual_strategy, Unset):
            accrual_strategy = self.accrual_strategy.value

        conversions: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.conversions, Unset):
            conversions = []
            for conversions_item_data in self.conversions:
                conversions_item = conversions_item_data.to_dict()
                conversions.append(conversions_item)

        created_time: str | Unset = UNSET
        if not isinstance(self.created_time, Unset):
            created_time = self.created_time.isoformat()

        description = self.description

        exclusions: dict[str, Any] | Unset = UNSET
        if not isinstance(self.exclusions, Unset):
            exclusions = self.exclusions.to_dict()

        name = self.name

        redemption_strategy: str | Unset = UNSET
        if not isinstance(self.redemption_strategy, Unset):
            redemption_strategy = self.redemption_strategy.value

        rounding_strategy: str | Unset = UNSET
        if not isinstance(self.rounding_strategy, Unset):
            rounding_strategy = self.rounding_strategy.value

        rules: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.rules, Unset):
            rules = []
            for rules_item_data in self.rules:
                rules_item = rules_item_data.to_dict()
                rules.append(rules_item)

        settlement_strategy: str | Unset = UNSET
        if not isinstance(self.settlement_strategy, Unset):
            settlement_strategy = self.settlement_strategy.value

        token = self.token

        updated_time: str | Unset = UNSET
        if not isinstance(self.updated_time, Unset):
            updated_time = self.updated_time.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if accrual_strategy is not UNSET:
            field_dict["accrual_strategy"] = accrual_strategy
        if conversions is not UNSET:
            field_dict["conversions"] = conversions
        if created_time is not UNSET:
            field_dict["created_time"] = created_time
        if description is not UNSET:
            field_dict["description"] = description
        if exclusions is not UNSET:
            field_dict["exclusions"] = exclusions
        if name is not UNSET:
            field_dict["name"] = name
        if redemption_strategy is not UNSET:
            field_dict["redemption_strategy"] = redemption_strategy
        if rounding_strategy is not UNSET:
            field_dict["rounding_strategy"] = rounding_strategy
        if rules is not UNSET:
            field_dict["rules"] = rules
        if settlement_strategy is not UNSET:
            field_dict["settlement_strategy"] = settlement_strategy
        if token is not UNSET:
            field_dict["token"] = token
        if updated_time is not UNSET:
            field_dict["updated_time"] = updated_time

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.policy_reward_conversion import PolicyRewardConversion
        from ..models.policy_reward_exclusions import PolicyRewardExclusions
        from ..models.policy_reward_platform_rule import PolicyRewardPlatformRule

        d = dict(src_dict)
        _accrual_strategy = d.pop("accrual_strategy", UNSET)
        accrual_strategy: PolicyRewardAccrualType | Unset
        if isinstance(_accrual_strategy, Unset):
            accrual_strategy = UNSET
        else:
            accrual_strategy = PolicyRewardAccrualType(_accrual_strategy)

        _conversions = d.pop("conversions", UNSET)
        conversions: list[PolicyRewardConversion] | Unset = UNSET
        if _conversions is not UNSET:
            conversions = []
            for conversions_item_data in _conversions:
                conversions_item = PolicyRewardConversion.from_dict(conversions_item_data)

                conversions.append(conversions_item)

        _created_time = d.pop("created_time", UNSET)
        created_time: datetime.datetime | Unset
        if isinstance(_created_time, Unset):
            created_time = UNSET
        else:
            created_time = datetime.datetime.fromisoformat(_created_time)

        description = d.pop("description", UNSET)

        _exclusions = d.pop("exclusions", UNSET)
        exclusions: PolicyRewardExclusions | Unset
        if isinstance(_exclusions, Unset):
            exclusions = UNSET
        else:
            exclusions = PolicyRewardExclusions.from_dict(_exclusions)

        name = d.pop("name", UNSET)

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

        _rules = d.pop("rules", UNSET)
        rules: list[PolicyRewardPlatformRule] | Unset = UNSET
        if _rules is not UNSET:
            rules = []
            for rules_item_data in _rules:
                rules_item = PolicyRewardPlatformRule.from_dict(rules_item_data)

                rules.append(rules_item)

        _settlement_strategy = d.pop("settlement_strategy", UNSET)
        settlement_strategy: PolicyRewardSettlementType | Unset
        if isinstance(_settlement_strategy, Unset):
            settlement_strategy = UNSET
        else:
            settlement_strategy = PolicyRewardSettlementType(_settlement_strategy)

        token = d.pop("token", UNSET)

        _updated_time = d.pop("updated_time", UNSET)
        updated_time: datetime.datetime | Unset
        if isinstance(_updated_time, Unset):
            updated_time = UNSET
        else:
            updated_time = datetime.datetime.fromisoformat(_updated_time)

        policy_reward_response = cls(
            accrual_strategy=accrual_strategy,
            conversions=conversions,
            created_time=created_time,
            description=description,
            exclusions=exclusions,
            name=name,
            redemption_strategy=redemption_strategy,
            rounding_strategy=rounding_strategy,
            rules=rules,
            settlement_strategy=settlement_strategy,
            token=token,
            updated_time=updated_time,
        )

        policy_reward_response.additional_properties = d
        return policy_reward_response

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
