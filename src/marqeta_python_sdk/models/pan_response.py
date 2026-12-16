from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="PanResponse")


@_attrs_define
class PanResponse:
    """
    Attributes:
        card_token (str): The unique identifier of the card
        created_time (datetime.datetime): yyyy-MM-ddTHH:mm:ssZ
        last_modified_time (datetime.datetime): yyyy-MM-ddTHH:mm:ssZ
        user_token (str): The unique identifier of the cardholder
    """

    card_token: str
    created_time: datetime.datetime
    last_modified_time: datetime.datetime
    user_token: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        card_token = self.card_token

        created_time = self.created_time.isoformat()

        last_modified_time = self.last_modified_time.isoformat()

        user_token = self.user_token

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "card_token": card_token,
                "created_time": created_time,
                "last_modified_time": last_modified_time,
                "user_token": user_token,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        card_token = d.pop("card_token")

        created_time = datetime.datetime.fromisoformat(d.pop("created_time"))

        last_modified_time = datetime.datetime.fromisoformat(d.pop("last_modified_time"))

        user_token = d.pop("user_token")

        pan_response = cls(
            card_token=card_token,
            created_time=created_time,
            last_modified_time=last_modified_time,
            user_token=user_token,
        )

        pan_response.additional_properties = d
        return pan_response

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
