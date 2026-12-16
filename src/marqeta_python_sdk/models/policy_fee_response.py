from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.policy_fee_account import PolicyFeeAccount


T = TypeVar("T", bound="PolicyFeeResponse")


@_attrs_define
class PolicyFeeResponse:
    """Contains information on a fee policy.

    Attributes:
        account (PolicyFeeAccount | Unset): Contains information on the fees in an account's fee policy.
        created_time (datetime.datetime | Unset): Date and time when the fee policy was created on Marqeta's credit
            platform, in UTC.
        description (str | Unset): Description of the fee policy.
        name (str | Unset): Name of the fee policy.
        token (str | Unset): Unique identifier of the fee policy.
        updated_time (datetime.datetime | Unset): Date and time when the fee policy was last updated on Marqeta's credit
            platform, in UTC.
    """

    account: PolicyFeeAccount | Unset = UNSET
    created_time: datetime.datetime | Unset = UNSET
    description: str | Unset = UNSET
    name: str | Unset = UNSET
    token: str | Unset = UNSET
    updated_time: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        account: dict[str, Any] | Unset = UNSET
        if not isinstance(self.account, Unset):
            account = self.account.to_dict()

        created_time: str | Unset = UNSET
        if not isinstance(self.created_time, Unset):
            created_time = self.created_time.isoformat()

        description = self.description

        name = self.name

        token = self.token

        updated_time: str | Unset = UNSET
        if not isinstance(self.updated_time, Unset):
            updated_time = self.updated_time.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if account is not UNSET:
            field_dict["account"] = account
        if created_time is not UNSET:
            field_dict["created_time"] = created_time
        if description is not UNSET:
            field_dict["description"] = description
        if name is not UNSET:
            field_dict["name"] = name
        if token is not UNSET:
            field_dict["token"] = token
        if updated_time is not UNSET:
            field_dict["updated_time"] = updated_time

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.policy_fee_account import PolicyFeeAccount

        d = dict(src_dict)
        _account = d.pop("account", UNSET)
        account: PolicyFeeAccount | Unset
        if isinstance(_account, Unset):
            account = UNSET
        else:
            account = PolicyFeeAccount.from_dict(_account)

        _created_time = d.pop("created_time", UNSET)
        created_time: datetime.datetime | Unset
        if isinstance(_created_time, Unset):
            created_time = UNSET
        else:
            created_time = datetime.datetime.fromisoformat(_created_time)

        description = d.pop("description", UNSET)

        name = d.pop("name", UNSET)

        token = d.pop("token", UNSET)

        _updated_time = d.pop("updated_time", UNSET)
        updated_time: datetime.datetime | Unset
        if isinstance(_updated_time, Unset):
            updated_time = UNSET
        else:
            updated_time = datetime.datetime.fromisoformat(_updated_time)

        policy_fee_response = cls(
            account=account,
            created_time=created_time,
            description=description,
            name=name,
            token=token,
            updated_time=updated_time,
        )

        policy_fee_response.additional_properties = d
        return policy_fee_response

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
