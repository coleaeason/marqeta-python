from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.refund_method import RefundMethod
from ..models.refund_status import RefundStatus

T = TypeVar("T", bound="RefundDetailsResponseType0")


@_attrs_define
class RefundDetailsResponseType0:
    """Contains details for a refund.

    Attributes:
        description (str): Description of the refund.
        method (RefundMethod): Payment instrument used to issue the refund.
        status (RefundStatus): Current status of the refund.
    """

    description: str
    method: RefundMethod
    status: RefundStatus
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        description = self.description

        method = self.method.value

        status = self.status.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "description": description,
                "method": method,
                "status": status,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        description = d.pop("description")

        method = RefundMethod(d.pop("method"))

        status = RefundStatus(d.pop("status"))

        refund_details_response_type_0 = cls(
            description=description,
            method=method,
            status=status,
        )

        refund_details_response_type_0.additional_properties = d
        return refund_details_response_type_0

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
