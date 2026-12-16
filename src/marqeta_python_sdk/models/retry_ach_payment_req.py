from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="RetryAchPaymentReq")


@_attrs_define
class RetryAchPaymentReq:
    """Request body that can be used to create a new ACHO transfer for a given payment.

    Attributes:
        new_acho_ach_transfer_token (str):
        payment_token (str):
    """

    new_acho_ach_transfer_token: str
    payment_token: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        new_acho_ach_transfer_token = self.new_acho_ach_transfer_token

        payment_token = self.payment_token

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "new_acho_ach_transfer_token": new_acho_ach_transfer_token,
                "payment_token": payment_token,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        new_acho_ach_transfer_token = d.pop("new_acho_ach_transfer_token")

        payment_token = d.pop("payment_token")

        retry_ach_payment_req = cls(
            new_acho_ach_transfer_token=new_acho_ach_transfer_token,
            payment_token=payment_token,
        )

        retry_ach_payment_req.additional_properties = d
        return retry_ach_payment_req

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
