from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.account_transaction_response_status import AccountTransactionResponseStatus
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.account_transaction_response_merchant import AccountTransactionResponseMerchant


T = TypeVar("T", bound="AccountTransactionResponse")


@_attrs_define
class AccountTransactionResponse:
    """Contains information about a transaction.

    Attributes:
        account_token (str): Unique identifier of the credit account associated with the credit card used to make the
            journal entry.
        amount (float): Amount of the transaction.
        status (AccountTransactionResponseStatus): Status of the transaction when it was initially recorded and had an
            impact on the balance: `PENDING`, `POSTED`, `DECLINED`, or `ERROR`.
            This field is immutable and may not represent the current status.
        token (str): Unique identifier of the transaction.
        type_ (str): transaction event type. Example: `authorization.clearing`.
        card_token (str | Unset): Unique identifier of the credit card used to make the journal entry.
        created_time (datetime.datetime | Unset): Date and time when the entry was created on Marqeta's credit platform,
            in UTC.
        impact_time (datetime.datetime | Unset): Date and time when the entry impacts the account balance.

            For purchases, this is the time of the authorization.

            For purchase authorization clearings, this is the time when the transaction is settled.
        merchant (AccountTransactionResponseMerchant | Unset): Merchant information for the transaction.
        user_token (str | Unset): Unique identifier of the credit user.
    """

    account_token: str
    amount: float
    status: AccountTransactionResponseStatus
    token: str
    type_: str
    card_token: str | Unset = UNSET
    created_time: datetime.datetime | Unset = UNSET
    impact_time: datetime.datetime | Unset = UNSET
    merchant: AccountTransactionResponseMerchant | Unset = UNSET
    user_token: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        account_token = self.account_token

        amount = self.amount

        status = self.status.value

        token = self.token

        type_ = self.type_

        card_token = self.card_token

        created_time: str | Unset = UNSET
        if not isinstance(self.created_time, Unset):
            created_time = self.created_time.isoformat()

        impact_time: str | Unset = UNSET
        if not isinstance(self.impact_time, Unset):
            impact_time = self.impact_time.isoformat()

        merchant: dict[str, Any] | Unset = UNSET
        if not isinstance(self.merchant, Unset):
            merchant = self.merchant.to_dict()

        user_token = self.user_token

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "account_token": account_token,
                "amount": amount,
                "status": status,
                "token": token,
                "type": type_,
            }
        )
        if card_token is not UNSET:
            field_dict["card_token"] = card_token
        if created_time is not UNSET:
            field_dict["created_time"] = created_time
        if impact_time is not UNSET:
            field_dict["impact_time"] = impact_time
        if merchant is not UNSET:
            field_dict["merchant"] = merchant
        if user_token is not UNSET:
            field_dict["user_token"] = user_token

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.account_transaction_response_merchant import AccountTransactionResponseMerchant

        d = dict(src_dict)
        account_token = d.pop("account_token")

        amount = d.pop("amount")

        status = AccountTransactionResponseStatus(d.pop("status"))

        token = d.pop("token")

        type_ = d.pop("type")

        card_token = d.pop("card_token", UNSET)

        _created_time = d.pop("created_time", UNSET)
        created_time: datetime.datetime | Unset
        if isinstance(_created_time, Unset):
            created_time = UNSET
        else:
            created_time = datetime.datetime.fromisoformat(_created_time)

        _impact_time = d.pop("impact_time", UNSET)
        impact_time: datetime.datetime | Unset
        if isinstance(_impact_time, Unset):
            impact_time = UNSET
        else:
            impact_time = datetime.datetime.fromisoformat(_impact_time)

        _merchant = d.pop("merchant", UNSET)
        merchant: AccountTransactionResponseMerchant | Unset
        if isinstance(_merchant, Unset):
            merchant = UNSET
        else:
            merchant = AccountTransactionResponseMerchant.from_dict(_merchant)

        user_token = d.pop("user_token", UNSET)

        account_transaction_response = cls(
            account_token=account_token,
            amount=amount,
            status=status,
            token=token,
            type_=type_,
            card_token=card_token,
            created_time=created_time,
            impact_time=impact_time,
            merchant=merchant,
            user_token=user_token,
        )

        account_transaction_response.additional_properties = d
        return account_transaction_response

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
