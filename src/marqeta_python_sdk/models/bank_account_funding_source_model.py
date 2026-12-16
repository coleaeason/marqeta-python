from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="BankAccountFundingSourceModel")


@_attrs_define
class BankAccountFundingSourceModel:
    """
    Attributes:
        active (bool): Whether the funding source is active. Default: False.
        created_time (datetime.datetime): Date and time when the funding source was created, in UTC.
        is_default_account (bool): Whether the GPA order unload's funding source is the default funding account.
            Default: False.
        last_modified_time (datetime.datetime): Date and time when the funding source was last modified, in UTC.
        token (str): Unique identifier of the funding source.
        type_ (str): Funding type of the funding source.
        account_suffix (str):
        account_type (str):
        name_on_account (str):
        routing_number (str):
        verification_status (str):
        business_token (str | Unset): Required if 'user_token' is null
        user_token (str | Unset): Required if 'business_token' is null
    """

    created_time: datetime.datetime
    last_modified_time: datetime.datetime
    token: str
    type_: str
    account_suffix: str
    account_type: str
    name_on_account: str
    routing_number: str
    verification_status: str
    active: bool = False
    is_default_account: bool = False
    business_token: str | Unset = UNSET
    user_token: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        active = self.active

        created_time = self.created_time.isoformat()

        is_default_account = self.is_default_account

        last_modified_time = self.last_modified_time.isoformat()

        token = self.token

        type_ = self.type_

        account_suffix = self.account_suffix

        account_type = self.account_type

        name_on_account = self.name_on_account

        routing_number = self.routing_number

        verification_status = self.verification_status

        business_token = self.business_token

        user_token = self.user_token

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
                "account_suffix": account_suffix,
                "account_type": account_type,
                "name_on_account": name_on_account,
                "routing_number": routing_number,
                "verification_status": verification_status,
            }
        )
        if business_token is not UNSET:
            field_dict["business_token"] = business_token
        if user_token is not UNSET:
            field_dict["user_token"] = user_token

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

        account_suffix = d.pop("account_suffix")

        account_type = d.pop("account_type")

        name_on_account = d.pop("name_on_account")

        routing_number = d.pop("routing_number")

        verification_status = d.pop("verification_status")

        business_token = d.pop("business_token", UNSET)

        user_token = d.pop("user_token", UNSET)

        bank_account_funding_source_model = cls(
            active=active,
            created_time=created_time,
            is_default_account=is_default_account,
            last_modified_time=last_modified_time,
            token=token,
            type_=type_,
            account_suffix=account_suffix,
            account_type=account_type,
            name_on_account=name_on_account,
            routing_number=routing_number,
            verification_status=verification_status,
            business_token=business_token,
            user_token=user_token,
        )

        bank_account_funding_source_model.additional_properties = d
        return bank_account_funding_source_model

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
