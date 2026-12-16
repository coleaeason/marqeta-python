from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.policy_fee_foreign_transaction_default_method import PolicyFeeForeignTransactionDefaultMethod
from ..types import UNSET, Unset

T = TypeVar("T", bound="PolicyFeeForeignTransaction")


@_attrs_define
class PolicyFeeForeignTransaction:
    """Contains information on a specific fee in a fee policy.

    Attributes:
        default_method (PolicyFeeForeignTransactionDefaultMethod | Unset): Method used to calculate the fee value.
        default_value (float | Unset): Percentage value for the foreign transaction fee.
    """

    default_method: PolicyFeeForeignTransactionDefaultMethod | Unset = UNSET
    default_value: float | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        default_method: str | Unset = UNSET
        if not isinstance(self.default_method, Unset):
            default_method = self.default_method.value

        default_value = self.default_value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if default_method is not UNSET:
            field_dict["default_method"] = default_method
        if default_value is not UNSET:
            field_dict["default_value"] = default_value

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _default_method = d.pop("default_method", UNSET)
        default_method: PolicyFeeForeignTransactionDefaultMethod | Unset
        if isinstance(_default_method, Unset):
            default_method = UNSET
        else:
            default_method = PolicyFeeForeignTransactionDefaultMethod(_default_method)

        default_value = d.pop("default_value", UNSET)

        policy_fee_foreign_transaction = cls(
            default_method=default_method,
            default_value=default_value,
        )

        policy_fee_foreign_transaction.additional_properties = d
        return policy_fee_foreign_transaction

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
