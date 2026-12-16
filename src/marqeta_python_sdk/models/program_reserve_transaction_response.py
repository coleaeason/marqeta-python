from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.program_reserve_transaction_response_state import ProgramReserveTransactionResponseState
from ..models.program_reserve_transaction_response_type import ProgramReserveTransactionResponseType
from ..types import UNSET, Unset

T = TypeVar("T", bound="ProgramReserveTransactionResponse")


@_attrs_define
class ProgramReserveTransactionResponse:
    """
    Attributes:
        created_time (datetime.datetime): Date and time when the resource was created, in UTC.
        last_modified_time (datetime.datetime): The date and time when the resource was last modified, in UTC.
        amount (float | Unset): Amount of the program reserve account credit or debit.
            Sometimes referred to as a _program funding account_.
        currency_code (str | Unset): Three-digit ISO 4217 currency code.
        is_collateral (bool | Unset):
        memo (str | Unset): Memo or note describing the transaction.
        state (ProgramReserveTransactionResponseState | Unset): Transaction state.
        tags (str | Unset): Comma-delimited list of tags describing the transaction.
        token (str | Unset): The unique identifier of the transaction response.
        transaction_token (str | Unset): Unique identifier of the transaction.
        type_ (ProgramReserveTransactionResponseType | Unset): Transaction type.
    """

    created_time: datetime.datetime
    last_modified_time: datetime.datetime
    amount: float | Unset = UNSET
    currency_code: str | Unset = UNSET
    is_collateral: bool | Unset = UNSET
    memo: str | Unset = UNSET
    state: ProgramReserveTransactionResponseState | Unset = UNSET
    tags: str | Unset = UNSET
    token: str | Unset = UNSET
    transaction_token: str | Unset = UNSET
    type_: ProgramReserveTransactionResponseType | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        created_time = self.created_time.isoformat()

        last_modified_time = self.last_modified_time.isoformat()

        amount = self.amount

        currency_code = self.currency_code

        is_collateral = self.is_collateral

        memo = self.memo

        state: str | Unset = UNSET
        if not isinstance(self.state, Unset):
            state = self.state.value

        tags = self.tags

        token = self.token

        transaction_token = self.transaction_token

        type_: str | Unset = UNSET
        if not isinstance(self.type_, Unset):
            type_ = self.type_.value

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
        if is_collateral is not UNSET:
            field_dict["is_collateral"] = is_collateral
        if memo is not UNSET:
            field_dict["memo"] = memo
        if state is not UNSET:
            field_dict["state"] = state
        if tags is not UNSET:
            field_dict["tags"] = tags
        if token is not UNSET:
            field_dict["token"] = token
        if transaction_token is not UNSET:
            field_dict["transaction_token"] = transaction_token
        if type_ is not UNSET:
            field_dict["type"] = type_

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        created_time = datetime.datetime.fromisoformat(d.pop("created_time"))

        last_modified_time = datetime.datetime.fromisoformat(d.pop("last_modified_time"))

        amount = d.pop("amount", UNSET)

        currency_code = d.pop("currency_code", UNSET)

        is_collateral = d.pop("is_collateral", UNSET)

        memo = d.pop("memo", UNSET)

        _state = d.pop("state", UNSET)
        state: ProgramReserveTransactionResponseState | Unset
        if isinstance(_state, Unset):
            state = UNSET
        else:
            state = ProgramReserveTransactionResponseState(_state)

        tags = d.pop("tags", UNSET)

        token = d.pop("token", UNSET)

        transaction_token = d.pop("transaction_token", UNSET)

        _type_ = d.pop("type", UNSET)
        type_: ProgramReserveTransactionResponseType | Unset
        if isinstance(_type_, Unset):
            type_ = UNSET
        else:
            type_ = ProgramReserveTransactionResponseType(_type_)

        program_reserve_transaction_response = cls(
            created_time=created_time,
            last_modified_time=last_modified_time,
            amount=amount,
            currency_code=currency_code,
            is_collateral=is_collateral,
            memo=memo,
            state=state,
            tags=tags,
            token=token,
            transaction_token=transaction_token,
            type_=type_,
        )

        program_reserve_transaction_response.additional_properties = d
        return program_reserve_transaction_response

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
