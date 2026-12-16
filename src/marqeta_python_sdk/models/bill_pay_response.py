from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="BillPayResponse")


@_attrs_define
class BillPayResponse:
    """
    Attributes:
        amount (str | Unset):
        biller_token (str | Unset):
        created_time (str | Unset):
        delivery_date (str | Unset):
        last_modified_time (str | Unset):
        payment_token (str | Unset):
        payment_type (str | Unset):
        processing_date (str | Unset):
        status (str | Unset):
        user_token (str | Unset):
    """

    amount: str | Unset = UNSET
    biller_token: str | Unset = UNSET
    created_time: str | Unset = UNSET
    delivery_date: str | Unset = UNSET
    last_modified_time: str | Unset = UNSET
    payment_token: str | Unset = UNSET
    payment_type: str | Unset = UNSET
    processing_date: str | Unset = UNSET
    status: str | Unset = UNSET
    user_token: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        amount = self.amount

        biller_token = self.biller_token

        created_time = self.created_time

        delivery_date = self.delivery_date

        last_modified_time = self.last_modified_time

        payment_token = self.payment_token

        payment_type = self.payment_type

        processing_date = self.processing_date

        status = self.status

        user_token = self.user_token

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if amount is not UNSET:
            field_dict["amount"] = amount
        if biller_token is not UNSET:
            field_dict["biller_token"] = biller_token
        if created_time is not UNSET:
            field_dict["created_time"] = created_time
        if delivery_date is not UNSET:
            field_dict["delivery_date"] = delivery_date
        if last_modified_time is not UNSET:
            field_dict["last_modified_time"] = last_modified_time
        if payment_token is not UNSET:
            field_dict["payment_token"] = payment_token
        if payment_type is not UNSET:
            field_dict["payment_type"] = payment_type
        if processing_date is not UNSET:
            field_dict["processing_date"] = processing_date
        if status is not UNSET:
            field_dict["status"] = status
        if user_token is not UNSET:
            field_dict["user_token"] = user_token

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        amount = d.pop("amount", UNSET)

        biller_token = d.pop("biller_token", UNSET)

        created_time = d.pop("created_time", UNSET)

        delivery_date = d.pop("delivery_date", UNSET)

        last_modified_time = d.pop("last_modified_time", UNSET)

        payment_token = d.pop("payment_token", UNSET)

        payment_type = d.pop("payment_type", UNSET)

        processing_date = d.pop("processing_date", UNSET)

        status = d.pop("status", UNSET)

        user_token = d.pop("user_token", UNSET)

        bill_pay_response = cls(
            amount=amount,
            biller_token=biller_token,
            created_time=created_time,
            delivery_date=delivery_date,
            last_modified_time=last_modified_time,
            payment_token=payment_token,
            payment_type=payment_type,
            processing_date=processing_date,
            status=status,
            user_token=user_token,
        )

        bill_pay_response.additional_properties = d
        return bill_pay_response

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
