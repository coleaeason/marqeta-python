from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.application import Application


T = TypeVar("T", bound="ClientAccessTokenResponse")


@_attrs_define
class ClientAccessTokenResponse:
    """
    Attributes:
        application (Application | Unset): Contains client application information.
        card_token (str | Unset): Unique identifier of the card whose sensitive information you want to display.
        created (datetime.datetime | Unset): Date and time when the client access token was created, in UTC.
        expires (datetime.datetime | Unset): Date and time when the client access token expires, in UTC.
        token (str | Unset): Value of the client access token to redeem when displaying sensitive card data.
    """

    application: Application | Unset = UNSET
    card_token: str | Unset = UNSET
    created: datetime.datetime | Unset = UNSET
    expires: datetime.datetime | Unset = UNSET
    token: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        application: dict[str, Any] | Unset = UNSET
        if not isinstance(self.application, Unset):
            application = self.application.to_dict()

        card_token = self.card_token

        created: str | Unset = UNSET
        if not isinstance(self.created, Unset):
            created = self.created.isoformat()

        expires: str | Unset = UNSET
        if not isinstance(self.expires, Unset):
            expires = self.expires.isoformat()

        token = self.token

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if application is not UNSET:
            field_dict["application"] = application
        if card_token is not UNSET:
            field_dict["card_token"] = card_token
        if created is not UNSET:
            field_dict["created"] = created
        if expires is not UNSET:
            field_dict["expires"] = expires
        if token is not UNSET:
            field_dict["token"] = token

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.application import Application

        d = dict(src_dict)
        _application = d.pop("application", UNSET)
        application: Application | Unset
        if isinstance(_application, Unset):
            application = UNSET
        else:
            application = Application.from_dict(_application)

        card_token = d.pop("card_token", UNSET)

        _created = d.pop("created", UNSET)
        created: datetime.datetime | Unset
        if isinstance(_created, Unset):
            created = UNSET
        else:
            created = datetime.datetime.fromisoformat(_created)

        _expires = d.pop("expires", UNSET)
        expires: datetime.datetime | Unset
        if isinstance(_expires, Unset):
            expires = UNSET
        else:
            expires = datetime.datetime.fromisoformat(_expires)

        token = d.pop("token", UNSET)

        client_access_token_response = cls(
            application=application,
            card_token=card_token,
            created=created,
            expires=expires,
            token=token,
        )

        client_access_token_response.additional_properties = d
        return client_access_token_response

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
