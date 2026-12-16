from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.transit_transaction_type import TransitTransactionType
from ..models.transit_transportation_mode import TransitTransportationMode
from ..types import UNSET, Unset

T = TypeVar("T", bound="Transit")


@_attrs_define
class Transit:
    """Contains merchant-provided, transit-related metadata related to the transaction.

    Attributes:
        transaction_type (TransitTransactionType | Unset): Type of transit transaction.
        transportation_mode (TransitTransportationMode | Unset): Mode of transportation.
    """

    transaction_type: TransitTransactionType | Unset = UNSET
    transportation_mode: TransitTransportationMode | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        transaction_type: str | Unset = UNSET
        if not isinstance(self.transaction_type, Unset):
            transaction_type = self.transaction_type.value

        transportation_mode: str | Unset = UNSET
        if not isinstance(self.transportation_mode, Unset):
            transportation_mode = self.transportation_mode.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if transaction_type is not UNSET:
            field_dict["transaction_type"] = transaction_type
        if transportation_mode is not UNSET:
            field_dict["transportation_mode"] = transportation_mode

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _transaction_type = d.pop("transaction_type", UNSET)
        transaction_type: TransitTransactionType | Unset
        if isinstance(_transaction_type, Unset):
            transaction_type = UNSET
        else:
            transaction_type = TransitTransactionType(_transaction_type)

        _transportation_mode = d.pop("transportation_mode", UNSET)
        transportation_mode: TransitTransportationMode | Unset
        if isinstance(_transportation_mode, Unset):
            transportation_mode = UNSET
        else:
            transportation_mode = TransitTransportationMode(_transportation_mode)

        transit = cls(
            transaction_type=transaction_type,
            transportation_mode=transportation_mode,
        )

        transit.additional_properties = d
        return transit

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
