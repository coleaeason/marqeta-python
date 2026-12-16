from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="DigitalWalletTokenHash")


@_attrs_define
class DigitalWalletTokenHash:
    """Contains identifiers of the digital wallet token resource and the card resource.

    Attributes:
        token (str): Unique identifier of the digital wallet token resource.
        card_token (str | Unset): Unique identifier of the card resource to use for the provisioning request.
    """

    token: str
    card_token: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        token = self.token

        card_token = self.card_token

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "token": token,
            }
        )
        if card_token is not UNSET:
            field_dict["card_token"] = card_token

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        token = d.pop("token")

        card_token = d.pop("card_token", UNSET)

        digital_wallet_token_hash = cls(
            token=token,
            card_token=card_token,
        )

        digital_wallet_token_hash.additional_properties = d
        return digital_wallet_token_hash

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
