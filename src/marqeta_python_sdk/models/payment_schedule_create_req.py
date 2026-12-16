from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.currency_code import CurrencyCode
from ..models.payment_schedule_amount_category import PaymentScheduleAmountCategory
from ..models.payment_schedule_create_req_ach_sec_code import PaymentScheduleCreateReqAchSecCode
from ..models.payment_schedule_create_req_payment_day import PaymentScheduleCreateReqPaymentDay
from ..models.payment_schedule_frequency import PaymentScheduleFrequency
from ..types import UNSET, Unset

T = TypeVar("T", bound="PaymentScheduleCreateReq")


@_attrs_define
class PaymentScheduleCreateReq:
    """Information to create a payment schedule.

    Attributes:
        amount_category (PaymentScheduleAmountCategory): A category used to determine the actual payment amount.
        currency_code (CurrencyCode): Valid three-digit link:https://www.iso.org/iso-4217-currency-codes.html[ISO 4217
            currency code, window="_blank"].
        frequency (PaymentScheduleFrequency): Defines how often to make a scheduled payment.
        ach_sec_code (PaymentScheduleCreateReqAchSecCode | Unset): ACH Standard Entry Class (SEC) code for this payment
            schedule. Only applies to ACH payments where ACH is managed by Marqeta.
        amount (float | Unset): Amount of the payment.

            Required if `amount_category` is `FIXED`.
        description (str | Unset): Description of the payment schedule.
        next_payment_impact_date (datetime.date | Unset): Date to make a one-time payment.

            Required if frequency is `ONCE`.
        payment_day (PaymentScheduleCreateReqPaymentDay | Unset): Day on which monthly payments are made.

            Required if `frequency` is `MONTHLY`.
        payment_source_token (str | Unset): Unique identifier of the payment source. Required for ACH payments.
        token (str | Unset): Unique identifier of the payment schedule.
    """

    amount_category: PaymentScheduleAmountCategory
    currency_code: CurrencyCode
    frequency: PaymentScheduleFrequency
    ach_sec_code: PaymentScheduleCreateReqAchSecCode | Unset = UNSET
    amount: float | Unset = UNSET
    description: str | Unset = UNSET
    next_payment_impact_date: datetime.date | Unset = UNSET
    payment_day: PaymentScheduleCreateReqPaymentDay | Unset = UNSET
    payment_source_token: str | Unset = UNSET
    token: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        amount_category = self.amount_category.value

        currency_code = self.currency_code.value

        frequency = self.frequency.value

        ach_sec_code: str | Unset = UNSET
        if not isinstance(self.ach_sec_code, Unset):
            ach_sec_code = self.ach_sec_code.value

        amount = self.amount

        description = self.description

        next_payment_impact_date: str | Unset = UNSET
        if not isinstance(self.next_payment_impact_date, Unset):
            next_payment_impact_date = self.next_payment_impact_date.isoformat()

        payment_day: str | Unset = UNSET
        if not isinstance(self.payment_day, Unset):
            payment_day = self.payment_day.value

        payment_source_token = self.payment_source_token

        token = self.token

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "amount_category": amount_category,
                "currency_code": currency_code,
                "frequency": frequency,
            }
        )
        if ach_sec_code is not UNSET:
            field_dict["ach_sec_code"] = ach_sec_code
        if amount is not UNSET:
            field_dict["amount"] = amount
        if description is not UNSET:
            field_dict["description"] = description
        if next_payment_impact_date is not UNSET:
            field_dict["next_payment_impact_date"] = next_payment_impact_date
        if payment_day is not UNSET:
            field_dict["payment_day"] = payment_day
        if payment_source_token is not UNSET:
            field_dict["payment_source_token"] = payment_source_token
        if token is not UNSET:
            field_dict["token"] = token

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        amount_category = PaymentScheduleAmountCategory(d.pop("amount_category"))

        currency_code = CurrencyCode(d.pop("currency_code"))

        frequency = PaymentScheduleFrequency(d.pop("frequency"))

        _ach_sec_code = d.pop("ach_sec_code", UNSET)
        ach_sec_code: PaymentScheduleCreateReqAchSecCode | Unset
        if isinstance(_ach_sec_code, Unset):
            ach_sec_code = UNSET
        else:
            ach_sec_code = PaymentScheduleCreateReqAchSecCode(_ach_sec_code)

        amount = d.pop("amount", UNSET)

        description = d.pop("description", UNSET)

        _next_payment_impact_date = d.pop("next_payment_impact_date", UNSET)
        next_payment_impact_date: datetime.date | Unset
        if isinstance(_next_payment_impact_date, Unset):
            next_payment_impact_date = UNSET
        else:
            next_payment_impact_date = datetime.date.fromisoformat(_next_payment_impact_date)

        _payment_day = d.pop("payment_day", UNSET)
        payment_day: PaymentScheduleCreateReqPaymentDay | Unset
        if isinstance(_payment_day, Unset):
            payment_day = UNSET
        else:
            payment_day = PaymentScheduleCreateReqPaymentDay(_payment_day)

        payment_source_token = d.pop("payment_source_token", UNSET)

        token = d.pop("token", UNSET)

        payment_schedule_create_req = cls(
            amount_category=amount_category,
            currency_code=currency_code,
            frequency=frequency,
            ach_sec_code=ach_sec_code,
            amount=amount,
            description=description,
            next_payment_impact_date=next_payment_impact_date,
            payment_day=payment_day,
            payment_source_token=payment_source_token,
            token=token,
        )

        payment_schedule_create_req.additional_properties = d
        return payment_schedule_create_req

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
