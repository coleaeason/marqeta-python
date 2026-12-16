from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="PaymentCardResponseModel")


@_attrs_define
class PaymentCardResponseModel:
    """
    Attributes:
        account_suffix (str):
        account_type (str):
        active (bool):  Default: False.
        created_time (datetime.datetime): yyyy-MM-ddTHH:mm:ssZ
        exp_date (str):
        is_default_account (bool):  Default: False.
        last_modified_time (datetime.datetime): yyyy-MM-ddTHH:mm:ssZ
        token (str):
        type_ (str):
        business_token (str | Unset): Required if 'user_token' is not present
        user_token (str | Unset): Required if 'business_token' is not present
    """

    account_suffix: str
    account_type: str
    created_time: datetime.datetime
    exp_date: str
    last_modified_time: datetime.datetime
    token: str
    type_: str
    active: bool = False
    is_default_account: bool = False
    business_token: str | Unset = UNSET
    user_token: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        account_suffix = self.account_suffix

        account_type = self.account_type

        active = self.active

        created_time = self.created_time.isoformat()

        exp_date = self.exp_date

        is_default_account = self.is_default_account

        last_modified_time = self.last_modified_time.isoformat()

        token = self.token

        type_ = self.type_

        business_token = self.business_token

        user_token = self.user_token

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "account_suffix": account_suffix,
                "account_type": account_type,
                "active": active,
                "created_time": created_time,
                "exp_date": exp_date,
                "is_default_account": is_default_account,
                "last_modified_time": last_modified_time,
                "token": token,
                "type": type_,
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
        account_suffix = d.pop("account_suffix")

        account_type = d.pop("account_type")

        active = d.pop("active")

        created_time = datetime.datetime.fromisoformat(d.pop("created_time"))

        exp_date = d.pop("exp_date")

        is_default_account = d.pop("is_default_account")

        last_modified_time = datetime.datetime.fromisoformat(d.pop("last_modified_time"))

        token = d.pop("token")

        type_ = d.pop("type")

        business_token = d.pop("business_token", UNSET)

        user_token = d.pop("user_token", UNSET)

        payment_card_response_model = cls(
            account_suffix=account_suffix,
            account_type=account_type,
            active=active,
            created_time=created_time,
            exp_date=exp_date,
            is_default_account=is_default_account,
            last_modified_time=last_modified_time,
            token=token,
            type_=type_,
            business_token=business_token,
            user_token=user_token,
        )

        payment_card_response_model.additional_properties = d
        return payment_card_response_model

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
