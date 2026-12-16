from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="DirectDepositAccountTransitionResponse")


@_attrs_define
class DirectDepositAccountTransitionResponse:
    """
    Attributes:
        account_token (str):
        business_token (str):
        channel (str):
        created_time (datetime.datetime): yyyy-MM-ddTHH:mm:ssZ
        reason (str):
        state (str):
        token (str):
        user_token (str):
    """

    account_token: str
    business_token: str
    channel: str
    created_time: datetime.datetime
    reason: str
    state: str
    token: str
    user_token: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        account_token = self.account_token

        business_token = self.business_token

        channel = self.channel

        created_time = self.created_time.isoformat()

        reason = self.reason

        state = self.state

        token = self.token

        user_token = self.user_token

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "account_token": account_token,
                "business_token": business_token,
                "channel": channel,
                "created_time": created_time,
                "reason": reason,
                "state": state,
                "token": token,
                "user_token": user_token,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        account_token = d.pop("account_token")

        business_token = d.pop("business_token")

        channel = d.pop("channel")

        created_time = datetime.datetime.fromisoformat(d.pop("created_time"))

        reason = d.pop("reason")

        state = d.pop("state")

        token = d.pop("token")

        user_token = d.pop("user_token")

        direct_deposit_account_transition_response = cls(
            account_token=account_token,
            business_token=business_token,
            channel=channel,
            created_time=created_time,
            reason=reason,
            state=state,
            token=token,
            user_token=user_token,
        )

        direct_deposit_account_transition_response.additional_properties = d
        return direct_deposit_account_transition_response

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
