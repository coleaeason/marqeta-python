from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="ChargebackFundingSourceModel")


@_attrs_define
class ChargebackFundingSourceModel:
    """
    Attributes:
        active (bool): Whether the funding source is active. Default: False.
        created_time (datetime.datetime): Date and time when the funding source was created, in UTC.
        is_default_account (bool): Whether the GPA order unload's funding source is the default funding account.
            Default: False.
        last_modified_time (datetime.datetime): Date and time when the funding source was last modified, in UTC.
        token (str): Unique identifier of the funding source.
        type_ (str): Funding type of the funding source.
        credit (bool):
        name (str):
    """

    created_time: datetime.datetime
    last_modified_time: datetime.datetime
    token: str
    type_: str
    credit: bool
    name: str
    active: bool = False
    is_default_account: bool = False
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        active = self.active

        created_time = self.created_time.isoformat()

        is_default_account = self.is_default_account

        last_modified_time = self.last_modified_time.isoformat()

        token = self.token

        type_ = self.type_

        credit = self.credit

        name = self.name

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "active": active,
                "created_time": created_time,
                "is_default_account": is_default_account,
                "last_modified_time": last_modified_time,
                "token": token,
                "type": type_,
                "credit": credit,
                "name": name,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        active = d.pop("active")

        created_time = datetime.datetime.fromisoformat(d.pop("created_time"))

        is_default_account = d.pop("is_default_account")

        last_modified_time = datetime.datetime.fromisoformat(d.pop("last_modified_time"))

        token = d.pop("token")

        type_ = d.pop("type")

        credit = d.pop("credit")

        name = d.pop("name")

        chargeback_funding_source_model = cls(
            active=active,
            created_time=created_time,
            is_default_account=is_default_account,
            last_modified_time=last_modified_time,
            token=token,
            type_=type_,
            credit=credit,
            name=name,
        )

        chargeback_funding_source_model.additional_properties = d
        return chargeback_funding_source_model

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
