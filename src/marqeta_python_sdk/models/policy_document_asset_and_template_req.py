from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="PolicyDocumentAssetAndTemplateReq")


@_attrs_define
class PolicyDocumentAssetAndTemplateReq:
    """Request details for a specific asset and the template on which it was based.

    Attributes:
        asset_token (str): Unique identifier of the asset, which is the version of a document that is based on the
            template and contains finalized values.
            The values are finalized when the bundle containing the document is created.
        template_token (str): Unique identifier of the template, which is the version of a document that serves as an
            initial disclosure but does not contain finalized values.
            The values are finalized in the asset version of the document.
    """

    asset_token: str
    template_token: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        asset_token = self.asset_token

        template_token = self.template_token

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "asset_token": asset_token,
                "template_token": template_token,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        asset_token = d.pop("asset_token")

        template_token = d.pop("template_token")

        policy_document_asset_and_template_req = cls(
            asset_token=asset_token,
            template_token=template_token,
        )

        policy_document_asset_and_template_req.additional_properties = d
        return policy_document_asset_and_template_req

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
