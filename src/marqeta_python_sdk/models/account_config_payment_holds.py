from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="AccountConfigPaymentHolds")


@_attrs_define
class AccountConfigPaymentHolds:
    """Contains configurations for a payment hold.

    Attributes:
        ach_hold_days (int | Unset): Number of days to hold an ACH payment.
        check_hold_days (int | Unset): Number of days to hold a check payment.
    """

    ach_hold_days: int | Unset = UNSET
    check_hold_days: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        ach_hold_days = self.ach_hold_days

        check_hold_days = self.check_hold_days

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if ach_hold_days is not UNSET:
            field_dict["ach_hold_days"] = ach_hold_days
        if check_hold_days is not UNSET:
            field_dict["check_hold_days"] = check_hold_days

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        ach_hold_days = d.pop("ach_hold_days", UNSET)

        check_hold_days = d.pop("check_hold_days", UNSET)

        account_config_payment_holds = cls(
            ach_hold_days=ach_hold_days,
            check_hold_days=check_hold_days,
        )

        account_config_payment_holds.additional_properties = d
        return account_config_payment_holds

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
