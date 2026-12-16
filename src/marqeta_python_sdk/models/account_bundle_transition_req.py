from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="AccountBundleTransitionReq")


@_attrs_define
class AccountBundleTransitionReq:
    """Information on the credit account bundle transition request.

    Attributes:
        new_bundle_token (str): Unique identifier of the new bundle to transition to.
        token (str | Unset): Unique identifier of the credit account bundle transition.
    """

    new_bundle_token: str
    token: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        new_bundle_token = self.new_bundle_token

        token = self.token

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "new_bundle_token": new_bundle_token,
            }
        )
        if token is not UNSET:
            field_dict["token"] = token

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        new_bundle_token = d.pop("new_bundle_token")

        token = d.pop("token", UNSET)

        account_bundle_transition_req = cls(
            new_bundle_token=new_bundle_token,
            token=token,
        )

        account_bundle_transition_req.additional_properties = d
        return account_bundle_transition_req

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
