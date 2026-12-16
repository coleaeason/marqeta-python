from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="CurrencyBalance")


@_attrs_define
class CurrencyBalance:
    """
    Attributes:
        available_balance (float | Unset):
        cached_balance (float | Unset):
        credit_balance (float | Unset):
        impacted_amount (float | Unset):
        ledger_balance (float | Unset):
        pending_credits (float | Unset):
    """

    available_balance: float | Unset = UNSET
    cached_balance: float | Unset = UNSET
    credit_balance: float | Unset = UNSET
    impacted_amount: float | Unset = UNSET
    ledger_balance: float | Unset = UNSET
    pending_credits: float | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        available_balance = self.available_balance

        cached_balance = self.cached_balance

        credit_balance = self.credit_balance

        impacted_amount = self.impacted_amount

        ledger_balance = self.ledger_balance

        pending_credits = self.pending_credits

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if available_balance is not UNSET:
            field_dict["available_balance"] = available_balance
        if cached_balance is not UNSET:
            field_dict["cached_balance"] = cached_balance
        if credit_balance is not UNSET:
            field_dict["credit_balance"] = credit_balance
        if impacted_amount is not UNSET:
            field_dict["impacted_amount"] = impacted_amount
        if ledger_balance is not UNSET:
            field_dict["ledger_balance"] = ledger_balance
        if pending_credits is not UNSET:
            field_dict["pending_credits"] = pending_credits

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        available_balance = d.pop("available_balance", UNSET)

        cached_balance = d.pop("cached_balance", UNSET)

        credit_balance = d.pop("credit_balance", UNSET)

        impacted_amount = d.pop("impacted_amount", UNSET)

        ledger_balance = d.pop("ledger_balance", UNSET)

        pending_credits = d.pop("pending_credits", UNSET)

        currency_balance = cls(
            available_balance=available_balance,
            cached_balance=cached_balance,
            credit_balance=credit_balance,
            impacted_amount=impacted_amount,
            ledger_balance=ledger_balance,
            pending_credits=pending_credits,
        )

        currency_balance.additional_properties = d
        return currency_balance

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
