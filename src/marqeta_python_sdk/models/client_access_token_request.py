from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ClientAccessTokenRequest")


@_attrs_define
class ClientAccessTokenRequest:
    """
    Attributes:
        card_token (str): Unique identifier of the card whose sensitive information you want to display.
        application_token (str | Unset): Unique identifier of the `application` object.
    """

    card_token: str
    application_token: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        card_token = self.card_token

        application_token = self.application_token

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "card_token": card_token,
            }
        )
        if application_token is not UNSET:
            field_dict["application_token"] = application_token

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        card_token = d.pop("card_token")

        application_token = d.pop("application_token", UNSET)

        client_access_token_request = cls(
            card_token=card_token,
            application_token=application_token,
        )

        client_access_token_request.additional_properties = d
        return client_access_token_request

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
