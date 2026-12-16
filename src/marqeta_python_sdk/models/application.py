from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="Application")


@_attrs_define
class Application:
    """Contains client application information.

    Attributes:
        access_code (str | Unset): Access code of the client application.
        assets_url (str | Unset): URL of the client application assets.
        client_api_base_url (str | Unset): Base URL of the client API.
        environment (str | Unset): Client application's environment.
        program (str | Unset): Name of the program on the Marqeta platform.
        program_short_code (str | Unset): Short code of the program on the Marqeta platform.
        token (str | Unset): Unique identifier of the `application` object.
    """

    access_code: str | Unset = UNSET
    assets_url: str | Unset = UNSET
    client_api_base_url: str | Unset = UNSET
    environment: str | Unset = UNSET
    program: str | Unset = UNSET
    program_short_code: str | Unset = UNSET
    token: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        access_code = self.access_code

        assets_url = self.assets_url

        client_api_base_url = self.client_api_base_url

        environment = self.environment

        program = self.program

        program_short_code = self.program_short_code

        token = self.token

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if access_code is not UNSET:
            field_dict["access_code"] = access_code
        if assets_url is not UNSET:
            field_dict["assets_url"] = assets_url
        if client_api_base_url is not UNSET:
            field_dict["client_api_base_url"] = client_api_base_url
        if environment is not UNSET:
            field_dict["environment"] = environment
        if program is not UNSET:
            field_dict["program"] = program
        if program_short_code is not UNSET:
            field_dict["program_short_code"] = program_short_code
        if token is not UNSET:
            field_dict["token"] = token

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        access_code = d.pop("access_code", UNSET)

        assets_url = d.pop("assets_url", UNSET)

        client_api_base_url = d.pop("client_api_base_url", UNSET)

        environment = d.pop("environment", UNSET)

        program = d.pop("program", UNSET)

        program_short_code = d.pop("program_short_code", UNSET)

        token = d.pop("token", UNSET)

        application = cls(
            access_code=access_code,
            assets_url=assets_url,
            client_api_base_url=client_api_base_url,
            environment=environment,
            program=program,
            program_short_code=program_short_code,
            token=token,
        )

        application.additional_properties = d
        return application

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
