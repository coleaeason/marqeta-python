from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.webhook_config_request_model import WebhookConfigRequestModel


T = TypeVar("T", bound="WebhookRequestModel")


@_attrs_define
class WebhookRequestModel:
    r"""
    Attributes:
        config (WebhookConfigRequestModel): Contains the configuration information for the webhook.
        events (list[str]): Specifies the types of events for which notifications are sent.

            The wildcard character `\*` indicates that you receive all webhook notifications, or all notifications of a
            specified category.
            For example, `*` indicates that you receive all webhook notifications; `transaction.*` indicates that you
            receive all `transaction` webhook notifications.

            *NOTE:* You can only use the wildcard character with the _base_ type events, not subcategories.
            For example, you cannot subscribe to `cardtransition.fulfillment.\ *` events, but you can subscribe to
            `cardtransition.*`.
        name (str): Descriptive name of the webhook.
        active (bool | Unset): Indicates whether the webhook is active. Default: True.
        token (str | Unset): Unique identifier of the webhook.
    """

    config: WebhookConfigRequestModel
    events: list[str]
    name: str
    active: bool | Unset = True
    token: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        config = self.config.to_dict()

        events = self.events

        name = self.name

        active = self.active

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
        if token is not UNSET:
            field_dict["token"] = token

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.webhook_config_request_model import WebhookConfigRequestModel

        d = dict(src_dict)
        config = WebhookConfigRequestModel.from_dict(d.pop("config"))

        events = cast(list[str], d.pop("events"))

        name = d.pop("name")

        active = d.pop("active", UNSET)

        token = d.pop("token", UNSET)

        webhook_request_model = cls(
            config=config,
            events=events,
            name=name,
            active=active,
            token=token,
        )

        webhook_request_model.additional_properties = d
        return webhook_request_model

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
