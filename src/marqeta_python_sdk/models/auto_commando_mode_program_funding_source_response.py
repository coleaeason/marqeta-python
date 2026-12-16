from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="AutoCommandoModeProgramFundingSourceResponse")


@_attrs_define
class AutoCommandoModeProgramFundingSourceResponse:
    """
    Attributes:
        account (str):
        created_time (datetime.datetime):
        last_modified_time (datetime.datetime):
        name (str):
        token (str):
        active (bool | Unset):
    """

    account: str
    created_time: datetime.datetime
    last_modified_time: datetime.datetime
    name: str
    token: str
    active: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        account = self.account

        created_time = self.created_time.isoformat()

        last_modified_time = self.last_modified_time.isoformat()

        name = self.name

        token = self.token

        active = self.active

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "account": account,
                "created_time": created_time,
                "last_modified_time": last_modified_time,
                "name": name,
                "token": token,
            }
        )
        if active is not UNSET:
            field_dict["active"] = active

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        account = d.pop("account")

        created_time = datetime.datetime.fromisoformat(d.pop("created_time"))

        last_modified_time = datetime.datetime.fromisoformat(d.pop("last_modified_time"))

        name = d.pop("name")

        token = d.pop("token")

        active = d.pop("active", UNSET)

        auto_commando_mode_program_funding_source_response = cls(
            account=account,
            created_time=created_time,
            last_modified_time=last_modified_time,
            name=name,
            token=token,
            active=active,
        )

        auto_commando_mode_program_funding_source_response.additional_properties = d
        return auto_commando_mode_program_funding_source_response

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
