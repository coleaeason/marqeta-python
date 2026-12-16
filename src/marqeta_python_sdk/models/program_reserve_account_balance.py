from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.program_reserve_account_balance_balances import ProgramReserveAccountBalanceBalances


T = TypeVar("T", bound="ProgramReserveAccountBalance")


@_attrs_define
class ProgramReserveAccountBalance:
    """
    Attributes:
        available_balance (float | Unset): Ledger balance, minus any authorized transactions that have not yet cleared.
            When using JIT Funding, this balance is usually equal to $0.00.
        balances (ProgramReserveAccountBalanceBalances | Unset): Contains program reserve account balance information,
            organized by currency code.
            Sometimes referred to as a _program funding account_.
        credit_balance (float | Unset): Not currently in use.
        currency_code (str | Unset): Three-digit ISO 4217 currency code.
        ledger_balance (float | Unset): When using standard funding: The funds that are available to spend immediately,
            including funds from any authorized transactions that have not yet cleared.
            When using Just-in-Time (JIT) Funding: Authorized funds that are currently on hold, but not yet cleared.
        pending_credits (float | Unset): ACH loads that have been accepted, but for which the funding time has not yet
            elapsed.
    """

    available_balance: float | Unset = UNSET
    balances: ProgramReserveAccountBalanceBalances | Unset = UNSET
    credit_balance: float | Unset = UNSET
    currency_code: str | Unset = UNSET
    ledger_balance: float | Unset = UNSET
    pending_credits: float | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        available_balance = self.available_balance

        balances: dict[str, Any] | Unset = UNSET
        if not isinstance(self.balances, Unset):
            balances = self.balances.to_dict()

        credit_balance = self.credit_balance

        currency_code = self.currency_code

        ledger_balance = self.ledger_balance

        pending_credits = self.pending_credits

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if available_balance is not UNSET:
            field_dict["available_balance"] = available_balance
        if balances is not UNSET:
            field_dict["balances"] = balances
        if credit_balance is not UNSET:
            field_dict["credit_balance"] = credit_balance
        if currency_code is not UNSET:
            field_dict["currency_code"] = currency_code
        if ledger_balance is not UNSET:
            field_dict["ledger_balance"] = ledger_balance
        if pending_credits is not UNSET:
            field_dict["pending_credits"] = pending_credits

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.program_reserve_account_balance_balances import ProgramReserveAccountBalanceBalances

        d = dict(src_dict)
        available_balance = d.pop("available_balance", UNSET)

        _balances = d.pop("balances", UNSET)
        balances: ProgramReserveAccountBalanceBalances | Unset
        if isinstance(_balances, Unset):
            balances = UNSET
        else:
            balances = ProgramReserveAccountBalanceBalances.from_dict(_balances)

        credit_balance = d.pop("credit_balance", UNSET)

        currency_code = d.pop("currency_code", UNSET)

        ledger_balance = d.pop("ledger_balance", UNSET)

        pending_credits = d.pop("pending_credits", UNSET)

        program_reserve_account_balance = cls(
            available_balance=available_balance,
            balances=balances,
            credit_balance=credit_balance,
            currency_code=currency_code,
            ledger_balance=ledger_balance,
            pending_credits=pending_credits,
        )

        program_reserve_account_balance.additional_properties = d
        return program_reserve_account_balance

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
