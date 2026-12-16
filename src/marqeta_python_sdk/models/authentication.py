from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.authentication_last_password_update_channel import AuthenticationLastPasswordUpdateChannel
from ..types import UNSET, Unset

T = TypeVar("T", bound="Authentication")


@_attrs_define
class Authentication:
    """Contains the cardholder's email address and password information.

    Attributes:
        email_verified (bool | Unset): Specifies whether the email address has been verified. Default: False.
        email_verified_time (datetime.datetime | Unset): Date and time when the email address was verified.
        last_password_update_channel (AuthenticationLastPasswordUpdateChannel | Unset): Specifies the channel through
            which the password was last changed.
        last_password_update_time (datetime.datetime | Unset): Date and time when the password was last changed.
    """

    email_verified: bool | Unset = False
    email_verified_time: datetime.datetime | Unset = UNSET
    last_password_update_channel: AuthenticationLastPasswordUpdateChannel | Unset = UNSET
    last_password_update_time: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        email_verified = self.email_verified

        email_verified_time: str | Unset = UNSET
        if not isinstance(self.email_verified_time, Unset):
            email_verified_time = self.email_verified_time.isoformat()

        last_password_update_channel: str | Unset = UNSET
        if not isinstance(self.last_password_update_channel, Unset):
            last_password_update_channel = self.last_password_update_channel.value

        last_password_update_time: str | Unset = UNSET
        if not isinstance(self.last_password_update_time, Unset):
            last_password_update_time = self.last_password_update_time.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if email_verified is not UNSET:
            field_dict["email_verified"] = email_verified
        if email_verified_time is not UNSET:
            field_dict["email_verified_time"] = email_verified_time
        if last_password_update_channel is not UNSET:
            field_dict["last_password_update_channel"] = last_password_update_channel
        if last_password_update_time is not UNSET:
            field_dict["last_password_update_time"] = last_password_update_time

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        email_verified = d.pop("email_verified", UNSET)

        _email_verified_time = d.pop("email_verified_time", UNSET)
        email_verified_time: datetime.datetime | Unset
        if isinstance(_email_verified_time, Unset):
            email_verified_time = UNSET
        else:
            email_verified_time = datetime.datetime.fromisoformat(_email_verified_time)

        _last_password_update_channel = d.pop("last_password_update_channel", UNSET)
        last_password_update_channel: AuthenticationLastPasswordUpdateChannel | Unset
        if isinstance(_last_password_update_channel, Unset):
            last_password_update_channel = UNSET
        else:
            last_password_update_channel = AuthenticationLastPasswordUpdateChannel(_last_password_update_channel)

        _last_password_update_time = d.pop("last_password_update_time", UNSET)
        last_password_update_time: datetime.datetime | Unset
        if isinstance(_last_password_update_time, Unset):
            last_password_update_time = UNSET
        else:
            last_password_update_time = datetime.datetime.fromisoformat(_last_password_update_time)

        authentication = cls(
            email_verified=email_verified,
            email_verified_time=email_verified_time,
            last_password_update_channel=last_password_update_channel,
            last_password_update_time=last_password_update_time,
        )

        authentication.additional_properties = d
        return authentication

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
