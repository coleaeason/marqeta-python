from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.policy_reward_conversion_type import PolicyRewardConversionType
from ..types import UNSET, Unset

T = TypeVar("T", bound="PolicyRewardConversion")


@_attrs_define
class PolicyRewardConversion:
    """Defines the conversion properties intended for a reward policy.

    Attributes:
        conversion_increment (int): The static amount to reward if the rule conditions are met.
        conversion_rate (float): The rate that points are worth with converting the REDEMPTION_TYPE indicated.
        type_ (PolicyRewardConversionType): Type of conversion.
        currency (str | Unset): Type of currency used with the conversion rate.
    """

    conversion_increment: int
    conversion_rate: float
    type_: PolicyRewardConversionType
    currency: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        conversion_increment = self.conversion_increment

        conversion_rate = self.conversion_rate

        type_ = self.type_.value

        currency = self.currency

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "conversion_increment": conversion_increment,
                "conversion_rate": conversion_rate,
                "type": type_,
            }
        )
        if currency is not UNSET:
            field_dict["currency"] = currency

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        conversion_increment = d.pop("conversion_increment")

        conversion_rate = d.pop("conversion_rate")

        type_ = PolicyRewardConversionType(d.pop("type"))

        currency = d.pop("currency", UNSET)

        policy_reward_conversion = cls(
            conversion_increment=conversion_increment,
            conversion_rate=conversion_rate,
            type_=type_,
            currency=currency,
        )

        policy_reward_conversion.additional_properties = d
        return policy_reward_conversion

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
