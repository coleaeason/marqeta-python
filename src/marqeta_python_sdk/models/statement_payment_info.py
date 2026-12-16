from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.statement_payment_warning import StatementPaymentWarning


T = TypeVar("T", bound="StatementPaymentInfo")


@_attrs_define
class StatementPaymentInfo:
    """Contains information on a statement payment.

    Attributes:
        created_time (datetime.datetime | Unset): Date and time when the statement payment information was created on
            Marqeta's credit platform, in UTC.
        minimum_payment_due (float | Unset): Minimum payment amount for the current statement period, based on the
            associated credit product settings.
        new_statement_balance (float | Unset): Balance on the credit account when the statement period ended.
        payment_cutoff_date (datetime.datetime | Unset): Last day a payment can be made before interest and fees are
            charged to the account.
        payment_due_date (datetime.datetime | Unset): Payment due date, based on the credit account settings.
        statement_summary_token (UUID | Unset): Unique identifier of the statement summary.
        three_year_savings (float | Unset): Savings amount if the balance is paid off in three years versus only making
            minimum payments.
        token (UUID | Unset): Unique identifier of the statement payment.
        warnings (list[StatementPaymentWarning] | Unset): One or more payoff warnings.
    """

    created_time: datetime.datetime | Unset = UNSET
    minimum_payment_due: float | Unset = UNSET
    new_statement_balance: float | Unset = UNSET
    payment_cutoff_date: datetime.datetime | Unset = UNSET
    payment_due_date: datetime.datetime | Unset = UNSET
    statement_summary_token: UUID | Unset = UNSET
    three_year_savings: float | Unset = UNSET
    token: UUID | Unset = UNSET
    warnings: list[StatementPaymentWarning] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        created_time: str | Unset = UNSET
        if not isinstance(self.created_time, Unset):
            created_time = self.created_time.isoformat()

        minimum_payment_due = self.minimum_payment_due

        new_statement_balance = self.new_statement_balance

        payment_cutoff_date: str | Unset = UNSET
        if not isinstance(self.payment_cutoff_date, Unset):
            payment_cutoff_date = self.payment_cutoff_date.isoformat()

        payment_due_date: str | Unset = UNSET
        if not isinstance(self.payment_due_date, Unset):
            payment_due_date = self.payment_due_date.isoformat()

        statement_summary_token: str | Unset = UNSET
        if not isinstance(self.statement_summary_token, Unset):
            statement_summary_token = str(self.statement_summary_token)

        three_year_savings = self.three_year_savings

        token: str | Unset = UNSET
        if not isinstance(self.token, Unset):
            token = str(self.token)

        warnings: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.warnings, Unset):
            warnings = []
            for warnings_item_data in self.warnings:
                warnings_item = warnings_item_data.to_dict()
                warnings.append(warnings_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if created_time is not UNSET:
            field_dict["created_time"] = created_time
        if minimum_payment_due is not UNSET:
            field_dict["minimum_payment_due"] = minimum_payment_due
        if new_statement_balance is not UNSET:
            field_dict["new_statement_balance"] = new_statement_balance
        if payment_cutoff_date is not UNSET:
            field_dict["payment_cutoff_date"] = payment_cutoff_date
        if payment_due_date is not UNSET:
            field_dict["payment_due_date"] = payment_due_date
        if statement_summary_token is not UNSET:
            field_dict["statement_summary_token"] = statement_summary_token
        if three_year_savings is not UNSET:
            field_dict["three_year_savings"] = three_year_savings
        if token is not UNSET:
            field_dict["token"] = token
        if warnings is not UNSET:
            field_dict["warnings"] = warnings

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.statement_payment_warning import StatementPaymentWarning

        d = dict(src_dict)
        _created_time = d.pop("created_time", UNSET)
        created_time: datetime.datetime | Unset
        if isinstance(_created_time, Unset):
            created_time = UNSET
        else:
            created_time = datetime.datetime.fromisoformat(_created_time)

        minimum_payment_due = d.pop("minimum_payment_due", UNSET)

        new_statement_balance = d.pop("new_statement_balance", UNSET)

        _payment_cutoff_date = d.pop("payment_cutoff_date", UNSET)
        payment_cutoff_date: datetime.datetime | Unset
        if isinstance(_payment_cutoff_date, Unset):
            payment_cutoff_date = UNSET
        else:
            payment_cutoff_date = datetime.datetime.fromisoformat(_payment_cutoff_date)

        _payment_due_date = d.pop("payment_due_date", UNSET)
        payment_due_date: datetime.datetime | Unset
        if isinstance(_payment_due_date, Unset):
            payment_due_date = UNSET
        else:
            payment_due_date = datetime.datetime.fromisoformat(_payment_due_date)

        _statement_summary_token = d.pop("statement_summary_token", UNSET)
        statement_summary_token: UUID | Unset
        if isinstance(_statement_summary_token, Unset):
            statement_summary_token = UNSET
        else:
            statement_summary_token = UUID(_statement_summary_token)

        three_year_savings = d.pop("three_year_savings", UNSET)

        _token = d.pop("token", UNSET)
        token: UUID | Unset
        if isinstance(_token, Unset):
            token = UNSET
        else:
            token = UUID(_token)

        _warnings = d.pop("warnings", UNSET)
        warnings: list[StatementPaymentWarning] | Unset = UNSET
        if _warnings is not UNSET:
            warnings = []
            for warnings_item_data in _warnings:
                warnings_item = StatementPaymentWarning.from_dict(warnings_item_data)

                warnings.append(warnings_item)

        statement_payment_info = cls(
            created_time=created_time,
            minimum_payment_due=minimum_payment_due,
            new_statement_balance=new_statement_balance,
            payment_cutoff_date=payment_cutoff_date,
            payment_due_date=payment_due_date,
            statement_summary_token=statement_summary_token,
            three_year_savings=three_year_savings,
            token=token,
            warnings=warnings,
        )

        statement_payment_info.additional_properties = d
        return statement_payment_info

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
