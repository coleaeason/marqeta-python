from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.android_push_tokenize_request_data import AndroidPushTokenizeRequestData


T = TypeVar("T", bound="DigitalWalletAndroidPayProvisionResponse")


@_attrs_define
class DigitalWalletAndroidPayProvisionResponse:
    """
    Attributes:
        card_token (str): Unique identifier of the card resource to use for the provisioning request.
        created_time (datetime.datetime): Date and time when the digital wallet provisioning request was created, in
            UTC.
        last_modified_time (datetime.datetime): Date and time when the digital wallet token provisioning request was
            last updated, in UTC.
        push_tokenize_request_data (AndroidPushTokenizeRequestData): Contains details about a card tokenization push
            request.
    """

    card_token: str
    created_time: datetime.datetime
    last_modified_time: datetime.datetime
    push_tokenize_request_data: AndroidPushTokenizeRequestData
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        card_token = self.card_token

        created_time = self.created_time.isoformat()

        last_modified_time = self.last_modified_time.isoformat()

        push_tokenize_request_data = self.push_tokenize_request_data.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "card_token": card_token,
                "created_time": created_time,
                "last_modified_time": last_modified_time,
                "push_tokenize_request_data": push_tokenize_request_data,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.android_push_tokenize_request_data import AndroidPushTokenizeRequestData

        d = dict(src_dict)
        card_token = d.pop("card_token")

        created_time = datetime.datetime.fromisoformat(d.pop("created_time"))

        last_modified_time = datetime.datetime.fromisoformat(d.pop("last_modified_time"))

        push_tokenize_request_data = AndroidPushTokenizeRequestData.from_dict(d.pop("push_tokenize_request_data"))

        digital_wallet_android_pay_provision_response = cls(
            card_token=card_token,
            created_time=created_time,
            last_modified_time=last_modified_time,
            push_tokenize_request_data=push_tokenize_request_data,
        )

        digital_wallet_android_pay_provision_response.additional_properties = d
        return digital_wallet_android_pay_provision_response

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
