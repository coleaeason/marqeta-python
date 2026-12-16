from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.policy_apr_tier_req import PolicyAprTierReq


T = TypeVar("T", bound="PolicyAprPurchaseReq")


@_attrs_define
class PolicyAprPurchaseReq:
    """Contains information on the pricing strategy for purchases.

    Attributes:
        tiers (list[PolicyAprTierReq]): One or more risk tiers for a pricing strategy.
        external_token (str | Unset): Unique identifier of the external pricing strategy for the credit program.
        name (str | Unset): Name of the pricing strategy.
    """

    tiers: list[PolicyAprTierReq]
    external_token: str | Unset = UNSET
    name: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        tiers = []
        for tiers_item_data in self.tiers:
            tiers_item = tiers_item_data.to_dict()
            tiers.append(tiers_item)

        external_token = self.external_token

        name = self.name

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "tiers": tiers,
            }
        )
        if external_token is not UNSET:
            field_dict["external_token"] = external_token
        if name is not UNSET:
            field_dict["name"] = name

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.policy_apr_tier_req import PolicyAprTierReq

        d = dict(src_dict)
        tiers = []
        _tiers = d.pop("tiers")
        for tiers_item_data in _tiers:
            tiers_item = PolicyAprTierReq.from_dict(tiers_item_data)

            tiers.append(tiers_item)

        external_token = d.pop("external_token", UNSET)

        name = d.pop("name", UNSET)

        policy_apr_purchase_req = cls(
            tiers=tiers,
            external_token=external_token,
            name=name,
        )

        policy_apr_purchase_req.additional_properties = d
        return policy_apr_purchase_req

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
