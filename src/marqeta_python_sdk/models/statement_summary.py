from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.cycle_type import CycleType
from ..types import UNSET, Unset

T = TypeVar("T", bound="StatementSummary")


@_attrs_define
class StatementSummary:
    """Contains the summary data for an account's monthly statement.

    Attributes:
        account_token (str): Unique identifier of the credit account on which the statement summary is generated.
        available_credit (float): Amount available to spend on the credit account, as of the statement closing date.
        closing_balance (float): Balance of the credit account when the statement period ended.
        closing_date (datetime.datetime): Date and time when the statement period ended.
        created_time (datetime.datetime): Date and time when the statement summary was created on Marqeta's credit
            platform, in UTC.
        credits_ (float): Total amount of credits received during the statement period.
        cycle_type (CycleType): Type of cycle.

            * `BEGINNING_REVOLVING` - Account is beginning to revolve and just started carrying a balance
            from the previous month.
            * `REVOLVING` - Account is revolving and has been carrying a balance from month to month for more than one
            month.
            * `END_REVOLVING` - Account is no longer revolving and the previous month's balance is paid off.
            * `TRANSACTING` - Account is not revolving and the balance is paid off each month.
        days_in_billing_cycle (int): Number of days in the billing cycle, also known as the statement period.
        fees (float): Total amount of fees charged during the statement period.
            Does not include periodic fees.
        interest (float): Total amount of interest charged during the statement period.
        opening_balance (float): Balance of the credit account when the statement period began.
        opening_date (datetime.datetime): Date and time when the statement period began.
        past_due_amount (float): Total amount of the payment required to make the account current.
        payments (float): Total amount of payments made during the statement period.
        purchases (float): Total amount of purchases made during the statement period.
        token (UUID): Unique identifier of the statement summary.
        credit_limit (float | Unset): Maximum balance the credit account can carry, as of the statement closing date.
        min_payment_due (float | Unset): Minimum payment that is due.
        payment_due_date (datetime.datetime | Unset): Date when the payment was due for this statement period.
        program_migration_time (datetime.datetime | Unset): Date and time when the statement summary was migrated to
            Marqeta's credit platform, in UTC.

            The value of this field is `null` if it has not been migrated.
        remaining_min_payment_due (float | Unset): Amount of the minimum payment that remains unpaid for the previous
            statement period.
        remaining_statement_balance (float | Unset): Amount of the statement balance that remains unpaid for the
            previous statement period.
        sda_closing_balance (float | Unset): Secured deposit account closing balance for the statement period.
        sda_opening_balance (float | Unset): Secured deposit account opening balance for the statement period.
    """

    account_token: str
    available_credit: float
    closing_balance: float
    closing_date: datetime.datetime
    created_time: datetime.datetime
    credits_: float
    cycle_type: CycleType
    days_in_billing_cycle: int
    fees: float
    interest: float
    opening_balance: float
    opening_date: datetime.datetime
    past_due_amount: float
    payments: float
    purchases: float
    token: UUID
    credit_limit: float | Unset = UNSET
    min_payment_due: float | Unset = UNSET
    payment_due_date: datetime.datetime | Unset = UNSET
    program_migration_time: datetime.datetime | Unset = UNSET
    remaining_min_payment_due: float | Unset = UNSET
    remaining_statement_balance: float | Unset = UNSET
    sda_closing_balance: float | Unset = UNSET
    sda_opening_balance: float | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        account_token = self.account_token

        available_credit = self.available_credit

        closing_balance = self.closing_balance

        closing_date = self.closing_date.isoformat()

        created_time = self.created_time.isoformat()

        credits_ = self.credits_

        cycle_type = self.cycle_type.value

        days_in_billing_cycle = self.days_in_billing_cycle

        fees = self.fees

        interest = self.interest

        opening_balance = self.opening_balance

        opening_date = self.opening_date.isoformat()

        past_due_amount = self.past_due_amount

        payments = self.payments

        purchases = self.purchases

        token = str(self.token)

        credit_limit = self.credit_limit

        min_payment_due = self.min_payment_due

        payment_due_date: str | Unset = UNSET
        if not isinstance(self.payment_due_date, Unset):
            payment_due_date = self.payment_due_date.isoformat()

        program_migration_time: str | Unset = UNSET
        if not isinstance(self.program_migration_time, Unset):
            program_migration_time = self.program_migration_time.isoformat()

        remaining_min_payment_due = self.remaining_min_payment_due

        remaining_statement_balance = self.remaining_statement_balance

        sda_closing_balance = self.sda_closing_balance

        sda_opening_balance = self.sda_opening_balance

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "account_token": account_token,
                "available_credit": available_credit,
                "closing_balance": closing_balance,
                "closing_date": closing_date,
                "created_time": created_time,
                "credits": credits_,
                "cycle_type": cycle_type,
                "days_in_billing_cycle": days_in_billing_cycle,
                "fees": fees,
                "interest": interest,
                "opening_balance": opening_balance,
                "opening_date": opening_date,
                "past_due_amount": past_due_amount,
                "payments": payments,
                "purchases": purchases,
                "token": token,
            }
        )
        if credit_limit is not UNSET:
            field_dict["credit_limit"] = credit_limit
        if min_payment_due is not UNSET:
            field_dict["min_payment_due"] = min_payment_due
        if payment_due_date is not UNSET:
            field_dict["payment_due_date"] = payment_due_date
        if program_migration_time is not UNSET:
            field_dict["program_migration_time"] = program_migration_time
        if remaining_min_payment_due is not UNSET:
            field_dict["remaining_min_payment_due"] = remaining_min_payment_due
        if remaining_statement_balance is not UNSET:
            field_dict["remaining_statement_balance"] = remaining_statement_balance
        if sda_closing_balance is not UNSET:
            field_dict["sda_closing_balance"] = sda_closing_balance
        if sda_opening_balance is not UNSET:
            field_dict["sda_opening_balance"] = sda_opening_balance

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        account_token = d.pop("account_token")

        available_credit = d.pop("available_credit")

        closing_balance = d.pop("closing_balance")

        closing_date = datetime.datetime.fromisoformat(d.pop("closing_date"))

        created_time = datetime.datetime.fromisoformat(d.pop("created_time"))

        credits_ = d.pop("credits")

        cycle_type = CycleType(d.pop("cycle_type"))

        days_in_billing_cycle = d.pop("days_in_billing_cycle")

        fees = d.pop("fees")

        interest = d.pop("interest")

        opening_balance = d.pop("opening_balance")

        opening_date = datetime.datetime.fromisoformat(d.pop("opening_date"))

        past_due_amount = d.pop("past_due_amount")

        payments = d.pop("payments")

        purchases = d.pop("purchases")

        token = UUID(d.pop("token"))

        credit_limit = d.pop("credit_limit", UNSET)

        min_payment_due = d.pop("min_payment_due", UNSET)

        _payment_due_date = d.pop("payment_due_date", UNSET)
        payment_due_date: datetime.datetime | Unset
        if isinstance(_payment_due_date, Unset):
            payment_due_date = UNSET
        else:
            payment_due_date = datetime.datetime.fromisoformat(_payment_due_date)

        _program_migration_time = d.pop("program_migration_time", UNSET)
        program_migration_time: datetime.datetime | Unset
        if isinstance(_program_migration_time, Unset):
            program_migration_time = UNSET
        else:
            program_migration_time = datetime.datetime.fromisoformat(_program_migration_time)

        remaining_min_payment_due = d.pop("remaining_min_payment_due", UNSET)

        remaining_statement_balance = d.pop("remaining_statement_balance", UNSET)

        sda_closing_balance = d.pop("sda_closing_balance", UNSET)

        sda_opening_balance = d.pop("sda_opening_balance", UNSET)

        statement_summary = cls(
            account_token=account_token,
            available_credit=available_credit,
            closing_balance=closing_balance,
            closing_date=closing_date,
            created_time=created_time,
            credits_=credits_,
            cycle_type=cycle_type,
            days_in_billing_cycle=days_in_billing_cycle,
            fees=fees,
            interest=interest,
            opening_balance=opening_balance,
            opening_date=opening_date,
            past_due_amount=past_due_amount,
            payments=payments,
            purchases=purchases,
            token=token,
            credit_limit=credit_limit,
            min_payment_due=min_payment_due,
            payment_due_date=payment_due_date,
            program_migration_time=program_migration_time,
            remaining_min_payment_due=remaining_min_payment_due,
            remaining_statement_balance=remaining_statement_balance,
            sda_closing_balance=sda_closing_balance,
            sda_opening_balance=sda_opening_balance,
        )

        statement_summary.additional_properties = d
        return statement_summary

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
