from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="Response")


@_attrs_define
class Response:
    """Response codes and memos for account name verification, address verification, card security verification, and
    transactions.

        Attributes:
            code (str): Four-digit response code for address verification, card security code verification, or transactions.

                For account name verification, the four digits correspond with assertions that the first, middle, last, and full
                name of the cardholder on the Marqeta platform match the data provided by the cardholder.

                * `0` indicates no validation was performed
                * `1` indicates the match was unsuccessful (not matched)
                * `2` indicates the match was partial
                * `3` indicates the match was exact

                For example:

                [cols="2,3,3,3,3"]
                !===
                ! Code ! First Name ! Middle Name ! Last Name ! Full Name

                ! `0000`
                ! Not validated
                ! Not validated
                ! Not validated
                ! Not validated

                ! `1111`
                ! Not matched
                ! Not matched
                ! Not matched
                ! Not matched

                ! `3333`
                ! Exact match
                ! Exact match
                ! Exact match
                ! Exact match

                ! `1232`
                ! Not matched
                ! Partial match
                ! Exact match
                ! Partial match
                !===

                For address verification responses, the code is an assertion by the Marqeta platform as to whether its address
                verification data matches that provided by the cardholder:

                [cols="2,3,3"]
                !===
                ! Code ! Address ! Postal Code

                ! `0000`
                ! Match
                ! Match

                ! `0001`
                ! Match
                ! Not matched

                ! `0100`
                ! Not matched
                ! Match

                ! `0101`
                ! Not matched
                ! Not matched

                ! `0200`
                ! Data not present
                ! Match

                ! `0201`
                ! Data not present
                ! Not matched

                ! `0002`
                ! Match
                ! Data not present

                ! `0102`
                ! Not matched
                ! Data not present

                ! `0303`
                ! Not validated
                ! Not validated
                !===

                For card security verification, the code indicates whether the verification check passed and can have these
                possible values:

                * `0000` – Passed
                * `0001` – Did not pass

                For a transaction, the code describes the outcome of the attempted transaction.
                For the full list of transaction codes, see <</developer-guides/about-transactions#_transaction_response_codes,
                Transaction response codes>>.
            additional_information (str | Unset): Additional information about the transaction, such as velocity control
                details.

                This field is returned in transaction response objects only.
                It is not returned in address verification or card security verification response objects.
            memo (str | Unset): Additional text that describes the response.
    """

    code: str
    additional_information: str | Unset = UNSET
    memo: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        code = self.code

        additional_information = self.additional_information

        memo = self.memo

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "code": code,
            }
        )
        if additional_information is not UNSET:
            field_dict["additional_information"] = additional_information
        if memo is not UNSET:
            field_dict["memo"] = memo

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        code = d.pop("code")

        additional_information = d.pop("additional_information", UNSET)

        memo = d.pop("memo", UNSET)

        response = cls(
            code=code,
            additional_information=additional_information,
            memo=memo,
        )

        response.additional_properties = d
        return response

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
