from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.currency_code import CurrencyCode

T = TypeVar("T", bound="ProgramFundingResponse")


@_attrs_define
class ProgramFundingResponse:
    """Returns details of a program funding entry.

    Attributes:
        amount (float): Amount of the funding.
        created_time (datetime.datetime): Timestamp when the funding entry was created.
        currency_code (CurrencyCode): Valid three-digit link:https://www.iso.org/iso-4217-currency-codes.html[ISO 4217
            currency code, window="_blank"].
        memo (str): Additional notes for the funding entry.
        post_time (datetime.datetime): Timestamp when the funding entry was posted.
        short_code (str): Unique identifier of the program.
        token (str): Unique identifier of the funding entry.
        updated_time (datetime.datetime): Timestamp when the funding entry was last updated.
    """

    amount: float
    created_time: datetime.datetime
    currency_code: CurrencyCode
    memo: str
    post_time: datetime.datetime
    short_code: str
    token: str
    updated_time: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        amount = self.amount

        created_time = self.created_time.isoformat()

        currency_code = self.currency_code.value

        memo = self.memo

        post_time = self.post_time.isoformat()

        short_code = self.short_code

        token = self.token

        updated_time = self.updated_time.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "amount": amount,
                "created_time": created_time,
                "currency_code": currency_code,
                "memo": memo,
                "post_time": post_time,
                "short_code": short_code,
                "token": token,
                "updated_time": updated_time,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        amount = d.pop("amount")

        created_time = datetime.datetime.fromisoformat(d.pop("created_time"))

        currency_code = CurrencyCode(d.pop("currency_code"))

        memo = d.pop("memo")

        post_time = datetime.datetime.fromisoformat(d.pop("post_time"))

        short_code = d.pop("short_code")

        token = d.pop("token")

        updated_time = datetime.datetime.fromisoformat(d.pop("updated_time"))

        program_funding_response = cls(
            amount=amount,
            created_time=created_time,
            currency_code=currency_code,
            memo=memo,
            post_time=post_time,
            short_code=short_code,
            token=token,
            updated_time=updated_time,
        )

        program_funding_response.additional_properties = d
        return program_funding_response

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
