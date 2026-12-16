from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.policy_product_card_product_level import PolicyProductCardProductLevel

T = TypeVar("T", bound="PolicyProductCardProductReq")


@_attrs_define
class PolicyProductCardProductReq:
    """Contains information on the card products associated with the credit product policy.

    Attributes:
        level (PolicyProductCardProductLevel): Level of the card product.
        token (str): Unique identifier of the card product.
    """

    level: PolicyProductCardProductLevel
    token: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        level = self.level.value

        token = self.token

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "level": level,
                "token": token,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        level = PolicyProductCardProductLevel(d.pop("level"))

        token = d.pop("token")

        policy_product_card_product_req = cls(
            level=level,
            token=token,
        )

        policy_product_card_product_req.additional_properties = d
        return policy_product_card_product_req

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
