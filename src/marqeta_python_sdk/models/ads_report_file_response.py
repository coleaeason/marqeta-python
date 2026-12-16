from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="AdsReportFileResponse")


@_attrs_define
class AdsReportFileResponse:
    """The response schema for the ADS report file.

    Attributes:
        operation_type (str | Unset): The type of the operation
        operations_count (int | Unset): The number of operations in the report
        originator_actor_id (str | Unset): The Originator Actor Id
        program_id (str | Unset): The program ID
        status_code (int | Unset): The status code of the operation
    """

    operation_type: str | Unset = UNSET
    operations_count: int | Unset = UNSET
    originator_actor_id: str | Unset = UNSET
    program_id: str | Unset = UNSET
    status_code: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        operation_type = self.operation_type

        operations_count = self.operations_count

        originator_actor_id = self.originator_actor_id

        program_id = self.program_id

        status_code = self.status_code

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if operation_type is not UNSET:
            field_dict["operationType"] = operation_type
        if operations_count is not UNSET:
            field_dict["operationsCount"] = operations_count
        if originator_actor_id is not UNSET:
            field_dict["originatorActorId"] = originator_actor_id
        if program_id is not UNSET:
            field_dict["programId"] = program_id
        if status_code is not UNSET:
            field_dict["statusCode"] = status_code

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        operation_type = d.pop("operationType", UNSET)

        operations_count = d.pop("operationsCount", UNSET)

        originator_actor_id = d.pop("originatorActorId", UNSET)

        program_id = d.pop("programId", UNSET)

        status_code = d.pop("statusCode", UNSET)

        ads_report_file_response = cls(
            operation_type=operation_type,
            operations_count=operations_count,
            originator_actor_id=originator_actor_id,
            program_id=program_id,
            status_code=status_code,
        )

        ads_report_file_response.additional_properties = d
        return ads_report_file_response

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
