from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.gateway_program_custom_header_update_request_custom_header import (
        GatewayProgramCustomHeaderUpdateRequestCustomHeader,
    )


T = TypeVar("T", bound="GatewayProgramCustomHeaderUpdateRequest")


@_attrs_define
class GatewayProgramCustomHeaderUpdateRequest:
    """
    Attributes:
        custom_header (GatewayProgramCustomHeaderUpdateRequestCustomHeader | Unset): Custom headers
    """

    custom_header: GatewayProgramCustomHeaderUpdateRequestCustomHeader | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        custom_header: dict[str, Any] | Unset = UNSET
        if not isinstance(self.custom_header, Unset):
            custom_header = self.custom_header.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if custom_header is not UNSET:
            field_dict["custom_header"] = custom_header

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.gateway_program_custom_header_update_request_custom_header import (
            GatewayProgramCustomHeaderUpdateRequestCustomHeader,
        )

        d = dict(src_dict)
        _custom_header = d.pop("custom_header", UNSET)
        custom_header: GatewayProgramCustomHeaderUpdateRequestCustomHeader | Unset
        if isinstance(_custom_header, Unset):
            custom_header = UNSET
        else:
            custom_header = GatewayProgramCustomHeaderUpdateRequestCustomHeader.from_dict(_custom_header)

        gateway_program_custom_header_update_request = cls(
            custom_header=custom_header,
        )

        gateway_program_custom_header_update_request.additional_properties = d
        return gateway_program_custom_header_update_request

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
