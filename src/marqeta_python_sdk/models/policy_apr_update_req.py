from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.policy_apr_purchase_req import PolicyAprPurchaseReq


T = TypeVar("T", bound="PolicyAprUpdateReq")


@_attrs_define
class PolicyAprUpdateReq:
    """Request details for an APR policy.

    Attributes:
        name (str): Name of the APR policy.
        description (str | Unset): Description of the APR policy.
        purchases (PolicyAprPurchaseReq | Unset): Contains information on the pricing strategy for purchases.
        token (str | Unset): Unique identifier of the APR policy.
    """

    name: str
    description: str | Unset = UNSET
    purchases: PolicyAprPurchaseReq | Unset = UNSET
    token: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        description = self.description

        purchases: dict[str, Any] | Unset = UNSET
        if not isinstance(self.purchases, Unset):
            purchases = self.purchases.to_dict()

        token = self.token

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "name": name,
            }
        )
        if description is not UNSET:
            field_dict["description"] = description
        if purchases is not UNSET:
            field_dict["purchases"] = purchases
        if token is not UNSET:
            field_dict["token"] = token

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.policy_apr_purchase_req import PolicyAprPurchaseReq

        d = dict(src_dict)
        name = d.pop("name")

        description = d.pop("description", UNSET)

        _purchases = d.pop("purchases", UNSET)
        purchases: PolicyAprPurchaseReq | Unset
        if isinstance(_purchases, Unset):
            purchases = UNSET
        else:
            purchases = PolicyAprPurchaseReq.from_dict(_purchases)

        token = d.pop("token", UNSET)

        policy_apr_update_req = cls(
            name=name,
            description=description,
            purchases=purchases,
            token=token,
        )

        policy_apr_update_req.additional_properties = d
        return policy_apr_update_req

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
