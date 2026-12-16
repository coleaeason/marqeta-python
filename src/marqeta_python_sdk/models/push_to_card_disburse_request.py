from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.ptc_soft_descriptor import PTCSoftDescriptor


T = TypeVar("T", bound="PushToCardDisburseRequest")


@_attrs_define
class PushToCardDisburseRequest:
    """
    Attributes:
        amount (float):
        currency_code (str):
        payment_instrument_token (str):
        token (str):
        memo (str | Unset):
        soft_descriptor (PTCSoftDescriptor | Unset):
        tags (str | Unset):
    """

    amount: float
    currency_code: str
    payment_instrument_token: str
    token: str
    memo: str | Unset = UNSET
    soft_descriptor: PTCSoftDescriptor | Unset = UNSET
    tags: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        amount = self.amount

        currency_code = self.currency_code

        payment_instrument_token = self.payment_instrument_token

        token = self.token

        memo = self.memo

        soft_descriptor: dict[str, Any] | Unset = UNSET
        if not isinstance(self.soft_descriptor, Unset):
            soft_descriptor = self.soft_descriptor.to_dict()

        tags = self.tags

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "amount": amount,
                "currency_code": currency_code,
                "payment_instrument_token": payment_instrument_token,
                "token": token,
            }
        )
        if memo is not UNSET:
            field_dict["memo"] = memo
        if soft_descriptor is not UNSET:
            field_dict["soft_descriptor"] = soft_descriptor
        if tags is not UNSET:
            field_dict["tags"] = tags

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.ptc_soft_descriptor import PTCSoftDescriptor

        d = dict(src_dict)
        amount = d.pop("amount")

        currency_code = d.pop("currency_code")

        payment_instrument_token = d.pop("payment_instrument_token")

        token = d.pop("token")

        memo = d.pop("memo", UNSET)

        _soft_descriptor = d.pop("soft_descriptor", UNSET)
        soft_descriptor: PTCSoftDescriptor | Unset
        if isinstance(_soft_descriptor, Unset):
            soft_descriptor = UNSET
        else:
            soft_descriptor = PTCSoftDescriptor.from_dict(_soft_descriptor)

        tags = d.pop("tags", UNSET)

        push_to_card_disburse_request = cls(
            amount=amount,
            currency_code=currency_code,
            payment_instrument_token=payment_instrument_token,
            token=token,
            memo=memo,
            soft_descriptor=soft_descriptor,
            tags=tags,
        )

        push_to_card_disburse_request.additional_properties = d
        return push_to_card_disburse_request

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
