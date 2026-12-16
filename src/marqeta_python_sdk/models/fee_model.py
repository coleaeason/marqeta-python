from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="FeeModel")


@_attrs_define
class FeeModel:
    """Contains attributes that define characteristics of one or more fees.
    This array is returned in the response when it is included in the request.

        Attributes:
            token (str): Unique identifier of the fee.
            memo (str | Unset): Additional text describing the fee.
            override_amount (float | Unset): Dynamic fee amount that overrides the `fee.amount` field value.
            tags (str | Unset): Descriptive metadata about the fee.
    """

    token: str
    memo: str | Unset = UNSET
    override_amount: float | Unset = UNSET
    tags: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        token = self.token

        memo = self.memo

        override_amount = self.override_amount

        tags = self.tags

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "token": token,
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
        d = dict(src_dict)
        token = d.pop("token")

        memo = d.pop("memo", UNSET)

        override_amount = d.pop("overrideAmount", UNSET)

        tags = d.pop("tags", UNSET)

        fee_model = cls(
            token=token,
            memo=memo,
            override_amount=override_amount,
            tags=tags,
        )

        fee_model.additional_properties = d
        return fee_model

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
