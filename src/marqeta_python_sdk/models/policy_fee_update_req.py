from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.policy_fee_account import PolicyFeeAccount
    from ..models.policy_fee_periodic import PolicyFeePeriodic


T = TypeVar("T", bound="PolicyFeeUpdateReq")


@_attrs_define
class PolicyFeeUpdateReq:
    """Response details to update a fee policy.

    Attributes:
        name (str): Name of the fee policy.
        account (PolicyFeeAccount | Unset): Contains information on the fees in an account's fee policy.
        description (str | Unset): Description of the fee policy.
        periodic (PolicyFeePeriodic | Unset): Contains information on a specific periodic fee in a fee policy.
    """

    name: str
    account: PolicyFeeAccount | Unset = UNSET
    description: str | Unset = UNSET
    periodic: PolicyFeePeriodic | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        account: dict[str, Any] | Unset = UNSET
        if not isinstance(self.account, Unset):
            account = self.account.to_dict()

        description = self.description

        periodic: dict[str, Any] | Unset = UNSET
        if not isinstance(self.periodic, Unset):
            periodic = self.periodic.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "name": name,
            }
        )
        if account is not UNSET:
            field_dict["account"] = account
        if description is not UNSET:
            field_dict["description"] = description
        if periodic is not UNSET:
            field_dict["periodic"] = periodic

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.policy_fee_account import PolicyFeeAccount
        from ..models.policy_fee_periodic import PolicyFeePeriodic

        d = dict(src_dict)
        name = d.pop("name")

        _account = d.pop("account", UNSET)
        account: PolicyFeeAccount | Unset
        if isinstance(_account, Unset):
            account = UNSET
        else:
            account = PolicyFeeAccount.from_dict(_account)

        description = d.pop("description", UNSET)

        _periodic = d.pop("periodic", UNSET)
        periodic: PolicyFeePeriodic | Unset
        if isinstance(_periodic, Unset):
            periodic = UNSET
        else:
            periodic = PolicyFeePeriodic.from_dict(_periodic)

        policy_fee_update_req = cls(
            name=name,
            account=account,
            description=description,
            periodic=periodic,
        )

        policy_fee_update_req.additional_properties = d
        return policy_fee_update_req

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
