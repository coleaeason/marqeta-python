from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.cardholder_note_request_model_created_by_user_role import CardholderNoteRequestModelCreatedByUserRole
from ..types import UNSET, Unset

T = TypeVar("T", bound="CardholderNoteRequestModel")


@_attrs_define
class CardholderNoteRequestModel:
    """
    Attributes:
        created_by (str):
        description (str):
        created_by_user_role (CardholderNoteRequestModelCreatedByUserRole | Unset):
        private (bool | Unset):  Default: False.
        token (str | Unset):
    """

    created_by: str
    description: str
    created_by_user_role: CardholderNoteRequestModelCreatedByUserRole | Unset = UNSET
    private: bool | Unset = False
    token: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        created_by = self.created_by

        description = self.description

        created_by_user_role: str | Unset = UNSET
        if not isinstance(self.created_by_user_role, Unset):
            created_by_user_role = self.created_by_user_role.value

        private = self.private

        token = self.token

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "created_by": created_by,
                "description": description,
            }
        )
        if created_by_user_role is not UNSET:
            field_dict["created_by_user_role"] = created_by_user_role
        if private is not UNSET:
            field_dict["private"] = private
        if token is not UNSET:
            field_dict["token"] = token

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        created_by = d.pop("created_by")

        description = d.pop("description")

        _created_by_user_role = d.pop("created_by_user_role", UNSET)
        created_by_user_role: CardholderNoteRequestModelCreatedByUserRole | Unset
        if isinstance(_created_by_user_role, Unset):
            created_by_user_role = UNSET
        else:
            created_by_user_role = CardholderNoteRequestModelCreatedByUserRole(_created_by_user_role)

        private = d.pop("private", UNSET)

        token = d.pop("token", UNSET)

        cardholder_note_request_model = cls(
            created_by=created_by,
            description=description,
            created_by_user_role=created_by_user_role,
            private=private,
            token=token,
        )

        cardholder_note_request_model.additional_properties = d
        return cardholder_note_request_model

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
