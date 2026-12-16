from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.fleet_data_purchase_type import FleetDataPurchaseType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.fleet_data_prompt_data import FleetDataPromptData


T = TypeVar("T", bound="FleetData")


@_attrs_define
class FleetData:
    """Contains details about fleet program transactions.

    Attributes:
        prompt_data (FleetDataPromptData | Unset): If card product is configured for prompting, contains prompt data
            entered at the point of sale.
        purchase_type (FleetDataPurchaseType | Unset): If provided by the network, indicates whether the purchase
            contains items for fuel, non-fuel, or both.
    """

    prompt_data: FleetDataPromptData | Unset = UNSET
    purchase_type: FleetDataPurchaseType | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        prompt_data: dict[str, Any] | Unset = UNSET
        if not isinstance(self.prompt_data, Unset):
            prompt_data = self.prompt_data.to_dict()

        purchase_type: str | Unset = UNSET
        if not isinstance(self.purchase_type, Unset):
            purchase_type = self.purchase_type.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if prompt_data is not UNSET:
            field_dict["prompt_data"] = prompt_data
        if purchase_type is not UNSET:
            field_dict["purchase_type"] = purchase_type

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.fleet_data_prompt_data import FleetDataPromptData

        d = dict(src_dict)
        _prompt_data = d.pop("prompt_data", UNSET)
        prompt_data: FleetDataPromptData | Unset
        if isinstance(_prompt_data, Unset):
            prompt_data = UNSET
        else:
            prompt_data = FleetDataPromptData.from_dict(_prompt_data)

        _purchase_type = d.pop("purchase_type", UNSET)
        purchase_type: FleetDataPurchaseType | Unset
        if isinstance(_purchase_type, Unset):
            purchase_type = UNSET
        else:
            purchase_type = FleetDataPurchaseType(_purchase_type)

        fleet_data = cls(
            prompt_data=prompt_data,
            purchase_type=purchase_type,
        )

        fleet_data.additional_properties = d
        return fleet_data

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
