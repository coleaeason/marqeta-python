from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.policy_apr_tier_response import PolicyAprTierResponse


T = TypeVar("T", bound="PolicyAprPurchaseResponse")


@_attrs_define
class PolicyAprPurchaseResponse:
    """Contains information on the pricing strategy for purchases.

    Attributes:
        external_token (str | Unset): Unique identifier of the pricing strategy on a credit program.
        name (str | Unset): Name of the pricing strategy.
        tiers (list[PolicyAprTierResponse] | Unset): One or more risk tiers for a pricing strategy.
    """

    external_token: str | Unset = UNSET
    name: str | Unset = UNSET
    tiers: list[PolicyAprTierResponse] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        external_token = self.external_token

        name = self.name

        tiers: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.tiers, Unset):
            tiers = []
            for tiers_item_data in self.tiers:
                tiers_item = tiers_item_data.to_dict()
                tiers.append(tiers_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if external_token is not UNSET:
            field_dict["external_token"] = external_token
        if name is not UNSET:
            field_dict["name"] = name
        if tiers is not UNSET:
            field_dict["tiers"] = tiers

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.policy_apr_tier_response import PolicyAprTierResponse

        d = dict(src_dict)
        external_token = d.pop("external_token", UNSET)

        name = d.pop("name", UNSET)

        _tiers = d.pop("tiers", UNSET)
        tiers: list[PolicyAprTierResponse] | Unset = UNSET
        if _tiers is not UNSET:
            tiers = []
            for tiers_item_data in _tiers:
                tiers_item = PolicyAprTierResponse.from_dict(tiers_item_data)

                tiers.append(tiers_item)

        policy_apr_purchase_response = cls(
            external_token=external_token,
            name=name,
            tiers=tiers,
        )

        policy_apr_purchase_response.additional_properties = d
        return policy_apr_purchase_response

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
