from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.currency_code import CurrencyCode
from ..models.payment_create_req_ach_sec_code import PaymentCreateReqAchSecCode
from ..models.payment_create_req_method import PaymentCreateReqMethod
from ..types import UNSET, Unset

T = TypeVar("T", bound="PaymentCreateReq")


@_attrs_define
class PaymentCreateReq:
    """Object that is created when a user pays a portion or all of their statement balance.

    Applies to immediate payments only.
    Once the value is set to `ACTIVE`, it cannot be edited or deleted.

        Attributes:
            amount (float): Amount of the payment.
            currency_code (CurrencyCode): Valid three-digit link:https://www.iso.org/iso-4217-currency-codes.html[ISO 4217
                currency code, window="_blank"].
            description (str): Description of the payment.
            method (PaymentCreateReqMethod): Method of payment.
            ach_sec_code (PaymentCreateReqAchSecCode | Unset): ACH Standard Entry Class (SEC) code for this payment. Only
                applies to ACH payments where ACH is managed by Marqeta.
            hold_days (int | Unset): Overrides the configured default number of days for which to hold ACH and check
                payments.
            impact_time (datetime.datetime | Unset): Date and time when the payment impacts the account balance and fee
                calculations.
            metadata (str | Unset): Customer-defined additional information about the payment (for example, a check number).
            payment_source_token (str | Unset): Unique identifier of the payment source. Required for ACH payments.
            token (str | Unset): Unique identifier of the payment.
    """

    amount: float
    currency_code: CurrencyCode
    description: str
    method: PaymentCreateReqMethod
    ach_sec_code: PaymentCreateReqAchSecCode | Unset = UNSET
    hold_days: int | Unset = UNSET
    impact_time: datetime.datetime | Unset = UNSET
    metadata: str | Unset = UNSET
    payment_source_token: str | Unset = UNSET
    token: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        amount = self.amount

        currency_code = self.currency_code.value

        description = self.description

        method = self.method.value

        ach_sec_code: str | Unset = UNSET
        if not isinstance(self.ach_sec_code, Unset):
            ach_sec_code = self.ach_sec_code.value

        hold_days = self.hold_days

        impact_time: str | Unset = UNSET
        if not isinstance(self.impact_time, Unset):
            impact_time = self.impact_time.isoformat()

        metadata = self.metadata

        payment_source_token = self.payment_source_token

        token = self.token

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "amount": amount,
                "currency_code": currency_code,
                "description": description,
                "method": method,
            }
        )
        if ach_sec_code is not UNSET:
            field_dict["ach_sec_code"] = ach_sec_code
        if hold_days is not UNSET:
            field_dict["hold_days"] = hold_days
        if impact_time is not UNSET:
            field_dict["impact_time"] = impact_time
        if metadata is not UNSET:
            field_dict["metadata"] = metadata
        if payment_source_token is not UNSET:
            field_dict["payment_source_token"] = payment_source_token
        if token is not UNSET:
            field_dict["token"] = token

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        amount = d.pop("amount")

        currency_code = CurrencyCode(d.pop("currency_code"))

        description = d.pop("description")

        method = PaymentCreateReqMethod(d.pop("method"))

        _ach_sec_code = d.pop("ach_sec_code", UNSET)
        ach_sec_code: PaymentCreateReqAchSecCode | Unset
        if isinstance(_ach_sec_code, Unset):
            ach_sec_code = UNSET
        else:
            ach_sec_code = PaymentCreateReqAchSecCode(_ach_sec_code)

        hold_days = d.pop("hold_days", UNSET)

        _impact_time = d.pop("impact_time", UNSET)
        impact_time: datetime.datetime | Unset
        if isinstance(_impact_time, Unset):
            impact_time = UNSET
        else:
            impact_time = datetime.datetime.fromisoformat(_impact_time)

        metadata = d.pop("metadata", UNSET)

        payment_source_token = d.pop("payment_source_token", UNSET)

        token = d.pop("token", UNSET)

        payment_create_req = cls(
            amount=amount,
            currency_code=currency_code,
            description=description,
            method=method,
            ach_sec_code=ach_sec_code,
            hold_days=hold_days,
            impact_time=impact_time,
            metadata=metadata,
            payment_source_token=payment_source_token,
            token=token,
        )

        payment_create_req.additional_properties = d
        return payment_create_req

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
