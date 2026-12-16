from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.policy_fee_account import PolicyFeeAccount


T = TypeVar("T", bound="PolicyFeeCreateReq")


@_attrs_define
class PolicyFeeCreateReq:
    """Request details for a fee policy.

    Attributes:
        account (PolicyFeeAccount): Contains information on the fees in an account's fee policy.
        name (str): Name of the fee policy.
        description (str | Unset): Description of the fee policy.
        token (str | Unset): Unique identifier of the fee policy.
    """

    account: PolicyFeeAccount
    name: str
    description: str | Unset = UNSET
    token: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        account = self.account.to_dict()

        name = self.name

        description = self.description

        token = self.token

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "account": account,
                "name": name,
            }
        )
        if description is not UNSET:
            field_dict["description"] = description
        if token is not UNSET:
            field_dict["token"] = token

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.policy_fee_account import PolicyFeeAccount

        d = dict(src_dict)
        account = PolicyFeeAccount.from_dict(d.pop("account"))

        name = d.pop("name")

        description = d.pop("description", UNSET)

        token = d.pop("token", UNSET)

        policy_fee_create_req = cls(
            account=account,
            name=name,
            description=description,
            token=token,
        )

        policy_fee_create_req.additional_properties = d
        return policy_fee_create_req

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
