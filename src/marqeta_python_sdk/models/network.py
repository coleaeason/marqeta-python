from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.settlement_data import SettlementData


T = TypeVar("T", bound="Network")


@_attrs_define
class Network:
    """Contains information from the card network about currency conversion, including the original currency of the
    transaction, the amount of the transaction in the original currency, and the conversion rate.

        Attributes:
            conversion_rate (float | Unset): Conversion rate between the origination currency and the settlement currency.

                Returned when the transaction currency is different from the origination currency.
            dynamic_currency_conversion (bool | Unset): Indicates whether currency conversion was performed dynamically at
                the point of sale. Default: False.
            original_amount (float | Unset): Amount of the transaction in the currency in which it originated.
            original_currency_code (str | Unset): Currency type of the origination currency.
            settlement_data (SettlementData | Unset): Contains information from the card network about currency conversion
                at the time of settlement, including the original currency of the transaction, the amount of the transaction in
                the original currency, and the conversion rate.
    """

    conversion_rate: float | Unset = UNSET
    dynamic_currency_conversion: bool | Unset = False
    original_amount: float | Unset = UNSET
    original_currency_code: str | Unset = UNSET
    settlement_data: SettlementData | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        conversion_rate = self.conversion_rate

        dynamic_currency_conversion = self.dynamic_currency_conversion

        original_amount = self.original_amount

        original_currency_code = self.original_currency_code

        settlement_data: dict[str, Any] | Unset = UNSET
        if not isinstance(self.settlement_data, Unset):
            settlement_data = self.settlement_data.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if conversion_rate is not UNSET:
            field_dict["conversion_rate"] = conversion_rate
        if dynamic_currency_conversion is not UNSET:
            field_dict["dynamic_currency_conversion"] = dynamic_currency_conversion
        if original_amount is not UNSET:
            field_dict["original_amount"] = original_amount
        if original_currency_code is not UNSET:
            field_dict["original_currency_code"] = original_currency_code
        if settlement_data is not UNSET:
            field_dict["settlement_data"] = settlement_data

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.settlement_data import SettlementData

        d = dict(src_dict)
        conversion_rate = d.pop("conversion_rate", UNSET)

        dynamic_currency_conversion = d.pop("dynamic_currency_conversion", UNSET)

        original_amount = d.pop("original_amount", UNSET)

        original_currency_code = d.pop("original_currency_code", UNSET)

        _settlement_data = d.pop("settlement_data", UNSET)
        settlement_data: SettlementData | Unset
        if isinstance(_settlement_data, Unset):
            settlement_data = UNSET
        else:
            settlement_data = SettlementData.from_dict(_settlement_data)

        network = cls(
            conversion_rate=conversion_rate,
            dynamic_currency_conversion=dynamic_currency_conversion,
            original_amount=original_amount,
            original_currency_code=original_currency_code,
            settlement_data=settlement_data,
        )

        network.additional_properties = d
        return network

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
