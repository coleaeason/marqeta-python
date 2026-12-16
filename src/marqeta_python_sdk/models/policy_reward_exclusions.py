from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="PolicyRewardExclusions")


@_attrs_define
class PolicyRewardExclusions:
    """Defines what merchant category codes (MCCs) are excluded from earning rewards.
    MCCs must be a four-digit number, or a range of two four-digit numbers separated by a hyphen.

        Attributes:
            custom_exclusions (list[str] | Unset): List of merchant category codes (MCCs).
                MCCs must be a four-digit number, or a range of two four-digit numbers separated by a hyphen.
            use_default_exclusions (bool | Unset): Indicates whether to use the default exclusion list.

                * If `true`, the default exclusion list is used.
                * If `false`, the custom exclusion list is used, if custom exclusions are included.
    """

    custom_exclusions: list[str] | Unset = UNSET
    use_default_exclusions: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        custom_exclusions: list[str] | Unset = UNSET
        if not isinstance(self.custom_exclusions, Unset):
            custom_exclusions = self.custom_exclusions

        use_default_exclusions = self.use_default_exclusions

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if custom_exclusions is not UNSET:
            field_dict["custom_exclusions"] = custom_exclusions
        if use_default_exclusions is not UNSET:
            field_dict["use_default_exclusions"] = use_default_exclusions

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        custom_exclusions = cast(list[str], d.pop("custom_exclusions", UNSET))

        use_default_exclusions = d.pop("use_default_exclusions", UNSET)

        policy_reward_exclusions = cls(
            custom_exclusions=custom_exclusions,
            use_default_exclusions=use_default_exclusions,
        )

        policy_reward_exclusions.additional_properties = d
        return policy_reward_exclusions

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
