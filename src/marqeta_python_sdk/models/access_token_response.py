from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.application import Application


T = TypeVar("T", bound="AccessTokenResponse")


@_attrs_define
class AccessTokenResponse:
    """Contains a cardholder's login access information.

    Attributes:
        expires (datetime.datetime): Date and time when the access token expires.
        accesstoken_id (str | Unset):
        application (Application | Unset): Contains client application information.
        master_roles (list[str] | Unset): Array of master roles.
        one_time (bool | Unset): Indicates whether the access token is a single-use token.
        token (str | Unset): Unique identifier of the access token.
        token_type (str | Unset): Specifies the type of access token.
        user_token (str | Unset): Unique identifier of the user resource.
    """

    expires: datetime.datetime
    accesstoken_id: str | Unset = UNSET
    application: Application | Unset = UNSET
    master_roles: list[str] | Unset = UNSET
    one_time: bool | Unset = UNSET
    token: str | Unset = UNSET
    token_type: str | Unset = UNSET
    user_token: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        expires = self.expires.isoformat()

        accesstoken_id = self.accesstoken_id

        application: dict[str, Any] | Unset = UNSET
        if not isinstance(self.application, Unset):
            application = self.application.to_dict()

        master_roles: list[str] | Unset = UNSET
        if not isinstance(self.master_roles, Unset):
            master_roles = self.master_roles

        one_time = self.one_time

        token = self.token

        token_type = self.token_type

        user_token = self.user_token

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "expires": expires,
            }
        )
        if accesstoken_id is not UNSET:
            field_dict["accesstoken_id"] = accesstoken_id
        if application is not UNSET:
            field_dict["application"] = application
        if master_roles is not UNSET:
            field_dict["master_roles"] = master_roles
        if one_time is not UNSET:
            field_dict["one_time"] = one_time
        if token is not UNSET:
            field_dict["token"] = token
        if token_type is not UNSET:
            field_dict["token_type"] = token_type
        if user_token is not UNSET:
            field_dict["user_token"] = user_token

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.application import Application

        d = dict(src_dict)
        expires = datetime.datetime.fromisoformat(d.pop("expires"))

        accesstoken_id = d.pop("accesstoken_id", UNSET)

        _application = d.pop("application", UNSET)
        application: Application | Unset
        if isinstance(_application, Unset):
            application = UNSET
        else:
            application = Application.from_dict(_application)

        master_roles = cast(list[str], d.pop("master_roles", UNSET))

        one_time = d.pop("one_time", UNSET)

        token = d.pop("token", UNSET)

        token_type = d.pop("token_type", UNSET)

        user_token = d.pop("user_token", UNSET)

        access_token_response = cls(
            expires=expires,
            accesstoken_id=accesstoken_id,
            application=application,
            master_roles=master_roles,
            one_time=one_time,
            token=token,
            token_type=token_type,
            user_token=user_token,
        )

        access_token_response.additional_properties = d
        return access_token_response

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
