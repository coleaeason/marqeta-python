from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="PushToCardDisbursementResponse")


@_attrs_define
class PushToCardDisbursementResponse:
    """
    Attributes:
        created_time (datetime.datetime): yyyy-MM-ddTHH:mm:ssZ
        last_modified_time (datetime.datetime): yyyy-MM-ddTHH:mm:ssZ
        amount (float | Unset):
        currency_code (str | Unset):
        memo (str | Unset):
        payment_instrument_token (str | Unset):
        status (str | Unset):
        tags (str | Unset):
        token (str | Unset):
    """

    created_time: datetime.datetime
    last_modified_time: datetime.datetime
    amount: float | Unset = UNSET
    currency_code: str | Unset = UNSET
    memo: str | Unset = UNSET
    payment_instrument_token: str | Unset = UNSET
    status: str | Unset = UNSET
    tags: str | Unset = UNSET
    token: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        created_time = self.created_time.isoformat()

        last_modified_time = self.last_modified_time.isoformat()

        amount = self.amount

        currency_code = self.currency_code

        memo = self.memo

        payment_instrument_token = self.payment_instrument_token

        status = self.status

        tags = self.tags

        token = self.token

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "created_time": created_time,
                "last_modified_time": last_modified_time,
            }
        )
        if amount is not UNSET:
            field_dict["amount"] = amount
        if currency_code is not UNSET:
            field_dict["currency_code"] = currency_code
        if memo is not UNSET:
            field_dict["memo"] = memo
        if payment_instrument_token is not UNSET:
            field_dict["payment_instrument_token"] = payment_instrument_token
        if status is not UNSET:
            field_dict["status"] = status
        if tags is not UNSET:
            field_dict["tags"] = tags
        if token is not UNSET:
            field_dict["token"] = token

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        created_time = datetime.datetime.fromisoformat(d.pop("created_time"))

        last_modified_time = datetime.datetime.fromisoformat(d.pop("last_modified_time"))

        amount = d.pop("amount", UNSET)

        currency_code = d.pop("currency_code", UNSET)

        memo = d.pop("memo", UNSET)

        payment_instrument_token = d.pop("payment_instrument_token", UNSET)

        status = d.pop("status", UNSET)

        tags = d.pop("tags", UNSET)

        token = d.pop("token", UNSET)

        push_to_card_disbursement_response = cls(
            created_time=created_time,
            last_modified_time=last_modified_time,
            amount=amount,
            currency_code=currency_code,
            memo=memo,
            payment_instrument_token=payment_instrument_token,
            status=status,
            tags=tags,
            token=token,
        )

        push_to_card_disbursement_response.additional_properties = d
        return push_to_card_disbursement_response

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
