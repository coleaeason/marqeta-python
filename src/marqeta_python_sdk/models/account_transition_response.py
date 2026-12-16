from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.account_status_enum import AccountStatusEnum

T = TypeVar("T", bound="AccountTransitionResponse")


@_attrs_define
class AccountTransitionResponse:
    """Information on the credit account transition.

    Attributes:
        account_token (str): Unique identifier of the credit account for which to transition a status.
        created_time (datetime.datetime): Date and time when the transition record was created on Marqeta's credit
            platform, in UTC.
        original_status (AccountStatusEnum): Status of the credit account.

            *NOTE* `CHARGE_OFF` is not an allowable value for `original_status`.
        status (AccountStatusEnum): Status of the credit account.

            *NOTE* `CHARGE_OFF` is not an allowable value for `original_status`.
        token (str): Unique identifier of the credit account transition.
    """

    account_token: str
    created_time: datetime.datetime
    original_status: AccountStatusEnum
    status: AccountStatusEnum
    token: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        account_token = self.account_token

        created_time = self.created_time.isoformat()

        original_status = self.original_status.value

        status = self.status.value

        token = self.token

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "account_token": account_token,
                "created_time": created_time,
                "original_status": original_status,
                "status": status,
                "token": token,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        account_token = d.pop("account_token")

        created_time = datetime.datetime.fromisoformat(d.pop("created_time"))

        original_status = AccountStatusEnum(d.pop("original_status"))

        status = AccountStatusEnum(d.pop("status"))

        token = d.pop("token")

        account_transition_response = cls(
            account_token=account_token,
            created_time=created_time,
            original_status=original_status,
            status=status,
            token=token,
        )

        account_transition_response.additional_properties = d
        return account_transition_response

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
