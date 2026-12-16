from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.currency_code import CurrencyCode
from ..models.payment_schedule_amount_category import PaymentScheduleAmountCategory
from ..models.payment_schedule_frequency import PaymentScheduleFrequency
from ..models.payment_schedule_response_ach_sec_code import PaymentScheduleResponseAchSecCode
from ..models.payment_schedule_response_payment_day import PaymentScheduleResponsePaymentDay
from ..models.payment_schedule_status import PaymentScheduleStatus
from ..types import UNSET, Unset

T = TypeVar("T", bound="PaymentScheduleResponse")


@_attrs_define
class PaymentScheduleResponse:
    """A future one-time or recurring payment schedule.

    Attributes:
        account_token (str): Unique identifier of the credit account on which the payment schedule is made.
        amount_category (PaymentScheduleAmountCategory): A category used to determine the actual payment amount.
        currency_code (CurrencyCode): Valid three-digit link:https://www.iso.org/iso-4217-currency-codes.html[ISO 4217
            currency code, window="_blank"].
        frequency (PaymentScheduleFrequency): Defines how often to make a scheduled payment.
        status (PaymentScheduleStatus): Status of the payment schedule.
        token (str): Unique identifier of the payment schedule.
        ach_sec_code (PaymentScheduleResponseAchSecCode | Unset): ACH Standard Entry Class (SEC) code for this payment
            schedule. Only applies to ACH payments where ACH is managed by Marqeta.
        amount (float | None | Unset): Amount of the payment.

            Returned if the `amount_category` is `FIXED`.
        created_time (datetime.datetime | Unset): Date and time when the payment schedule was created on Marqeta's
            credit platform, in UTC.
        description (str | Unset): Description of the payment schedule.
        next_payment_impact_date (datetime.date | Unset): Date to make a one-time payment.

            Returned if `frequency` is `ONCE`.
        payment_day (PaymentScheduleResponsePaymentDay | Unset): Day on which monthly payments are made.

            Returned if the `frequency` is `MONTHLY`.
        payment_source_token (str | Unset): Unique identifier of a payment source if applicable.
        updated_time (datetime.datetime | Unset): Date and time when the payment schedule was last updated on Marqeta's
            credit platform, in UTC.
    """

    account_token: str
    amount_category: PaymentScheduleAmountCategory
    currency_code: CurrencyCode
    frequency: PaymentScheduleFrequency
    status: PaymentScheduleStatus
    token: str
    ach_sec_code: PaymentScheduleResponseAchSecCode | Unset = UNSET
    amount: float | None | Unset = UNSET
    created_time: datetime.datetime | Unset = UNSET
    description: str | Unset = UNSET
    next_payment_impact_date: datetime.date | Unset = UNSET
    payment_day: PaymentScheduleResponsePaymentDay | Unset = UNSET
    payment_source_token: str | Unset = UNSET
    updated_time: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        account_token = self.account_token

        amount_category = self.amount_category.value

        currency_code = self.currency_code.value

        frequency = self.frequency.value

        status = self.status.value

        token = self.token

        ach_sec_code: str | Unset = UNSET
        if not isinstance(self.ach_sec_code, Unset):
            ach_sec_code = self.ach_sec_code.value

        amount: float | None | Unset
        if isinstance(self.amount, Unset):
            amount = UNSET
        else:
            amount = self.amount

        created_time: str | Unset = UNSET
        if not isinstance(self.created_time, Unset):
            created_time = self.created_time.isoformat()

        description = self.description

        next_payment_impact_date: str | Unset = UNSET
        if not isinstance(self.next_payment_impact_date, Unset):
            next_payment_impact_date = self.next_payment_impact_date.isoformat()

        payment_day: str | Unset = UNSET
        if not isinstance(self.payment_day, Unset):
            payment_day = self.payment_day.value

        payment_source_token = self.payment_source_token

        updated_time: str | Unset = UNSET
        if not isinstance(self.updated_time, Unset):
            updated_time = self.updated_time.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "account_token": account_token,
                "amount_category": amount_category,
                "currency_code": currency_code,
                "frequency": frequency,
                "status": status,
                "token": token,
            }
        )
        if ach_sec_code is not UNSET:
            field_dict["ach_sec_code"] = ach_sec_code
        if amount is not UNSET:
            field_dict["amount"] = amount
        if created_time is not UNSET:
            field_dict["created_time"] = created_time
        if description is not UNSET:
            field_dict["description"] = description
        if next_payment_impact_date is not UNSET:
            field_dict["next_payment_impact_date"] = next_payment_impact_date
        if payment_day is not UNSET:
            field_dict["payment_day"] = payment_day
        if payment_source_token is not UNSET:
            field_dict["payment_source_token"] = payment_source_token
        if updated_time is not UNSET:
            field_dict["updated_time"] = updated_time

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        account_token = d.pop("account_token")

        amount_category = PaymentScheduleAmountCategory(d.pop("amount_category"))

        currency_code = CurrencyCode(d.pop("currency_code"))

        frequency = PaymentScheduleFrequency(d.pop("frequency"))

        status = PaymentScheduleStatus(d.pop("status"))

        token = d.pop("token")

        _ach_sec_code = d.pop("ach_sec_code", UNSET)
        ach_sec_code: PaymentScheduleResponseAchSecCode | Unset
        if isinstance(_ach_sec_code, Unset):
            ach_sec_code = UNSET
        else:
            ach_sec_code = PaymentScheduleResponseAchSecCode(_ach_sec_code)

        def _parse_amount(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        amount = _parse_amount(d.pop("amount", UNSET))

        _created_time = d.pop("created_time", UNSET)
        created_time: datetime.datetime | Unset
        if isinstance(_created_time, Unset):
            created_time = UNSET
        else:
            created_time = datetime.datetime.fromisoformat(_created_time)

        description = d.pop("description", UNSET)

        _next_payment_impact_date = d.pop("next_payment_impact_date", UNSET)
        next_payment_impact_date: datetime.date | Unset
        if isinstance(_next_payment_impact_date, Unset):
            next_payment_impact_date = UNSET
        else:
            next_payment_impact_date = datetime.date.fromisoformat(_next_payment_impact_date)

        _payment_day = d.pop("payment_day", UNSET)
        payment_day: PaymentScheduleResponsePaymentDay | Unset
        if isinstance(_payment_day, Unset):
            payment_day = UNSET
        else:
            payment_day = PaymentScheduleResponsePaymentDay(_payment_day)

        payment_source_token = d.pop("payment_source_token", UNSET)

        _updated_time = d.pop("updated_time", UNSET)
        updated_time: datetime.datetime | Unset
        if isinstance(_updated_time, Unset):
            updated_time = UNSET
        else:
            updated_time = datetime.datetime.fromisoformat(_updated_time)

        payment_schedule_response = cls(
            account_token=account_token,
            amount_category=amount_category,
            currency_code=currency_code,
            frequency=frequency,
            status=status,
            token=token,
            ach_sec_code=ach_sec_code,
            amount=amount,
            created_time=created_time,
            description=description,
            next_payment_impact_date=next_payment_impact_date,
            payment_day=payment_day,
            payment_source_token=payment_source_token,
            updated_time=updated_time,
        )

        payment_schedule_response.additional_properties = d
        return payment_schedule_response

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
