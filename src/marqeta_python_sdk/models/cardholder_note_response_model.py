from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.cardholder_note_response_model_created_by_user_role import CardholderNoteResponseModelCreatedByUserRole
from ..types import UNSET, Unset

T = TypeVar("T", bound="CardholderNoteResponseModel")


@_attrs_define
class CardholderNoteResponseModel:
    """
    Attributes:
        created_by (str):
        description (str):
        created_by_user_role (CardholderNoteResponseModelCreatedByUserRole | Unset):
        created_time (datetime.datetime | Unset):
        last_modified_time (datetime.datetime | Unset):
        private (bool | Unset):  Default: False.
        token (str | Unset):
    """

    created_by: str
    description: str
    created_by_user_role: CardholderNoteResponseModelCreatedByUserRole | Unset = UNSET
    created_time: datetime.datetime | Unset = UNSET
    last_modified_time: datetime.datetime | Unset = UNSET
    private: bool | Unset = False
    token: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        created_by = self.created_by

        description = self.description

        created_by_user_role: str | Unset = UNSET
        if not isinstance(self.created_by_user_role, Unset):
            created_by_user_role = self.created_by_user_role.value

        created_time: str | Unset = UNSET
        if not isinstance(self.created_time, Unset):
            created_time = self.created_time.isoformat()

        last_modified_time: str | Unset = UNSET
        if not isinstance(self.last_modified_time, Unset):
            last_modified_time = self.last_modified_time.isoformat()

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
        if created_time is not UNSET:
            field_dict["created_time"] = created_time
        if last_modified_time is not UNSET:
            field_dict["last_modified_time"] = last_modified_time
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
        created_by_user_role: CardholderNoteResponseModelCreatedByUserRole | Unset
        if isinstance(_created_by_user_role, Unset):
            created_by_user_role = UNSET
        else:
            created_by_user_role = CardholderNoteResponseModelCreatedByUserRole(_created_by_user_role)

        _created_time = d.pop("created_time", UNSET)
        created_time: datetime.datetime | Unset
        if isinstance(_created_time, Unset):
            created_time = UNSET
        else:
            created_time = datetime.datetime.fromisoformat(_created_time)

        _last_modified_time = d.pop("last_modified_time", UNSET)
        last_modified_time: datetime.datetime | Unset
        if isinstance(_last_modified_time, Unset):
            last_modified_time = UNSET
        else:
            last_modified_time = datetime.datetime.fromisoformat(_last_modified_time)

        private = d.pop("private", UNSET)

        token = d.pop("token", UNSET)

        cardholder_note_response_model = cls(
            created_by=created_by,
            description=description,
            created_by_user_role=created_by_user_role,
            created_time=created_time,
            last_modified_time=last_modified_time,
            private=private,
            token=token,
        )

        cardholder_note_response_model.additional_properties = d
        return cardholder_note_response_model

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
