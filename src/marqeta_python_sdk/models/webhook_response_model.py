from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.webhook_config_response_model import WebhookConfigResponseModel


T = TypeVar("T", bound="WebhookResponseModel")


@_attrs_define
class WebhookResponseModel:
    r"""
    Attributes:
        config (WebhookConfigResponseModel): Contains the configuration information for the webhook.
        events (list[str]): Specifies the types of events for which notifications are sent.

            The wildcard character `\*` indicates that you receive all webhook notifications, or all notifications of a
            specified category.
            For example, `*` indicates that you receive all webhook notifications; `transaction.*` indicates that you
            receive all `transaction` webhook notifications.

            *NOTE:* You can only use the wildcard character with the _base_ type events, not subcategories.
            For example, you cannot subscribe to `cardtransition.fulfillment.\ *` events, but you can subscribe to
            `cardtransition.*`.
        name (str): Descriptive name of the webhook.
        active (bool | Unset): Indicates whether the webhook is active.
            This field is returned if you included it in your webhook. Default: True.
        created_time (datetime.datetime | Unset): Date and time when the webhook event was created, in UTC.
        last_modified_time (datetime.datetime | Unset): Date and time when the associated object was last modified, in
            UTC.
        token (str | Unset): Unique identifier of the webhook.
    """

    config: WebhookConfigResponseModel
    events: list[str]
    name: str
    active: bool | Unset = True
    created_time: datetime.datetime | Unset = UNSET
    last_modified_time: datetime.datetime | Unset = UNSET
    token: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        config = self.config.to_dict()

        events = self.events

        name = self.name

        active = self.active

        created_time: str | Unset = UNSET
        if not isinstance(self.created_time, Unset):
            created_time = self.created_time.isoformat()

        last_modified_time: str | Unset = UNSET
        if not isinstance(self.last_modified_time, Unset):
            last_modified_time = self.last_modified_time.isoformat()

        token = self.token

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "config": config,
                "events": events,
                "name": name,
            }
        )
        if active is not UNSET:
            field_dict["active"] = active
        if created_time is not UNSET:
            field_dict["created_time"] = created_time
        if last_modified_time is not UNSET:
            field_dict["last_modified_time"] = last_modified_time
        if token is not UNSET:
            field_dict["token"] = token

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.webhook_config_response_model import WebhookConfigResponseModel

        d = dict(src_dict)
        config = WebhookConfigResponseModel.from_dict(d.pop("config"))

        events = cast(list[str], d.pop("events"))

        name = d.pop("name")

        active = d.pop("active", UNSET)

        _created_time = d.pop("created_time", UNSET)
        created_time: datetime.datetime | Unset
        if isinstance(_created_time, Unset):
            created_time = UNSET
        else:
            created_time = datetime.datetime.fromisoformat(_created_time)

        _last_modified_time = d.pop("last_modified_time", UNSET)
        last_modified_time: datetime.datetime | Unset
        if isinstance(_last_modified_time, Unset):
            last_modified_time = UNSET
        else:
            last_modified_time = datetime.datetime.fromisoformat(_last_modified_time)

        token = d.pop("token", UNSET)

        webhook_response_model = cls(
            config=config,
            events=events,
            name=name,
            active=active,
            created_time=created_time,
            last_modified_time=last_modified_time,
            token=token,
        )

        webhook_response_model.additional_properties = d
        return webhook_response_model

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
