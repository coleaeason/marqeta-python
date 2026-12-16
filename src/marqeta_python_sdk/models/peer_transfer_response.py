from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="PeerTransferResponse")


@_attrs_define
class PeerTransferResponse:
    """Contains information about an intra-account transfer, including sender and recipient tokens, transfer amount, and
    currency code.

        Attributes:
            amount (float): Amount of the transfer.
            created_time (datetime.datetime):
            currency_code (str): Three-digit ISO 4217 currency code.
            token (str): Unique identifier of the intra-account transfer request.
            memo (str | Unset): Additional descriptive text about the intra-account transfer.
            recipient_business_token (str | Unset): Specifies the business account holder that receives funds.
            recipient_user_token (str | Unset): Specifies the user account holder that receives funds.
            sender_business_token (str | Unset): Specifies the business account holder that sends funds.
            sender_user_token (str | Unset): Specifies the user account holder that sends funds.
            tags (str | Unset): Metadata about the intra-account transfer.
    """

    amount: float
    created_time: datetime.datetime
    currency_code: str
    token: str
    memo: str | Unset = UNSET
    recipient_business_token: str | Unset = UNSET
    recipient_user_token: str | Unset = UNSET
    sender_business_token: str | Unset = UNSET
    sender_user_token: str | Unset = UNSET
    tags: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        amount = self.amount

        created_time = self.created_time.isoformat()

        currency_code = self.currency_code

        token = self.token

        memo = self.memo

        recipient_business_token = self.recipient_business_token

        recipient_user_token = self.recipient_user_token

        sender_business_token = self.sender_business_token

        sender_user_token = self.sender_user_token

        tags = self.tags

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "amount": amount,
                "created_time": created_time,
                "currency_code": currency_code,
                "token": token,
            }
        )
        if memo is not UNSET:
            field_dict["memo"] = memo
        if recipient_business_token is not UNSET:
            field_dict["recipient_business_token"] = recipient_business_token
        if recipient_user_token is not UNSET:
            field_dict["recipient_user_token"] = recipient_user_token
        if sender_business_token is not UNSET:
            field_dict["sender_business_token"] = sender_business_token
        if sender_user_token is not UNSET:
            field_dict["sender_user_token"] = sender_user_token
        if tags is not UNSET:
            field_dict["tags"] = tags

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        amount = d.pop("amount")

        created_time = datetime.datetime.fromisoformat(d.pop("created_time"))

        currency_code = d.pop("currency_code")

        token = d.pop("token")

        memo = d.pop("memo", UNSET)

        recipient_business_token = d.pop("recipient_business_token", UNSET)

        recipient_user_token = d.pop("recipient_user_token", UNSET)

        sender_business_token = d.pop("sender_business_token", UNSET)

        sender_user_token = d.pop("sender_user_token", UNSET)

        tags = d.pop("tags", UNSET)

        peer_transfer_response = cls(
            amount=amount,
            created_time=created_time,
            currency_code=currency_code,
            token=token,
            memo=memo,
            recipient_business_token=recipient_business_token,
            recipient_user_token=recipient_user_token,
            sender_business_token=sender_business_token,
            sender_user_token=sender_user_token,
            tags=tags,
        )

        peer_transfer_response.additional_properties = d
        return peer_transfer_response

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
