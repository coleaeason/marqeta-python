from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="WebPushProvisioning")


@_attrs_define
class WebPushProvisioning:
    """
    Attributes:
        wpp_apple_card_template_id (str | Unset): Identifier that Apple uses to identify the program to process the
            request for.
        wpp_apple_partner_id (str | Unset): Identifier that Apple uses to identify the program to provide the correct
            card art for.
        wpp_google_piaid (str | Unset): Identifier that Google uses to identify the program to process the request for
            and to provide the correct card art for.
    """

    wpp_apple_card_template_id: str | Unset = UNSET
    wpp_apple_partner_id: str | Unset = UNSET
    wpp_google_piaid: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        wpp_apple_card_template_id = self.wpp_apple_card_template_id

        wpp_apple_partner_id = self.wpp_apple_partner_id

        wpp_google_piaid = self.wpp_google_piaid

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if wpp_apple_card_template_id is not UNSET:
            field_dict["wpp_apple_card_template_id"] = wpp_apple_card_template_id
        if wpp_apple_partner_id is not UNSET:
            field_dict["wpp_apple_partner_id"] = wpp_apple_partner_id
        if wpp_google_piaid is not UNSET:
            field_dict["wpp_google_piaid"] = wpp_google_piaid

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        wpp_apple_card_template_id = d.pop("wpp_apple_card_template_id", UNSET)

        wpp_apple_partner_id = d.pop("wpp_apple_partner_id", UNSET)

        wpp_google_piaid = d.pop("wpp_google_piaid", UNSET)

        web_push_provisioning = cls(
            wpp_apple_card_template_id=wpp_apple_card_template_id,
            wpp_apple_partner_id=wpp_apple_partner_id,
            wpp_google_piaid=wpp_google_piaid,
        )

        web_push_provisioning.additional_properties = d
        return web_push_provisioning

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
