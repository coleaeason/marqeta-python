from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.policy_apr_purchase_req import PolicyAprPurchaseReq


T = TypeVar("T", bound="PolicyAprCreateReq")


@_attrs_define
class PolicyAprCreateReq:
    """Request details for an APR policy.

    Attributes:
        name (str): Name of the APR policy.
        purchases (PolicyAprPurchaseReq): Contains information on the pricing strategy for purchases.
        description (str | Unset): Description of the APR policy.
        token (str | Unset): Unique identifier of the APR policy.
    """

    name: str
    purchases: PolicyAprPurchaseReq
    description: str | Unset = UNSET
    token: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        purchases = self.purchases.to_dict()

        description = self.description

        token = self.token

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "name": name,
                "purchases": purchases,
            }
        )
        if description is not UNSET:
            field_dict["description"] = description
        if token is not UNSET:
            field_dict["token"] = token

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.policy_apr_purchase_req import PolicyAprPurchaseReq

        d = dict(src_dict)
        name = d.pop("name")

        purchases = PolicyAprPurchaseReq.from_dict(d.pop("purchases"))

        description = d.pop("description", UNSET)

        token = d.pop("token", UNSET)

        policy_apr_create_req = cls(
            name=name,
            purchases=purchases,
            description=description,
            token=token,
        )

        policy_apr_create_req.additional_properties = d
        return policy_apr_create_req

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
