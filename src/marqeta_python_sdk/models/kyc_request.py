from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="KycRequest")


@_attrs_define
class KycRequest:
    """
    Attributes:
        business_token (str | Unset): Required if 'user_token' is null
        manual_override (bool | Unset):  Default: False.
        notes (str | Unset):
        reference_id (str | Unset):
        token (str | Unset):
        user_token (str | Unset): Required if 'business_token' is null
    """

    business_token: str | Unset = UNSET
    manual_override: bool | Unset = False
    notes: str | Unset = UNSET
    reference_id: str | Unset = UNSET
    token: str | Unset = UNSET
    user_token: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        business_token = self.business_token

        manual_override = self.manual_override

        notes = self.notes

        reference_id = self.reference_id

        token = self.token

        user_token = self.user_token

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if business_token is not UNSET:
            field_dict["business_token"] = business_token
        if manual_override is not UNSET:
            field_dict["manual_override"] = manual_override
        if notes is not UNSET:
            field_dict["notes"] = notes
        if reference_id is not UNSET:
            field_dict["reference_id"] = reference_id
        if token is not UNSET:
            field_dict["token"] = token
        if user_token is not UNSET:
            field_dict["user_token"] = user_token

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        business_token = d.pop("business_token", UNSET)

        manual_override = d.pop("manual_override", UNSET)

        notes = d.pop("notes", UNSET)

        reference_id = d.pop("reference_id", UNSET)

        token = d.pop("token", UNSET)

        user_token = d.pop("user_token", UNSET)

        kyc_request = cls(
            business_token=business_token,
            manual_override=manual_override,
            notes=notes,
            reference_id=reference_id,
            token=token,
            user_token=user_token,
        )

        kyc_request.additional_properties = d
        return kyc_request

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
