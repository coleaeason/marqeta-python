from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="PeerTransferRequest")


@_attrs_define
class PeerTransferRequest:
    """
    Attributes:
        amount (float):
        currency_code (str):
        memo (str | Unset):
        recipient_business_token (str | Unset): Required if 'recipient_business_token' is null
        recipient_user_token (str | Unset): Required if 'recipient_business_token' is null
        sender_business_token (str | Unset): Required if 'send_user_token' is null
        sender_user_token (str | Unset): Required if 'send_business_token' is null
        tags (str | Unset):
        token (str | Unset):
    """

    amount: float
    currency_code: str
    memo: str | Unset = UNSET
    recipient_business_token: str | Unset = UNSET
    recipient_user_token: str | Unset = UNSET
    sender_business_token: str | Unset = UNSET
    sender_user_token: str | Unset = UNSET
    tags: str | Unset = UNSET
    token: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        amount = self.amount

        currency_code = self.currency_code

        memo = self.memo

        recipient_business_token = self.recipient_business_token

        recipient_user_token = self.recipient_user_token

        sender_business_token = self.sender_business_token

        sender_user_token = self.sender_user_token

        tags = self.tags

        token = self.token

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "amount": amount,
                "currency_code": currency_code,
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
        if token is not UNSET:
            field_dict["token"] = token

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        amount = d.pop("amount")

        currency_code = d.pop("currency_code")

        memo = d.pop("memo", UNSET)

        recipient_business_token = d.pop("recipient_business_token", UNSET)

        recipient_user_token = d.pop("recipient_user_token", UNSET)

        sender_business_token = d.pop("sender_business_token", UNSET)

        sender_user_token = d.pop("sender_user_token", UNSET)

        tags = d.pop("tags", UNSET)

        token = d.pop("token", UNSET)

        peer_transfer_request = cls(
            amount=amount,
            currency_code=currency_code,
            memo=memo,
            recipient_business_token=recipient_business_token,
            recipient_user_token=recipient_user_token,
            sender_business_token=sender_business_token,
            sender_user_token=sender_user_token,
            tags=tags,
            token=token,
        )

        peer_transfer_request.additional_properties = d
        return peer_transfer_request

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
