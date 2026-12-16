from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.statement_payment_warning_disclosure import StatementPaymentWarningDisclosure
from ..models.statement_payment_warning_period_type import StatementPaymentWarningPeriodType
from ..models.statement_payment_warning_type import StatementPaymentWarningType
from ..types import UNSET, Unset

T = TypeVar("T", bound="StatementPaymentWarning")


@_attrs_define
class StatementPaymentWarning:
    """Contains information on statement payment warnings.

    Attributes:
        disclosure (StatementPaymentWarningDisclosure | Unset): Statement disclosure in the case of negative or no
            amortization, or no lifetime repayment for the minimum payment warning type.

            * `NEGATIVE_OR_NO_AMORTIZATION` - Occurs when the interest amount is higher than the minimum payment; results in
            the outstanding balance remaining in perpetuity.
            * `NO_LIFETIME_REPAYMENT` - Occurs when the interest amount is just below the minimum payment; results in the
            outstanding balance taking longer than a lifetime to pay off.
        interest_paid (float | Unset): For the minimum payment warning type, this value represents the total amount of
            interest to pay off the statement balance if only making the minimum payment each month.

            For the 3 Year warning type, this value represents the total amount of interest if paying off the statement
            balance in three years.
        monthly_payment (float | Unset): For the minimum payment warning type, this value is 0.

            For the 3 Year warning type, this value represents the fixed monthly payment amount required to pay off the
            statement balance in three years.
        pay_off_period (int | Unset): For the minimum payment warning type, this value represents the number of periods
            required to pay off the statement balance.

            For the 3 Year warning type, this value is 36 (months).
        period_type (StatementPaymentWarningPeriodType | Unset): Time unit of the pay off period.
        total_paid (float | Unset): For the minimum payment warning type, this value represents the total amount of
            principal and interest to pay off the statement balance if only making the minimum payment each month.

            For the 3 Year warning type, this value represents the total amount of principal and interest if paying off the
            statement balance in three years.
        type_ (StatementPaymentWarningType | Unset): Type of statement warning.

            * `MIN_PAYMENT` - Displays the total estimated payment amount and how long it would take to pay off the
            statement balance if only making minimum payments.
            * `3_YEAR` - Displays the monthly payment amount and total estimated payment amount if paying off the statement
            balance in three years.
    """

    disclosure: StatementPaymentWarningDisclosure | Unset = UNSET
    interest_paid: float | Unset = UNSET
    monthly_payment: float | Unset = UNSET
    pay_off_period: int | Unset = UNSET
    period_type: StatementPaymentWarningPeriodType | Unset = UNSET
    total_paid: float | Unset = UNSET
    type_: StatementPaymentWarningType | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        disclosure: str | Unset = UNSET
        if not isinstance(self.disclosure, Unset):
            disclosure = self.disclosure.value

        interest_paid = self.interest_paid

        monthly_payment = self.monthly_payment

        pay_off_period = self.pay_off_period

        period_type: str | Unset = UNSET
        if not isinstance(self.period_type, Unset):
            period_type = self.period_type.value

        total_paid = self.total_paid

        type_: str | Unset = UNSET
        if not isinstance(self.type_, Unset):
            type_ = self.type_.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if disclosure is not UNSET:
            field_dict["disclosure"] = disclosure
        if interest_paid is not UNSET:
            field_dict["interest_paid"] = interest_paid
        if monthly_payment is not UNSET:
            field_dict["monthly_payment"] = monthly_payment
        if pay_off_period is not UNSET:
            field_dict["pay_off_period"] = pay_off_period
        if period_type is not UNSET:
            field_dict["period_type"] = period_type
        if total_paid is not UNSET:
            field_dict["total_paid"] = total_paid
        if type_ is not UNSET:
            field_dict["type"] = type_

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _disclosure = d.pop("disclosure", UNSET)
        disclosure: StatementPaymentWarningDisclosure | Unset
        if isinstance(_disclosure, Unset):
            disclosure = UNSET
        else:
            disclosure = StatementPaymentWarningDisclosure(_disclosure)

        interest_paid = d.pop("interest_paid", UNSET)

        monthly_payment = d.pop("monthly_payment", UNSET)

        pay_off_period = d.pop("pay_off_period", UNSET)

        _period_type = d.pop("period_type", UNSET)
        period_type: StatementPaymentWarningPeriodType | Unset
        if isinstance(_period_type, Unset):
            period_type = UNSET
        else:
            period_type = StatementPaymentWarningPeriodType(_period_type)

        total_paid = d.pop("total_paid", UNSET)

        _type_ = d.pop("type", UNSET)
        type_: StatementPaymentWarningType | Unset
        if isinstance(_type_, Unset):
            type_ = UNSET
        else:
            type_ = StatementPaymentWarningType(_type_)

        statement_payment_warning = cls(
            disclosure=disclosure,
            interest_paid=interest_paid,
            monthly_payment=monthly_payment,
            pay_off_period=pay_off_period,
            period_type=period_type,
            total_paid=total_paid,
            type_=type_,
        )

        statement_payment_warning.additional_properties = d
        return statement_payment_warning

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
