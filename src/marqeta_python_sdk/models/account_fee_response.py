from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.account_fee_response_channel import AccountFeeResponseChannel
from ..models.account_fee_response_method import AccountFeeResponseMethod
from ..models.account_fee_response_status import AccountFeeResponseStatus
from ..models.account_fee_response_subtype import AccountFeeResponseSubtype
from ..models.account_fee_response_type import AccountFeeResponseType
from ..models.currency_code import CurrencyCode
from ..types import UNSET, Unset

T = TypeVar("T", bound="AccountFeeResponse")


@_attrs_define
class AccountFeeResponse:
    """Contains information returned for account fee.

    Attributes:
        account_token (str): Unique identifier of the credit account on which the fee was made.
        amount (float): Amount of the fee.
        channel (AccountFeeResponseChannel): Indicates how the fee was created.
        currency_code (CurrencyCode): Valid three-digit link:https://www.iso.org/iso-4217-currency-codes.html[ISO 4217
            currency code, window="_blank"].
        description (str): Description of the fee.
        journal_tokens (list[str]):
        method (AccountFeeResponseMethod): The way fee is calculated.
        status (AccountFeeResponseStatus): Status of the fee.
        subtype (AccountFeeResponseSubtype): Subtype of fee.
        token (str): Unique identifier of the fee.
        type_ (AccountFeeResponseType): Type of fee.
        value (float): Value of the fee.
        applied_to_amount (float | None | Unset): The amount to which the fee was applied (applicable only for certain
            fees).
        created_time (datetime.datetime | Unset): Date and time when the account fee was applied, in UTC.
    """

    account_token: str
    amount: float
    channel: AccountFeeResponseChannel
    currency_code: CurrencyCode
    description: str
    journal_tokens: list[str]
    method: AccountFeeResponseMethod
    status: AccountFeeResponseStatus
    subtype: AccountFeeResponseSubtype
    token: str
    type_: AccountFeeResponseType
    value: float
    applied_to_amount: float | None | Unset = UNSET
    created_time: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        account_token = self.account_token

        amount = self.amount

        channel = self.channel.value

        currency_code = self.currency_code.value

        description = self.description

        journal_tokens = self.journal_tokens

        method = self.method.value

        status = self.status.value

        subtype = self.subtype.value

        token = self.token

        type_ = self.type_.value

        value = self.value

        applied_to_amount: float | None | Unset
        if isinstance(self.applied_to_amount, Unset):
            applied_to_amount = UNSET
        else:
            applied_to_amount = self.applied_to_amount

        created_time: str | Unset = UNSET
        if not isinstance(self.created_time, Unset):
            created_time = self.created_time.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "account_token": account_token,
                "amount": amount,
                "channel": channel,
                "currency_code": currency_code,
                "description": description,
                "journal_tokens": journal_tokens,
                "method": method,
                "status": status,
                "subtype": subtype,
                "token": token,
                "type": type_,
                "value": value,
            }
        )
        if applied_to_amount is not UNSET:
            field_dict["applied_to_amount"] = applied_to_amount
        if created_time is not UNSET:
            field_dict["created_time"] = created_time

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        account_token = d.pop("account_token")

        amount = d.pop("amount")

        channel = AccountFeeResponseChannel(d.pop("channel"))

        currency_code = CurrencyCode(d.pop("currency_code"))

        description = d.pop("description")

        journal_tokens = cast(list[str], d.pop("journal_tokens"))

        method = AccountFeeResponseMethod(d.pop("method"))

        status = AccountFeeResponseStatus(d.pop("status"))

        subtype = AccountFeeResponseSubtype(d.pop("subtype"))

        token = d.pop("token")

        type_ = AccountFeeResponseType(d.pop("type"))

        value = d.pop("value")

        def _parse_applied_to_amount(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        applied_to_amount = _parse_applied_to_amount(d.pop("applied_to_amount", UNSET))

        _created_time = d.pop("created_time", UNSET)
        created_time: datetime.datetime | Unset
        if isinstance(_created_time, Unset):
            created_time = UNSET
        else:
            created_time = datetime.datetime.fromisoformat(_created_time)

        account_fee_response = cls(
            account_token=account_token,
            amount=amount,
            channel=channel,
            currency_code=currency_code,
            description=description,
            journal_tokens=journal_tokens,
            method=method,
            status=status,
            subtype=subtype,
            token=token,
            type_=type_,
            value=value,
            applied_to_amount=applied_to_amount,
            created_time=created_time,
        )

        account_fee_response.additional_properties = d
        return account_fee_response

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
