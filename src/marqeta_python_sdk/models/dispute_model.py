from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="DisputeModel")


@_attrs_define
class DisputeModel:
    """Contains information about a disputed transaction.

    Attributes:
        case_management_identifier (str | Unset): The unique identifier of the dispute case.
        reason (str | Unset): The reason for the dispute.
    """

    case_management_identifier: str | Unset = UNSET
    reason: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        case_management_identifier = self.case_management_identifier

        reason = self.reason

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if case_management_identifier is not UNSET:
            field_dict["case_management_identifier"] = case_management_identifier
        if reason is not UNSET:
            field_dict["reason"] = reason

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        case_management_identifier = d.pop("case_management_identifier", UNSET)

        reason = d.pop("reason", UNSET)

        dispute_model = cls(
            case_management_identifier=case_management_identifier,
            reason=reason,
        )

        dispute_model.additional_properties = d
        return dispute_model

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
