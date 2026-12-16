from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="PolicyDocumentAssetURLs")


@_attrs_define
class PolicyDocumentAssetURLs:
    """Contains one or more URLs for an asset.

    Attributes:
        html (str): URL to the HTML version of the asset.
        pdf (str): URL to the PDF version of the asset.
        png (str): URL to the PNG version of the asset.
    """

    html: str
    pdf: str
    png: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        html = self.html

        pdf = self.pdf

        png = self.png

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "html": html,
                "pdf": pdf,
                "png": png,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        html = d.pop("html")

        pdf = d.pop("pdf")

        png = d.pop("png")

        policy_document_asset_ur_ls = cls(
            html=html,
            pdf=pdf,
            png=png,
        )

        policy_document_asset_ur_ls.additional_properties = d
        return policy_document_asset_ur_ls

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
