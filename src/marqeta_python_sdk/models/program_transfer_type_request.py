from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ProgramTransferTypeRequest")


@_attrs_define
class ProgramTransferTypeRequest:
    """
    Attributes:
        memo (str): Memo or note describing the program transfer type.
        program_funding_source_token (str): Unique identifier of the program funding source to which program transfers
            will be credited.

            Send a `GET` request to `/fundingsources/program` to retrieve program funding source tokens.
        tags (str | Unset): Comma-delimited list of tags describing the program transfer type.
        token (str | Unset): Unique identifier of the program transfer type.

            If you do not include a token, the system will generate one automatically.
            This token is necessary for use in other API calls, so we recommend that rather than let the system generate
            one, you use a simple string that is easy to remember.
            This value cannot be updated.
    """

    memo: str
    program_funding_source_token: str
    tags: str | Unset = UNSET
    token: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        memo = self.memo

        program_funding_source_token = self.program_funding_source_token

        tags = self.tags

        token = self.token

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "memo": memo,
                "program_funding_source_token": program_funding_source_token,
            }
        )
        if tags is not UNSET:
            field_dict["tags"] = tags
        if token is not UNSET:
            field_dict["token"] = token

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        memo = d.pop("memo")

        program_funding_source_token = d.pop("program_funding_source_token")

        tags = d.pop("tags", UNSET)

        token = d.pop("token", UNSET)

        program_transfer_type_request = cls(
            memo=memo,
            program_funding_source_token=program_funding_source_token,
            tags=tags,
            token=token,
        )

        program_transfer_type_request.additional_properties = d
        return program_transfer_type_request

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
