from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="TokenUpdateRequest")


@_attrs_define
class TokenUpdateRequest:
    """
    Attributes:
        exp_date (str):
        active (bool | Unset):  Default: True.
        is_default_account (bool | Unset):  Default: False.
    """

    exp_date: str
    active: bool | Unset = True
    is_default_account: bool | Unset = False
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        exp_date = self.exp_date

        active = self.active

        is_default_account = self.is_default_account

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "exp_date": exp_date,
            }
        )
        if active is not UNSET:
            field_dict["active"] = active
        if is_default_account is not UNSET:
            field_dict["is_default_account"] = is_default_account

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        exp_date = d.pop("exp_date")

        active = d.pop("active", UNSET)

        is_default_account = d.pop("is_default_account", UNSET)

        token_update_request = cls(
            exp_date=exp_date,
            active=active,
            is_default_account=is_default_account,
        )

        token_update_request.additional_properties = d
        return token_update_request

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
