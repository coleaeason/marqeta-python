from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.policy_document_template_ur_ls import PolicyDocumentTemplateURLs


T = TypeVar("T", bound="PolicyDocumentTemplateResponse")


@_attrs_define
class PolicyDocumentTemplateResponse:
    """Response details for a template.

    Attributes:
        template_created_time (datetime.datetime | Unset): Date and time when the template was created.
        template_token (str | Unset): Unique identifier of a template, which is a document that serves as an initial
            disclosure but does not contain finalized values.
        template_urls (PolicyDocumentTemplateURLs | Unset): Contains one or more URLs for a template.
    """

    template_created_time: datetime.datetime | Unset = UNSET
    template_token: str | Unset = UNSET
    template_urls: PolicyDocumentTemplateURLs | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        template_created_time: str | Unset = UNSET
        if not isinstance(self.template_created_time, Unset):
            template_created_time = self.template_created_time.isoformat()

        template_token = self.template_token

        template_urls: dict[str, Any] | Unset = UNSET
        if not isinstance(self.template_urls, Unset):
            template_urls = self.template_urls.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if template_created_time is not UNSET:
            field_dict["template_created_time"] = template_created_time
        if template_token is not UNSET:
            field_dict["template_token"] = template_token
        if template_urls is not UNSET:
            field_dict["template_urls"] = template_urls

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.policy_document_template_ur_ls import PolicyDocumentTemplateURLs

        d = dict(src_dict)
        _template_created_time = d.pop("template_created_time", UNSET)
        template_created_time: datetime.datetime | Unset
        if isinstance(_template_created_time, Unset):
            template_created_time = UNSET
        else:
            template_created_time = datetime.datetime.fromisoformat(_template_created_time)

        template_token = d.pop("template_token", UNSET)

        _template_urls = d.pop("template_urls", UNSET)
        template_urls: PolicyDocumentTemplateURLs | Unset
        if isinstance(_template_urls, Unset):
            template_urls = UNSET
        else:
            template_urls = PolicyDocumentTemplateURLs.from_dict(_template_urls)

        policy_document_template_response = cls(
            template_created_time=template_created_time,
            template_token=template_token,
            template_urls=template_urls,
        )

        policy_document_template_response.additional_properties = d
        return policy_document_template_response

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
