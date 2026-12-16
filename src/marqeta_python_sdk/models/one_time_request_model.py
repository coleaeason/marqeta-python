from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="OneTimeRequestModel")


@_attrs_define
class OneTimeRequestModel:
    """
    Attributes:
        email (str | Unset): Cardholder email address.

            Required when neither the user token nor the admin access token is provided as the Basic Authentication password
            (case #3).
        password (str | Unset): Password to the cardholder's user account on the Marqeta platform.

            Required when neither the user token nor the admin access token is provided as the Basic Authentication password
            (case #3).
        user_token (str | Unset): Identifies the cardholder whose data is accessed.
            Send a `GET` request to `/users` to retrieve cardholder tokens.

            Required when the Basic Authentication password is set to an admin access token (case #2).
    """

    email: str | Unset = UNSET
    password: str | Unset = UNSET
    user_token: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        email = self.email

        password = self.password

        user_token = self.user_token

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if email is not UNSET:
            field_dict["email"] = email
        if password is not UNSET:
            field_dict["password"] = password
        if user_token is not UNSET:
            field_dict["user_token"] = user_token

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        email = d.pop("email", UNSET)

        password = d.pop("password", UNSET)

        user_token = d.pop("user_token", UNSET)

        one_time_request_model = cls(
            email=email,
            password=password,
            user_token=user_token,
        )

        one_time_request_model.additional_properties = d
        return one_time_request_model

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
