from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.fee_type import FeeType
from ..models.method import Method
from ..types import UNSET, Unset

T = TypeVar("T", bound="AccountFee")


@_attrs_define
class AccountFee:
    """Contains fee configurations on a credit account.

    Attributes:
        method (Method): Method, either a flat amount or a percentage.

            *NOTE:*
            Only `FLAT` is currently supported.
        type_ (FeeType): Type of fee.

            *NOTE:*
            Only `RETURNED_PAYMENT_FEE`, `LATE_PAYMENT_FEE`, `ANNUAL_FEE`, and `MONTHLY_FEE` are currently supported.
            Do not pass other fees types.
        value (float | Unset): Value of the fee, either a flat fee amount or percentage value.
    """

    method: Method
    type_: FeeType
    value: float | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        method = self.method.value

        type_ = self.type_.value

        value = self.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "method": method,
                "type": type_,
            }
        )
        if value is not UNSET:
            field_dict["value"] = value

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        method = Method(d.pop("method"))

        type_ = FeeType(d.pop("type"))

        value = d.pop("value", UNSET)

        account_fee = cls(
            method=method,
            type_=type_,
            value=value,
        )

        account_fee.additional_properties = d
        return account_fee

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
