from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="InstallmentData")


@_attrs_define
class InstallmentData:
    """Contains the installment plan identifier used by the Visa Transaction Matching Service for Issuers.

    Attributes:
        installment_plan_identifier (str | Unset): (_Visa only_) Visa Transaction Matching Service for Issuers
            identifier.
            This identifier matches a transaction on the Marqeta platform to an installment plan or Pay by Points
            transaction on the Visa card network.
    """

    installment_plan_identifier: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        installment_plan_identifier = self.installment_plan_identifier

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if installment_plan_identifier is not UNSET:
            field_dict["installment_plan_identifier"] = installment_plan_identifier

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        installment_plan_identifier = d.pop("installment_plan_identifier", UNSET)

        installment_data = cls(
            installment_plan_identifier=installment_plan_identifier,
        )

        installment_data.additional_properties = d
        return installment_data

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
