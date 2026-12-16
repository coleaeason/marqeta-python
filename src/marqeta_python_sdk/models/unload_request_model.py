from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="UnloadRequestModel")


@_attrs_define
class UnloadRequestModel:
    """
    Attributes:
        amount (float):
        original_order_token (str):
        funding_source_address_token (str | Unset):
        memo (str | Unset):
        tags (str | Unset):
        token (str | Unset):
    """

    amount: float
    original_order_token: str
    funding_source_address_token: str | Unset = UNSET
    memo: str | Unset = UNSET
    tags: str | Unset = UNSET
    token: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        amount = self.amount

        original_order_token = self.original_order_token

        funding_source_address_token = self.funding_source_address_token

        memo = self.memo

        tags = self.tags

        token = self.token

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "amount": amount,
                "original_order_token": original_order_token,
            }
        )
        if funding_source_address_token is not UNSET:
            field_dict["funding_source_address_token"] = funding_source_address_token
        if memo is not UNSET:
            field_dict["memo"] = memo
        if tags is not UNSET:
            field_dict["tags"] = tags
        if token is not UNSET:
            field_dict["token"] = token

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        amount = d.pop("amount")

        original_order_token = d.pop("original_order_token")

        funding_source_address_token = d.pop("funding_source_address_token", UNSET)

        memo = d.pop("memo", UNSET)

        tags = d.pop("tags", UNSET)

        token = d.pop("token", UNSET)

        unload_request_model = cls(
            amount=amount,
            original_order_token=original_order_token,
            funding_source_address_token=funding_source_address_token,
            memo=memo,
            tags=tags,
            token=token,
        )

        unload_request_model.additional_properties = d
        return unload_request_model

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
