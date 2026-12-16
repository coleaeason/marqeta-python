from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.policy_product_card_product_level import PolicyProductCardProductLevel

T = TypeVar("T", bound="PolicyProductAddCardProductReq")


@_attrs_define
class PolicyProductAddCardProductReq:
    """Request to add a card product to a credit product policy.

    Attributes:
        card_product_token (str): Unique identifier of the card product to add.
        level (PolicyProductCardProductLevel): Level of the card product.
    """

    card_product_token: str
    level: PolicyProductCardProductLevel
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        card_product_token = self.card_product_token

        level = self.level.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "card_product_token": card_product_token,
                "level": level,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        card_product_token = d.pop("card_product_token")

        level = PolicyProductCardProductLevel(d.pop("level"))

        policy_product_add_card_product_req = cls(
            card_product_token=card_product_token,
            level=level,
        )

        policy_product_add_card_product_req.additional_properties = d
        return policy_product_add_card_product_req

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
