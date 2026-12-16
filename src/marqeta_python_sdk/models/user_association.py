from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="UserAssociation")


@_attrs_define
class UserAssociation:
    """
    Attributes:
        single_inventory_user (bool | Unset):  Default: False.
        single_inventory_user_token (str | Unset):  Default: 'false'.
    """

    single_inventory_user: bool | Unset = False
    single_inventory_user_token: str | Unset = "false"
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        single_inventory_user = self.single_inventory_user

        single_inventory_user_token = self.single_inventory_user_token

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if single_inventory_user is not UNSET:
            field_dict["single_inventory_user"] = single_inventory_user
        if single_inventory_user_token is not UNSET:
            field_dict["single_inventory_user_token"] = single_inventory_user_token

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        single_inventory_user = d.pop("single_inventory_user", UNSET)

        single_inventory_user_token = d.pop("single_inventory_user_token", UNSET)

        user_association = cls(
            single_inventory_user=single_inventory_user,
            single_inventory_user_token=single_inventory_user_token,
        )

        user_association.additional_properties = d
        return user_association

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
