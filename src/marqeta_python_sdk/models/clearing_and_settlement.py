from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.clearing_and_settlement_overdraft_destination import ClearingAndSettlementOverdraftDestination
from ..types import UNSET, Unset

T = TypeVar("T", bound="ClearingAndSettlement")


@_attrs_define
class ClearingAndSettlement:
    """
    Attributes:
        overdraft_destination (ClearingAndSettlementOverdraftDestination | Unset): Default value of GPA does not apply
            when JIT funding is enabled Default: ClearingAndSettlementOverdraftDestination.GPA.
    """

    overdraft_destination: ClearingAndSettlementOverdraftDestination | Unset = (
        ClearingAndSettlementOverdraftDestination.GPA
    )
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        overdraft_destination: str | Unset = UNSET
        if not isinstance(self.overdraft_destination, Unset):
            overdraft_destination = self.overdraft_destination.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if overdraft_destination is not UNSET:
            field_dict["overdraft_destination"] = overdraft_destination

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _overdraft_destination = d.pop("overdraft_destination", UNSET)
        overdraft_destination: ClearingAndSettlementOverdraftDestination | Unset
        if isinstance(_overdraft_destination, Unset):
            overdraft_destination = UNSET
        else:
            overdraft_destination = ClearingAndSettlementOverdraftDestination(_overdraft_destination)

        clearing_and_settlement = cls(
            overdraft_destination=overdraft_destination,
        )

        clearing_and_settlement.additional_properties = d
        return clearing_and_settlement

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
