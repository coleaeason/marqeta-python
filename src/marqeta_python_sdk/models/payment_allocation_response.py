from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.payment_allocation_response_bucket import PaymentAllocationResponseBucket

T = TypeVar("T", bound="PaymentAllocationResponse")


@_attrs_define
class PaymentAllocationResponse:
    """Object containing payment allocation information.

    Attributes:
        amount (float): Total amount of the payment allocation.
        bucket (PaymentAllocationResponseBucket): Category to which a portion of the payment is allocated.
    """

    amount: float
    bucket: PaymentAllocationResponseBucket
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        amount = self.amount

        bucket = self.bucket.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "amount": amount,
                "bucket": bucket,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        amount = d.pop("amount")

        bucket = PaymentAllocationResponseBucket(d.pop("bucket"))

        payment_allocation_response = cls(
            amount=amount,
            bucket=bucket,
        )

        payment_allocation_response.additional_properties = d
        return payment_allocation_response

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
