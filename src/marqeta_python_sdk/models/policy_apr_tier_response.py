from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="PolicyAprTierResponse")


@_attrs_define
class PolicyAprTierResponse:
    """Response details for the APR for a risk tier.

    Attributes:
        apr (float | Unset): Value of the APR. Default: 0.0.
        margin_rate (float | Unset): Margin rate for the risk tier for a pricing strategy.
    """

    apr: float | Unset = 0.0
    margin_rate: float | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        apr = self.apr

        margin_rate = self.margin_rate

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if apr is not UNSET:
            field_dict["apr"] = apr
        if margin_rate is not UNSET:
            field_dict["margin_rate"] = margin_rate

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        apr = d.pop("apr", UNSET)

        margin_rate = d.pop("margin_rate", UNSET)

        policy_apr_tier_response = cls(
            apr=apr,
            margin_rate=margin_rate,
        )

        policy_apr_tier_response.additional_properties = d
        return policy_apr_tier_response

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
