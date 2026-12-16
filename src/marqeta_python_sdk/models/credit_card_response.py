from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="CreditCardResponse")


@_attrs_define
class CreditCardResponse:
    """Information about a credit card.

    Attributes:
        account_token (str): Unique identifier of the associated credit account.
        created_time (datetime.datetime): Date and time when the card was created on Marqeta's credit platform, in UTC.
        token (str): Unique identifier of the credit card.
        updated_time (datetime.datetime): Date and time when the card was last modified on Marqeta's credit platform, in
            UTC.
        user_token (str): Unique identifier of the credit cardholder.
    """

    account_token: str
    created_time: datetime.datetime
    token: str
    updated_time: datetime.datetime
    user_token: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        account_token = self.account_token

        created_time = self.created_time.isoformat()

        token = self.token

        updated_time = self.updated_time.isoformat()

        user_token = self.user_token

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "account_token": account_token,
                "created_time": created_time,
                "token": token,
                "updated_time": updated_time,
                "user_token": user_token,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        account_token = d.pop("account_token")

        created_time = datetime.datetime.fromisoformat(d.pop("created_time"))

        token = d.pop("token")

        updated_time = datetime.datetime.fromisoformat(d.pop("updated_time"))

        user_token = d.pop("user_token")

        credit_card_response = cls(
            account_token=account_token,
            created_time=created_time,
            token=token,
            updated_time=updated_time,
            user_token=user_token,
        )

        credit_card_response.additional_properties = d
        return credit_card_response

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
