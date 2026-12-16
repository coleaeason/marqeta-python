from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.webhook_update_custom_header_request_custom_header import WebhookUpdateCustomHeaderRequestCustomHeader


T = TypeVar("T", bound="WebhookUpdateCustomHeaderRequest")


@_attrs_define
class WebhookUpdateCustomHeaderRequest:
    """
    Attributes:
        custom_header (WebhookUpdateCustomHeaderRequestCustomHeader | Unset): Additional custom information included in
            the HTTP header.
            For example, this might contain security information, along with Basic Authentication, when making a JIT Funding
            request.
    """

    custom_header: WebhookUpdateCustomHeaderRequestCustomHeader | Unset = UNSET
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
        from ..models.webhook_update_custom_header_request_custom_header import (
            WebhookUpdateCustomHeaderRequestCustomHeader,
        )

        d = dict(src_dict)
        _custom_header = d.pop("custom_header", UNSET)
        custom_header: WebhookUpdateCustomHeaderRequestCustomHeader | Unset
        if isinstance(_custom_header, Unset):
            custom_header = UNSET
        else:
            custom_header = WebhookUpdateCustomHeaderRequestCustomHeader.from_dict(_custom_header)

        webhook_update_custom_header_request = cls(
            custom_header=custom_header,
        )

        webhook_update_custom_header_request.additional_properties = d
        return webhook_update_custom_header_request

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
