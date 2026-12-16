from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.fee import Fee


T = TypeVar("T", bound="FeeDetail")


@_attrs_define
class FeeDetail:
    """Contains details about a fee.

    Attributes:
        fee (Fee): Contains details about the fee.
        token (str): Unique identifier of the fee.
        transaction_token (str): Unique identifier of the fee transaction.
        memo (str | Unset): Additional text describing the fee.
        override_amount (float | Unset): Dynamic fee amount that overrides the `fee.amount` field value.
        tags (str | Unset): Descriptive metadata about the fee.
    """

    fee: Fee
    token: str
    transaction_token: str
    memo: str | Unset = UNSET
    override_amount: float | Unset = UNSET
    tags: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        fee = self.fee.to_dict()

        token = self.token

        transaction_token = self.transaction_token

        memo = self.memo

        override_amount = self.override_amount

        tags = self.tags

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "fee": fee,
                "token": token,
                "transaction_token": transaction_token,
            }
        )
        if memo is not UNSET:
            field_dict["memo"] = memo
        if override_amount is not UNSET:
            field_dict["overrideAmount"] = override_amount
        if tags is not UNSET:
            field_dict["tags"] = tags

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.fee import Fee

        d = dict(src_dict)
        fee = Fee.from_dict(d.pop("fee"))

        token = d.pop("token")

        transaction_token = d.pop("transaction_token")

        memo = d.pop("memo", UNSET)

        override_amount = d.pop("overrideAmount", UNSET)

        tags = d.pop("tags", UNSET)

        fee_detail = cls(
            fee=fee,
            token=token,
            transaction_token=transaction_token,
            memo=memo,
            override_amount=override_amount,
            tags=tags,
        )

        fee_detail.additional_properties = d
        return fee_detail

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
