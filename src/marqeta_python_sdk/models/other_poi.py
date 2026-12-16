from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="OtherPoi")


@_attrs_define
class OtherPoi:
    """
    Attributes:
        allow (bool | Unset):  Default: True.
        card_presence_required (bool | Unset): Default = false Default: False.
        cardholder_presence_required (bool | Unset): Default = false Default: False.
        track1_discretionary_data (str | Unset):
        track2_discretionary_data (str | Unset):
        use_static_pin (bool | Unset):  Default: False.
    """

    allow: bool | Unset = True
    card_presence_required: bool | Unset = False
    cardholder_presence_required: bool | Unset = False
    track1_discretionary_data: str | Unset = UNSET
    track2_discretionary_data: str | Unset = UNSET
    use_static_pin: bool | Unset = False
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        allow = self.allow

        card_presence_required = self.card_presence_required

        cardholder_presence_required = self.cardholder_presence_required

        track1_discretionary_data = self.track1_discretionary_data

        track2_discretionary_data = self.track2_discretionary_data

        use_static_pin = self.use_static_pin

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if allow is not UNSET:
            field_dict["allow"] = allow
        if card_presence_required is not UNSET:
            field_dict["card_presence_required"] = card_presence_required
        if cardholder_presence_required is not UNSET:
            field_dict["cardholder_presence_required"] = cardholder_presence_required
        if track1_discretionary_data is not UNSET:
            field_dict["track1_discretionary_data"] = track1_discretionary_data
        if track2_discretionary_data is not UNSET:
            field_dict["track2_discretionary_data"] = track2_discretionary_data
        if use_static_pin is not UNSET:
            field_dict["use_static_pin"] = use_static_pin

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        allow = d.pop("allow", UNSET)

        card_presence_required = d.pop("card_presence_required", UNSET)

        cardholder_presence_required = d.pop("cardholder_presence_required", UNSET)

        track1_discretionary_data = d.pop("track1_discretionary_data", UNSET)

        track2_discretionary_data = d.pop("track2_discretionary_data", UNSET)

        use_static_pin = d.pop("use_static_pin", UNSET)

        other_poi = cls(
            allow=allow,
            card_presence_required=card_presence_required,
            cardholder_presence_required=cardholder_presence_required,
            track1_discretionary_data=track1_discretionary_data,
            track2_discretionary_data=track2_discretionary_data,
            use_static_pin=use_static_pin,
        )

        other_poi.additional_properties = d
        return other_poi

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
