from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="VisaClickToPayStatusResponseConsumerInformation")


@_attrs_define
class VisaClickToPayStatusResponseConsumerInformation:
    """Consumer information.

    Attributes:
        external_consumer_id (str | Unset): External consumer ID.
        external_consumer_id_owner_bid (str | Unset): Visa Business Identifier (BID) of the entity to which an External
            Consumer ID belongs.
    """

    external_consumer_id: str | Unset = UNSET
    external_consumer_id_owner_bid: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        external_consumer_id = self.external_consumer_id

        external_consumer_id_owner_bid = self.external_consumer_id_owner_bid

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if external_consumer_id is not UNSET:
            field_dict["externalConsumerID"] = external_consumer_id
        if external_consumer_id_owner_bid is not UNSET:
            field_dict["externalConsumerIDOwnerBID"] = external_consumer_id_owner_bid

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        external_consumer_id = d.pop("externalConsumerID", UNSET)

        external_consumer_id_owner_bid = d.pop("externalConsumerIDOwnerBID", UNSET)

        visa_click_to_pay_status_response_consumer_information = cls(
            external_consumer_id=external_consumer_id,
            external_consumer_id_owner_bid=external_consumer_id_owner_bid,
        )

        visa_click_to_pay_status_response_consumer_information.additional_properties = d
        return visa_click_to_pay_status_response_consumer_information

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
