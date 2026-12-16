from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.chargeback_update_request_reason_description import ChargebackUpdateRequestReasonDescription
from ..models.chargeback_update_request_status import ChargebackUpdateRequestStatus
from ..types import UNSET, Unset

T = TypeVar("T", bound="ChargebackUpdateRequest")


@_attrs_define
class ChargebackUpdateRequest:
    """
    Attributes:
        reason_code (str | Unset): Either 'reason_code' or 'reason_description' is required
        reason_description (ChargebackUpdateRequestReasonDescription | Unset): Either 'reason_description' or
            'reason_code' is required
        status (ChargebackUpdateRequestStatus | Unset):
    """

    reason_code: str | Unset = UNSET
    reason_description: ChargebackUpdateRequestReasonDescription | Unset = UNSET
    status: ChargebackUpdateRequestStatus | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        reason_code = self.reason_code

        reason_description: str | Unset = UNSET
        if not isinstance(self.reason_description, Unset):
            reason_description = self.reason_description.value

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if reason_code is not UNSET:
            field_dict["reason_code"] = reason_code
        if reason_description is not UNSET:
            field_dict["reason_description"] = reason_description
        if status is not UNSET:
            field_dict["status"] = status

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        reason_code = d.pop("reason_code", UNSET)

        _reason_description = d.pop("reason_description", UNSET)
        reason_description: ChargebackUpdateRequestReasonDescription | Unset
        if isinstance(_reason_description, Unset):
            reason_description = UNSET
        else:
            reason_description = ChargebackUpdateRequestReasonDescription(_reason_description)

        _status = d.pop("status", UNSET)
        status: ChargebackUpdateRequestStatus | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = ChargebackUpdateRequestStatus(_status)

        chargeback_update_request = cls(
            reason_code=reason_code,
            reason_description=reason_description,
            status=status,
        )

        chargeback_update_request.additional_properties = d
        return chargeback_update_request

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
