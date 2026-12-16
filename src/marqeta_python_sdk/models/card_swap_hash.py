from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="CardSwapHash")


@_attrs_define
class CardSwapHash:
    """Contains identifiers for swapping digital wallet tokens between cards.

    Attributes:
        new_card_token (str): Unique identifier of the new card resource to which the digital wallet tokens are
            assigned.
        previous_card_token (str): Unique identifier of the existing card resource that has digital wallet tokens
            assigned to it.
    """

    new_card_token: str
    previous_card_token: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        new_card_token = self.new_card_token

        previous_card_token = self.previous_card_token

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "new_card_token": new_card_token,
                "previous_card_token": previous_card_token,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        new_card_token = d.pop("new_card_token")

        previous_card_token = d.pop("previous_card_token")

        card_swap_hash = cls(
            new_card_token=new_card_token,
            previous_card_token=previous_card_token,
        )

        card_swap_hash.additional_properties = d
        return card_swap_hash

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
