from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.account_status_enum import AccountStatusEnum
from ..types import UNSET, Unset

T = TypeVar("T", bound="AccountTransitionReq")


@_attrs_define
class AccountTransitionReq:
    """Information on the credit account transition.

    Attributes:
        status (AccountStatusEnum): Status of the credit account.

            *NOTE* `CHARGE_OFF` is not an allowable value for `original_status`.
        token (str | Unset): Unique identifier of the credit account transition.
    """

    status: AccountStatusEnum
    token: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        status = self.status.value

        token = self.token

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "status": status,
            }
        )
        if token is not UNSET:
            field_dict["token"] = token

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        status = AccountStatusEnum(d.pop("status"))

        token = d.pop("token", UNSET)

        account_transition_req = cls(
            status=status,
            token=token,
        )

        account_transition_req.additional_properties = d
        return account_transition_req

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
