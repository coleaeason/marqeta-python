from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.fee import Fee


T = TypeVar("T", bound="FeeRefundResponse")


@_attrs_define
class FeeRefundResponse:
    """
    Attributes:
        created_time (datetime.datetime): yyyy-MM-ddTHH:mm:ssZ
        fee (Fee): Contains details about the fee.
        token (str): 36 char max
        transaction_token (str):
        memo (str | Unset):
        original_fee_transaction_token (str | Unset):
        override_amount (float | Unset):
        state (str | Unset):
        tags (str | Unset):
    """

    created_time: datetime.datetime
    fee: Fee
    token: str
    transaction_token: str
    memo: str | Unset = UNSET
    original_fee_transaction_token: str | Unset = UNSET
    override_amount: float | Unset = UNSET
    state: str | Unset = UNSET
    tags: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        created_time = self.created_time.isoformat()

        fee = self.fee.to_dict()

        token = self.token

        transaction_token = self.transaction_token

        memo = self.memo

        original_fee_transaction_token = self.original_fee_transaction_token

        override_amount = self.override_amount

        state = self.state

        tags = self.tags

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "created_time": created_time,
                "fee": fee,
                "token": token,
                "transaction_token": transaction_token,
            }
        )
        if memo is not UNSET:
            field_dict["memo"] = memo
        if original_fee_transaction_token is not UNSET:
            field_dict["original_fee_transaction_token"] = original_fee_transaction_token
        if override_amount is not UNSET:
            field_dict["overrideAmount"] = override_amount
        if state is not UNSET:
            field_dict["state"] = state
        if tags is not UNSET:
            field_dict["tags"] = tags

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.fee import Fee

        d = dict(src_dict)
        created_time = datetime.datetime.fromisoformat(d.pop("created_time"))

        fee = Fee.from_dict(d.pop("fee"))

        token = d.pop("token")

        transaction_token = d.pop("transaction_token")

        memo = d.pop("memo", UNSET)

        original_fee_transaction_token = d.pop("original_fee_transaction_token", UNSET)

        override_amount = d.pop("overrideAmount", UNSET)

        state = d.pop("state", UNSET)

        tags = d.pop("tags", UNSET)

        fee_refund_response = cls(
            created_time=created_time,
            fee=fee,
            token=token,
            transaction_token=transaction_token,
            memo=memo,
            original_fee_transaction_token=original_fee_transaction_token,
            override_amount=override_amount,
            state=state,
            tags=tags,
        )

        fee_refund_response.additional_properties = d
        return fee_refund_response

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
