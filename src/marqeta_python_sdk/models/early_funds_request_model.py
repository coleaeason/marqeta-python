from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="EarlyFundsRequestModel")


@_attrs_define
class EarlyFundsRequestModel:
    """
    Attributes:
        bank_transfer_token (str | Unset):
    """

    bank_transfer_token: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        bank_transfer_token = self.bank_transfer_token

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if bank_transfer_token is not UNSET:
            field_dict["bank_transfer_token"] = bank_transfer_token

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        bank_transfer_token = d.pop("bank_transfer_token", UNSET)

        early_funds_request_model = cls(
            bank_transfer_token=bank_transfer_token,
        )

        early_funds_request_model.additional_properties = d
        return early_funds_request_model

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
