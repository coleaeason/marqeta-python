from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="SettlementData")


@_attrs_define
class SettlementData:
    """Contains information from the card network about currency conversion at the time of settlement, including the
    original currency of the transaction, the amount of the transaction in the original currency, and the conversion
    rate.

        Attributes:
            amount (float | Unset): The settled amount.
            conversion_rate (float | Unset): Returned when the transaction currency is different from the origination
                currency.

                Conversion rate between the origination currency and the settlement currency.
            currency_code (str | Unset): The ISO 4217 code of the currency used in the transaction.
    """

    amount: float | Unset = UNSET
    conversion_rate: float | Unset = UNSET
    currency_code: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        amount = self.amount

        conversion_rate = self.conversion_rate

        currency_code = self.currency_code

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if amount is not UNSET:
            field_dict["amount"] = amount
        if conversion_rate is not UNSET:
            field_dict["conversion_rate"] = conversion_rate
        if currency_code is not UNSET:
            field_dict["currency_code"] = currency_code

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        amount = d.pop("amount", UNSET)

        conversion_rate = d.pop("conversion_rate", UNSET)

        currency_code = d.pop("currency_code", UNSET)

        settlement_data = cls(
            amount=amount,
            conversion_rate=conversion_rate,
            currency_code=currency_code,
        )

        settlement_data.additional_properties = d
        return settlement_data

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
