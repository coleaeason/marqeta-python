from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.statement_file_type import StatementFileType
from ..types import UNSET, Unset

T = TypeVar("T", bound="StatementFile")


@_attrs_define
class StatementFile:
    """Collection of statement files.

    Attributes:
        account_token (str | Unset): Unique identifier of the credit account on which the statement PDF file is
            generated.
        closing_date (datetime.datetime | Unset): Date and time when the statement period ended.
        opening_date (datetime.datetime | Unset): Date and time when the statement period began.
        signed_url (str | Unset): Signed URL to retrieve the statement PDF file.
        statement_summary_token (UUID | Unset): Unique identifier of the statement summary.
        token (str | Unset): Unique identifier of the statement file.
        type_ (StatementFileType | Unset): Type of file.
    """

    account_token: str | Unset = UNSET
    closing_date: datetime.datetime | Unset = UNSET
    opening_date: datetime.datetime | Unset = UNSET
    signed_url: str | Unset = UNSET
    statement_summary_token: UUID | Unset = UNSET
    token: str | Unset = UNSET
    type_: StatementFileType | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        account_token = self.account_token

        closing_date: str | Unset = UNSET
        if not isinstance(self.closing_date, Unset):
            closing_date = self.closing_date.isoformat()

        opening_date: str | Unset = UNSET
        if not isinstance(self.opening_date, Unset):
            opening_date = self.opening_date.isoformat()

        signed_url = self.signed_url

        statement_summary_token: str | Unset = UNSET
        if not isinstance(self.statement_summary_token, Unset):
            statement_summary_token = str(self.statement_summary_token)

        token = self.token

        type_: str | Unset = UNSET
        if not isinstance(self.type_, Unset):
            type_ = self.type_.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if account_token is not UNSET:
            field_dict["account_token"] = account_token
        if closing_date is not UNSET:
            field_dict["closing_date"] = closing_date
        if opening_date is not UNSET:
            field_dict["opening_date"] = opening_date
        if signed_url is not UNSET:
            field_dict["signed_url"] = signed_url
        if statement_summary_token is not UNSET:
            field_dict["statement_summary_token"] = statement_summary_token
        if token is not UNSET:
            field_dict["token"] = token
        if type_ is not UNSET:
            field_dict["type"] = type_

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        account_token = d.pop("account_token", UNSET)

        _closing_date = d.pop("closing_date", UNSET)
        closing_date: datetime.datetime | Unset
        if isinstance(_closing_date, Unset):
            closing_date = UNSET
        else:
            closing_date = datetime.datetime.fromisoformat(_closing_date)

        _opening_date = d.pop("opening_date", UNSET)
        opening_date: datetime.datetime | Unset
        if isinstance(_opening_date, Unset):
            opening_date = UNSET
        else:
            opening_date = datetime.datetime.fromisoformat(_opening_date)

        signed_url = d.pop("signed_url", UNSET)

        _statement_summary_token = d.pop("statement_summary_token", UNSET)
        statement_summary_token: UUID | Unset
        if isinstance(_statement_summary_token, Unset):
            statement_summary_token = UNSET
        else:
            statement_summary_token = UUID(_statement_summary_token)

        token = d.pop("token", UNSET)

        _type_ = d.pop("type", UNSET)
        type_: StatementFileType | Unset
        if isinstance(_type_, Unset):
            type_ = UNSET
        else:
            type_ = StatementFileType(_type_)

        statement_file = cls(
            account_token=account_token,
            closing_date=closing_date,
            opening_date=opening_date,
            signed_url=signed_url,
            statement_summary_token=statement_summary_token,
            token=token,
            type_=type_,
        )

        statement_file.additional_properties = d
        return statement_file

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
