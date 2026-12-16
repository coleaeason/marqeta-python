from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.cardholder_balance_balances import CardholderBalanceBalances


T = TypeVar("T", bound="CardholderBalance")


@_attrs_define
class CardholderBalance:
    """Returns general purpose account (GPA) balances for a user or business.

    Attributes:
        available_balance (float): Ledger balance minus any authorized transactions that have not yet cleared.
            Also known as the cardholder's purchasing power.
            When using JIT Funding, this balance is usually equal to $0.00.
        balances (CardholderBalanceBalances): Contains GPA balance information, organized by currency code.
        credit_balance (float): Not currently in use.
        currency_code (str): Three-digit ISO 4217 currency code.
        last_updated_time (datetime.datetime): Date and time when the resource was last updated, in UTC.
        ledger_balance (float): When using standard funding: The funds that are available to spend immediately,
            including funds from any authorized transactions that have not yet cleared.
            When using Just-in-Time (JIT) Funding: Authorized funds that are currently on hold, but not yet cleared.
        pending_credits (float): ACH loads that have been accepted, but for which the funding time has not yet elapsed.
        cached_balance (float | Unset): Not currently in use.
        impacted_amount (float | Unset): Balance change based on the amount of the transaction.
    """

    available_balance: float
    balances: CardholderBalanceBalances
    credit_balance: float
    currency_code: str
    last_updated_time: datetime.datetime
    ledger_balance: float
    pending_credits: float
    cached_balance: float | Unset = UNSET
    impacted_amount: float | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        available_balance = self.available_balance

        balances = self.balances.to_dict()

        credit_balance = self.credit_balance

        currency_code = self.currency_code

        last_updated_time = self.last_updated_time.isoformat()

        ledger_balance = self.ledger_balance

        pending_credits = self.pending_credits

        cached_balance = self.cached_balance

        impacted_amount = self.impacted_amount

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "available_balance": available_balance,
                "balances": balances,
                "credit_balance": credit_balance,
                "currency_code": currency_code,
                "last_updated_time": last_updated_time,
                "ledger_balance": ledger_balance,
                "pending_credits": pending_credits,
            }
        )
        if cached_balance is not UNSET:
            field_dict["cached_balance"] = cached_balance
        if impacted_amount is not UNSET:
            field_dict["impacted_amount"] = impacted_amount

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.cardholder_balance_balances import CardholderBalanceBalances

        d = dict(src_dict)
        available_balance = d.pop("available_balance")

        balances = CardholderBalanceBalances.from_dict(d.pop("balances"))

        credit_balance = d.pop("credit_balance")

        currency_code = d.pop("currency_code")

        last_updated_time = datetime.datetime.fromisoformat(d.pop("last_updated_time"))

        ledger_balance = d.pop("ledger_balance")

        pending_credits = d.pop("pending_credits")

        cached_balance = d.pop("cached_balance", UNSET)

        impacted_amount = d.pop("impacted_amount", UNSET)

        cardholder_balance = cls(
            available_balance=available_balance,
            balances=balances,
            credit_balance=credit_balance,
            currency_code=currency_code,
            last_updated_time=last_updated_time,
            ledger_balance=ledger_balance,
            pending_credits=pending_credits,
            cached_balance=cached_balance,
            impacted_amount=impacted_amount,
        )

        cardholder_balance.additional_properties = d
        return cardholder_balance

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
