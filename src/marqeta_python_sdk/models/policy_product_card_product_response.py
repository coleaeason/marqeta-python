from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.policy_product_card_product_level import PolicyProductCardProductLevel
from ..models.policy_product_card_product_response_network import PolicyProductCardProductResponseNetwork
from ..types import UNSET, Unset

T = TypeVar("T", bound="PolicyProductCardProductResponse")


@_attrs_define
class PolicyProductCardProductResponse:
    """Contains information on the card products associated with the credit product policy.

    Attributes:
        level (PolicyProductCardProductLevel | Unset): Level of the card product.
        network (PolicyProductCardProductResponseNetwork | Unset): Name of the card network.
        token (str | Unset): Unique identifier of the card product.
    """

    level: PolicyProductCardProductLevel | Unset = UNSET
    network: PolicyProductCardProductResponseNetwork | Unset = UNSET
    token: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        level: str | Unset = UNSET
        if not isinstance(self.level, Unset):
            level = self.level.value

        network: str | Unset = UNSET
        if not isinstance(self.network, Unset):
            network = self.network.value

        token = self.token

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if level is not UNSET:
            field_dict["level"] = level
        if network is not UNSET:
            field_dict["network"] = network
        if token is not UNSET:
            field_dict["token"] = token

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _level = d.pop("level", UNSET)
        level: PolicyProductCardProductLevel | Unset
        if isinstance(_level, Unset):
            level = UNSET
        else:
            level = PolicyProductCardProductLevel(_level)

        _network = d.pop("network", UNSET)
        network: PolicyProductCardProductResponseNetwork | Unset
        if isinstance(_network, Unset):
            network = UNSET
        else:
            network = PolicyProductCardProductResponseNetwork(_network)

        token = d.pop("token", UNSET)

        policy_product_card_product_response = cls(
            level=level,
            network=network,
            token=token,
        )

        policy_product_card_product_response.additional_properties = d
        return policy_product_card_product_response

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
