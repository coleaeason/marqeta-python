from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="DirectDepositAccountResponse")


@_attrs_define
class DirectDepositAccountResponse:
    """
    Attributes:
        account_number (str):
        allow_immediate_credit (bool):  Default: False.
        business_token (str):
        created_time (datetime.datetime): yyyy-MM-ddTHH:mm:ssZ
        last_modified_time (datetime.datetime): yyyy-MM-ddTHH:mm:ssZ
        routing_number (str):
        state (str):
        token (str):
        user_token (str):
        type_ (str | Unset):
    """

    account_number: str
    business_token: str
    created_time: datetime.datetime
    last_modified_time: datetime.datetime
    routing_number: str
    state: str
    token: str
    user_token: str
    allow_immediate_credit: bool = False
    type_: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        account_number = self.account_number

        allow_immediate_credit = self.allow_immediate_credit

        business_token = self.business_token

        created_time = self.created_time.isoformat()

        last_modified_time = self.last_modified_time.isoformat()

        routing_number = self.routing_number

        state = self.state

        token = self.token

        user_token = self.user_token

        type_ = self.type_

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "account_number": account_number,
                "allow_immediate_credit": allow_immediate_credit,
                "business_token": business_token,
                "created_time": created_time,
                "last_modified_time": last_modified_time,
                "routing_number": routing_number,
                "state": state,
                "token": token,
                "user_token": user_token,
            }
        )
        if type_ is not UNSET:
            field_dict["type"] = type_

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        account_number = d.pop("account_number")

        allow_immediate_credit = d.pop("allow_immediate_credit")

        business_token = d.pop("business_token")

        created_time = datetime.datetime.fromisoformat(d.pop("created_time"))

        last_modified_time = datetime.datetime.fromisoformat(d.pop("last_modified_time"))

        routing_number = d.pop("routing_number")

        state = d.pop("state")

        token = d.pop("token")

        user_token = d.pop("user_token")

        type_ = d.pop("type", UNSET)

        direct_deposit_account_response = cls(
            account_number=account_number,
            allow_immediate_credit=allow_immediate_credit,
            business_token=business_token,
            created_time=created_time,
            last_modified_time=last_modified_time,
            routing_number=routing_number,
            state=state,
            token=token,
            user_token=user_token,
            type_=type_,
        )

        direct_deposit_account_response.additional_properties = d
        return direct_deposit_account_response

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
