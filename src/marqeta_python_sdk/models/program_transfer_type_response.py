from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ProgramTransferTypeResponse")


@_attrs_define
class ProgramTransferTypeResponse:
    """
    Attributes:
        program_funding_source_token (str): Unique identifier of the program funding source to which program transfers
            will be credited.
        token (str): Unique identifier of the program transfer type request object.
        created_time (datetime.datetime | Unset): The date and time when the program transfer type object was created,
            in UTC.
        last_modified_time (datetime.datetime | Unset): Date and time when the program transfer type object was last
            modified, in UTC.
        memo (str | Unset): Memo or note describing the program transfer type.
        tags (str | Unset): Comma-delimited list of tags describing the program transfer type.
    """

    program_funding_source_token: str
    token: str
    created_time: datetime.datetime | Unset = UNSET
    last_modified_time: datetime.datetime | Unset = UNSET
    memo: str | Unset = UNSET
    tags: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        program_funding_source_token = self.program_funding_source_token

        token = self.token

        created_time: str | Unset = UNSET
        if not isinstance(self.created_time, Unset):
            created_time = self.created_time.isoformat()

        last_modified_time: str | Unset = UNSET
        if not isinstance(self.last_modified_time, Unset):
            last_modified_time = self.last_modified_time.isoformat()

        memo = self.memo

        tags = self.tags

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "program_funding_source_token": program_funding_source_token,
                "token": token,
            }
        )
        if created_time is not UNSET:
            field_dict["created_time"] = created_time
        if last_modified_time is not UNSET:
            field_dict["last_modified_time"] = last_modified_time
        if memo is not UNSET:
            field_dict["memo"] = memo
        if tags is not UNSET:
            field_dict["tags"] = tags

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        program_funding_source_token = d.pop("program_funding_source_token")

        token = d.pop("token")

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

        memo = d.pop("memo", UNSET)

        tags = d.pop("tags", UNSET)

        program_transfer_type_response = cls(
            program_funding_source_token=program_funding_source_token,
            token=token,
            created_time=created_time,
            last_modified_time=last_modified_time,
            memo=memo,
            tags=tags,
        )

        program_transfer_type_response.additional_properties = d
        return program_transfer_type_response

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
